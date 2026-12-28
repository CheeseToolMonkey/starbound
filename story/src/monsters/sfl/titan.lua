require "/scripts/vec2.lua"
require "/scripts/util.lua"

-- 章节首领：身体由多个部件拼成，动作写在配置 rig 里，招式写在 attacks 里，每一招都先给预警。
-- 坐标单位是格（1 格 = 8 像素），贴图里的偏移在导出时已经换算。
local TAU = math.pi * 2

function init()
  self.rig = config.getParameter("rig", {})
  self.set = config.getParameter("attacks", {})
  self.look = config.getParameter("shots", {})
  self.arena = config.getParameter("arena")
  self.home = mcontroller.position()
  self.half = config.getParameter("reach", 60)
  self.hover = config.getParameter("hover", 13)
  self.pace = config.getParameter("pace", 1)
  self.tagline = config.getParameter("tagline")
  self.t, self.cast, self.castGoal, self.phase = 0, 0, 0, 1
  self.rest = 2.2
  self.turn, self.bag, self.after = {}, {}, {}
  for _, p in ipairs(self.rig) do self.turn[p.name] = 0 end
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Special")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  monster.setDamageOnTouch(false)
  message.setHandler("sfl_remove", function() self.gone = true end)
  message.setHandler("sfl_break", function() status.clearPersistentEffects("sflturn") status.setResource("health", 0) end)
  -- 场景机关打中：打断当前招式，停 time 秒，掉 part 比例的血，最少留一成。
  message.setHandler("sfl_stagger", function(_, _, h)
    self.co, self.hold, self.push, self.castGoal, self.line, self.lockAt = nil, nil, nil, 0, nil, nil
    animator.setAnimationState("glow", "idle")
    self.rest = h.time
    status.setResourcePercentage("health", math.max(0.1, status.resourcePercentage("health") - h.part))
    animator.playSound("break")
    shake(0.8, 1.5)
  end)
  -- 识别牌被夹到别处：枪口跟着牌子走，立刻朝那里开火。
  message.setHandler("sfl_lure", function(_, _, h)
    self.lure = {at = h.at, till = self.t + h.time}
    self.co, self.force, self.hold, self.push, self.rest, self.lockAt = nil, "fan", nil, nil, 0, nil
    -- 有锁定线的：准星先滑过去，停住，然后才开火。这段时间它站着不动，近战够得着。
    if self.tagline then self.force, self.now, self.co = nil, "lured", coroutine.create(function() lured(h.at) end) end
  end)
  message.setHandler("sfl_titan", function() return {phase = self.phase, name = self.now, hp = status.resourcePercentage("health")} end)
  message.setHandler("sfl_try", function(_, _, n) self.co, self.force, self.hold, self.push = nil, n, nil, nil self.rest = 0 end)
  pose(0)
end

function shouldDie() return self.gone or (self.dying ~= nil and self.dying <= 0) end
function die() end

-- ---- 小工具
function me() return mcontroller.position() end
function prey()
  if self.lockAt then return self.lockAt end
  if self.lure and self.t < self.lure.till then return self.lure.at end
  return self.id and world.entityExists(self.id) and world.entityPosition(self.id)
end
function aim(from)
  local p = prey() or vec2.add(me(), {0, -10})
  local d = world.distance(p, from or me())
  return vec2.mag(d) < 0.1 and {0, -1} or vec2.norm(d)
end
function wait(s) local w = self.t + s while self.t < w do coroutine.yield() end end
function shoot(kind, from, dir, speed, power, extra)
  local p = {power = power, speed = speed, damageTeam = {type = "enemy", team = 2}}
  for k, v in pairs(extra or {}) do p[k] = v end
  return world.spawnProjectile(kind, from, entity.id(), dir, false, p)
end
function fx(kind, at, dir, extra)
  local p = {power = 0} for k, v in pairs(extra or {}) do p[k] = v end
  return world.spawnProjectile(kind, at, entity.id(), dir or {1, 0}, false, p)
end
function shake(t, p) for _, id in ipairs(world.playerQuery(me(), 90)) do world.sendEntityMessage(id, "sfl_shake", t, p) end end
function floorAt(x, y)
  y = y or (prey() or me())[2]
  local hit = world.lineTileCollisionPoint({x, y + 2}, {x, y - 60}, {"Block", "Dynamic"})
  return hit and hit[1][2] or y - 2.5
end
function open(at) return not world.pointTileCollision(at, {"Block"}) end
function wind(time)      -- 预警：手臂后收，发光加强
  animator.setAnimationState("glow", "warn")
  animator.playSound("warn")
  self.castGoal = -0.45
  wait(time / self.pace)
  self.castGoal = 1
  animator.setAnimationState("glow", "idle")
end
function ease() self.castGoal = 0 end
function bounds()
  if self.arena then return self.arena[1], self.arena[2] end
  return self.home[1] - self.half, self.home[1] + self.half
end

-- ---- 识别牌被夹到立柱上：跟随、锁住、击中，三段分开
function lured(at)
  animator.setAnimationState("glow", "warn")
  animator.playSound("warn")
  self.castGoal = -0.45
  -- 站在立柱跟前会把柱子挡住：先往场地宽的那边让开，线才看得清
  local x0, x1 = bounds()
  local side = at[1] < (x0 + x1) / 2 and 1 or -1
  local from, t0 = self.id and world.entityExists(self.id) and world.entityPosition(self.id) or me(), self.t
  while self.t < t0 + 1.1 do
    local k = (self.t - t0) / 1.1
    self.push = side * world.distance(me(), at)[1] < 17 and {side * 24, 0} or {0, 0}
    k = k * k * (3 - 2 * k)
    self.line = {mode = "follow", to = vec2.add(from, vec2.mul(world.distance(at, from), k))}
    coroutine.yield()
  end
  self.push, self.hold = nil, true
  self.line = {mode = "lock", to = at}
  animator.playSound("tick")
  wait(0.7)
  self.castGoal = 1
  for r = 1, 2 do
    local gun = me()
    local d = world.distance(at, gun)
    for i = -1, 1 do shoot(self.look.main, gun, vec2.rotate(vec2.norm(d), i * 0.05), 60, 11, {timeToLive = vec2.mag(d) / 60}) end
    animator.playSound("fire")
    wait(vec2.mag(d) / 60)
    self.line = {mode = "hit", to = at}
    fx("sflring_" .. self.look.col, at)
    wait(0.22)
    self.line = {mode = "lock", to = at}
  end
  self.hold, self.line = nil, nil
end
-- 每一帧把线送给画面。平时淡淡地跟着玩家胸口的席签，被打懵、换阶段和倒下时熄灭
function sendLine(p)
  if not self.tagline then return end
  local L = self.line
  if not L and p and not self.safe and not self.dying and (self.co or self.rest < 1.4) then L = {mode = self.lockAt and "lock" or "follow", to = p, dim = not self.lockAt} end
  monster.setAnimationParameter("line", L and {from = vec2.add(me(), {0, 1}), to = L.to, mode = L.mode, dim = L.dim} or nil)
end

-- ---- 招式。a 是这一招的参数，f 是当前阶段（1 到 3）
MOVES = {}
-- 扇形弹幕，连发几轮
function MOVES.fan(a, f)
  wind(a.warn or 0.7)
  for r = 1, (a.rounds or 2) + f - 1 do
    if self.tagline then self.lockAt = prey() wait(0.35) end
    local n, from = (a.n or 5) + f, vec2.add(me(), a.from or {0, 0})
    local d = aim(from)
    for i = 1, n do shoot(a.shot or self.look.main, from, vec2.rotate(d, (i - (n + 1) / 2) * (a.gap or 0.16)), a.speed or 30, a.power or 9) end
    self.lockAt = nil
    animator.playSound("fire")
    self.castGoal = r % 2 == 0 and 1 or 0.3
    wait((a.every or 0.55) / self.pace)
  end
end
-- 环形弹幕，留一道缺口
function MOVES.ring(a, f)
  wind(a.warn or 0.8)
  for r = 1, (a.rounds or 1) + f do
    local n, base = a.n or 22, math.random() * TAU
    local hole = math.random(n)
    for i = 1, n do
      local q = (i - hole) % n
      if q > (a.hole or 3) then shoot(a.shot or self.look.main, me(), vec2.withAngle(base + i / n * TAU), a.speed or 20, a.power or 9, {timeToLive = 4}) end
    end
    animator.playSound("burst")
    shake(0.3, 0.5)
    wait((a.every or 0.95) / self.pace)
  end
end
-- 旋臂弹幕
function MOVES.spiral(a, f)
  wind(a.warn or 0.8)
  local base, arms, dir = math.random() * TAU, (a.arms or 3) + (f > 2 and 1 or 0), math.random(2) == 1 and 1 or -1
  for i = 1, a.n or 26 do
    for k = 1, arms do shoot(a.shot or self.look.small, me(), vec2.withAngle(base + dir * i * (a.step or 0.17) + k / arms * TAU), a.speed or 19, a.power or 7, {timeToLive = 4}) end
    if i % 3 == 0 then animator.playSound("tick") end
    if i == math.floor((a.n or 26) / 2) and f > 1 then dir = -dir end
    wait(0.11 / self.pace)
  end
end
-- 从天而降，一路扫过去，每排留一个空位
function MOVES.rain(a, f)
  wind(a.warn or 0.7)
  local x0, x1 = bounds()
  for r = 1, (a.rounds or 2) + (f > 1 and 1 or 0) do
    local p = prey() or me()
    local w, step = a.w or 26, a.step or 4.4
    local gap = math.random(-3, 3)
    local top = math.min(p[2] + 26, me()[2] + 14)
    local L = {}
    for i = -math.floor(w / step), math.floor(w / step) do
      local x = p[1] + i * step
      if math.abs(i - gap) > (a.hole or 0) and x > x0 and x < x1 and open({x, top}) then
        L[#L + 1] = {x, top}
        fx("sflmark_" .. self.look.col, {x, floorAt(x, p[2]) + 0.4}, {1, 0}, {timeToLive = 0.85 / self.pace})
      end
    end
    wait(0.8 / self.pace)
    animator.playSound("fire")
    for i, at in ipairs(L) do shoot(a.shot or self.look.big, at, {0, -1}, a.speed or 46, a.power or 12) if i % 3 == 0 then wait(0.05) end end
    wait((a.every or 0.5) / self.pace)
  end
end
-- 把玩家围在钟面里，按钟点一根一根刺向中心
function MOVES.clock(a, f)
  wind(a.warn or 0.5)
  for r = 1, f > 1 and 2 or 1 do
    local c, n, rad = prey() or me(), a.n or 12, a.r or 15
    local start = math.random(n)
    for i = 0, n - 1 do
      local d = vec2.withAngle(math.pi / 2 - (start + i) / n * TAU)
      fx("sflaim_" .. self.look.col, vec2.add(c, vec2.mul(d, rad)), vec2.mul(d, -1), {timeToLive = 0.9 / self.pace})
    end
    wait(0.85 / self.pace)
    for i = 0, n - 1 do
      local d = vec2.withAngle(math.pi / 2 - (start + i) / n * TAU)
      shoot(a.shot or self.look.main, vec2.add(c, vec2.mul(d, rad)), vec2.mul(d, -1), a.speed or 34, a.power or 10, {timeToLive = 1.1})
      animator.playSound("tick")
      wait((a.every or 0.07) / self.pace)
    end
    wait(0.35)
  end
end
-- 地面冒出光柱：追着玩家的脚步，或者整排扫过去
function MOVES.pillars(a, f)
  wind(a.warn or 0.6)
  local x0, x1 = bounds()
  local n, dir = (a.n or 5) + f * 2, math.random(2) == 1 and 1 or -1
  local p = prey() or me()
  for i = 1, n do
    p = prey() or p
    local X = a.sweep and {p[1] + dir * (i - n / 2) * 6} or {p[1], p[1] + 9 * dir}
    if a.sweep and i == 1 then self.base = p[1] end
    if a.sweep then X = {self.base + dir * (i - (n + 1) / 2) * 6} end
    for _, x in ipairs(X) do
      if x > x0 and x < x1 then pillar(x, floorAt(x, p[2]), a.power or 14, a.delay or 0.7) end
    end
    wait((a.every or 0.34) / self.pace)
  end
  wait(0.5)
end
function pillar(x, y, power, delay)
  fx("sflpillarwarn", {x, y + 12}, {1, 0}, {timeToLive = delay / self.pace, actionOnReap = {{action = "projectile", type = "sflpillar_" .. self.look.col, inheritDamageFactor = 0,
    config = {power = power * (config.getParameter("sflScale") or {dmg = 1}).dmg, damageTeam = {type = "enemy", team = 2}}}}})
end
-- 一半场地被判决：站到另一半去
function MOVES.halves(a, f)
  wind(a.warn or 0.6)
  local x0, x1 = bounds()
  for r = 1, 1 + f do
    local p = prey() or me()
    local side = math.random(2) == 1 and 1 or -1
    self.tilt = side
    for i = 0, 5 do
      local x = p[1] + side * (2.5 + i * 5)
      if x > x0 and x < x1 then pillar(x, floorAt(x, p[2]), a.power or 15, 1.0) end
    end
    animator.playSound("burst")
    wait((a.every or 1.35) / self.pace)
  end
  self.tilt = 0
end
-- 冲刺，沿途留下弹幕
function MOVES.dash(a, f)
  for r = 1, (a.n or 1) + (f > 1 and 1 or 0) do
    self.hold = true
    local d = aim()
    fx("sflaim_" .. self.look.col, vec2.add(me(), vec2.mul(d, 9)), d, {timeToLive = 0.6 / self.pace})
    wind(a.warn or 0.6)
    animator.playSound("dash")
    monster.setDamageOnTouch(true)
    local stop, last = self.t + 0.55, 0
    while self.t < stop do
      self.push = vec2.mul(d, a.speed or 62)
      if self.t - last > 0.07 then
        last = self.t
        fx("sflghost_" .. self.look.col, me())
        if a.trail and f > 1 then shoot(a.shot or self.look.small, me(), vec2.rotate(d, math.pi / 2), 12, 7) shoot(a.shot or self.look.small, me(), vec2.rotate(d, -math.pi / 2), 12, 7) end
      end
      coroutine.yield()
      -- 冲过玩家一小段就停，不会飞到屏幕外面去。
      local p = prey()
      if p then local v = world.distance(p, me()) if v[1] * d[1] + v[2] * d[2] < -14 then break end end
    end
    self.push, self.hold = nil, nil
    monster.setDamageOnTouch(false)
    wait(0.35)
  end
end
-- 消失，从玩家的另一侧出现
function MOVES.blink(a, f)
  for r = 1, f do
    animator.setAnimationState("glow", "warn")
    animator.playSound("dash")
    local p = prey() or me()
    local d = world.distance(p, me())
    local x0, x1 = bounds()
    local to = {util.clamp(p[1] + d[1], x0 + 4, x1 - 4), me()[2]}
    fx("sflghost_" .. self.look.col, me())
    fx("sflring_" .. self.look.col, to, {1, 0})
    wait(0.45 / self.pace)
    mcontroller.setPosition(to)
    self.post = to[1]
    animator.setAnimationState("glow", "idle")
    self.castGoal = 1
    local n = 5 + f * 2
    for i = 1, n do shoot(a.shot or self.look.main, me(), vec2.rotate(aim(), (i - (n + 1) / 2) * 0.14), a.speed or 34, a.power or 9) end
    animator.playSound("fire")
    wait(0.55 / self.pace)
    ease()
  end
end
-- 砸地：两边各推出一道贴地的冲击波
function MOVES.slam(a, f)
  for r = 1, (a.n or 1) + f - 1 do
    self.hold = true
    wind(a.warn or 0.7)
    local p, m = prey() or me(), me()
    local y = floorAt(m[1], m[2])
    animator.playSound("slam")
    shake(0.6, 1.2)
    for _, dir in ipairs({-1, 1}) do
      shoot("sflsurge_" .. self.look.col, {m[1] + dir * 4, y + 2.4}, {dir, 0}, a.speed or 30, a.power or 13)
    end
    for i = 1, 4 + f do shoot(self.look.lob or self.look.small, {m[1], y + 4}, vec2.norm({sb.nrand(0.6, 0), 1}), 34 + math.random() * 10, 8, {movementSettings = {gravityEnabled = true, gravityMultiplier = 0.7}, physics = "grenade"}) end
    self.hold = nil
    wait((a.every or 0.7) / self.pace)
  end
end
-- 视线扫射
function MOVES.sweep(a, f)
  self.hold = true
  local from = a.from or {0, 0}
  local base = vec2.angle(aim(vec2.add(me(), from)))
  local dir = math.random(2) == 1 and 1 or -1
  local d0 = base - dir * 0.75
  fx("sflaim_" .. self.look.col, vec2.add(vec2.add(me(), from), vec2.mul(vec2.withAngle(d0), 9)), vec2.withAngle(d0), {timeToLive = 0.8 / self.pace})
  wind(a.warn or 0.8)
  local n = 26 + f * 5
  for i = 0, n do
    for k = 0, (a.beams or 1) - 1 do
      local ang = d0 + dir * i / n * 1.6 + k * TAU / (a.beams or 1)
      shoot(a.shot or self.look.beam or self.look.small, vec2.add(vec2.add(me(), from), vec2.mul(vec2.withAngle(ang), 2)), vec2.withAngle(ang), a.speed or 58, a.power or 6)
    end
    if i % 4 == 0 then animator.playSound("tick") end
    wait(0.045)
  end
  self.hold = nil
end
-- 抛物线投掷
function MOVES.lob(a, f)
  wind(a.warn or 0.6)
  for i = 1, (a.n or 5) + f * 2 do
    local p, from = prey() or me(), vec2.add(me(), {sb.nrand(2, 0), 3})
    local d = world.distance(p, from)
    local t = 1.1
    local v = {(d[1] + sb.nrand(5, 0)) / t, d[2] / t + 0.5 * world.gravity(from) * 0.6 * t}
    shoot(a.shot or self.look.lob or self.look.big, from, vec2.norm(v), math.min(60, vec2.mag(v)), a.power or 11, {physics = "grenade", movementSettings = {gravityEnabled = true, gravityMultiplier = 0.6, stickyCollision = true, bounceFactor = 0}})
    animator.playSound("fire")
    self.castGoal = i % 2 == 0 and 1 or 0
    wait((a.every or 0.28) / self.pace)
  end
end
-- 部件离体，追着玩家飞
function MOVES.throw(a, f)
  local L = {}
  for _, p in ipairs(self.rig) do if string.find(p.name, a.part) and #L < (a.count or 4) then L[#L + 1] = p.name end end
  wind(a.warn or 0.6)
  for r = 1, f > 1 and 2 or 1 do
    for _, n in ipairs(L) do
      local at = self.at[n]
      self.hide = self.hide or {}
      self.hide[n] = self.t + 1.6
      local from = vec2.add(me(), at)
      shoot(a.shot, from, aim(from), a.speed or 48, a.power or 12)
      animator.playSound("fire")
      wait((a.every or 0.3) / self.pace)
    end
    wait(1.0)
  end
end
-- 向中心收拢的环：站在缺口里
function MOVES.close(a, f)
  wind(a.warn or 0.6)
  for r = 1, 1 + f do
    local c, n, rad = prey() or me(), a.n or 20, 18
    local hole = math.random(n)
    for i = 1, n do
      if (i - hole) % n > 3 then
        local d = vec2.withAngle(i / n * TAU)
        shoot(a.shot or self.look.main, vec2.add(c, vec2.mul(d, rad)), vec2.mul(d, -1), a.speed or 13, a.power or 9, {timeToLive = 1.7})
      end
    end
    animator.playSound("burst")
    wait((a.every or 1.25) / self.pace)
  end
end
-- 吸气，把玩家拉过来再一口喷出
function MOVES.inhale(a, f)
  wind(0.5)
  self.hold = true
  local stop = self.t + 1.6 + f * 0.3
  while self.t < stop do
    local p = prey()
    if p then
      local d = world.distance(p, me())
      if vec2.mag(d) < 40 then
        world.sendEntityMessage(self.id, "sfl_drag", me(), 34)
        if math.random() < 0.5 then fx("sflmote_" .. self.look.col, vec2.add(me(), vec2.mul(vec2.withAngle(math.random() * TAU), 14)), {0, 1}, {}) end
      end
    end
    wait(0.05)
  end
  self.hold = nil
  MOVES.fan({warn = 0.3, rounds = 1, n = 9, gap = 0.13, speed = 34, shot = a.shot, power = 11}, f)
end
-- 叫帮手
function MOVES.call(a, f)
  wind(0.7)
  self.kids = self.kids or {}
  local n = 0
  for _, id in ipairs(self.kids) do if world.entityExists(id) then n = n + 1 end end
  for i = 1, math.min(a.n or 2, 4 - n) do
    local at = vec2.add(me(), {(i % 2 * 2 - 1) * (6 + i * 2), 4})
    if open(at) then
      self.kids[#self.kids + 1] = world.spawnMonster(a.type, at, {level = 1, persistent = false, sflScale = config.getParameter("sflScale")})
      fx("sflring_" .. self.look.col, at)
    end
  end
  animator.playSound("burst")
  wait(0.4)
end

-- ---- 主循环
function pick()
  if self.force then local n = self.force self.force = nil for _, a in ipairs(self.set) do if a.move == n then return a end end end
  local L = {}
  for i, a in ipairs(self.set) do if (a.phase or 1) <= self.phase and self.last ~= i then L[#L + 1] = i end end
  if #L == 0 then L = {1} end
  self.last = L[math.random(#L)]
  return self.set[self.last]
end

function update(dt)
  mcontroller.controlFace(1)
  self.t = self.t + dt
  local pos = me()
  self.id = world.playerQuery(pos, 110, {order = "nearest"})[1]
  if self.dying then return dyingUpdate(dt) end
  if not status.resourcePositive("health") then
    self.dying, self.co, self.fly = 2.6, nil, {}
    self.line, self.lockAt = nil, nil
    sendLine()
    monster.setDamageBar("None")
    monster.setDamageOnTouch(false)
    for _, id in ipairs(self.kids or {}) do if world.entityExists(id) then world.sendEntityMessage(id, "sfl_remove") end end
    for _, p in ipairs(self.rig) do self.fly[p.name] = {v = vec2.withAngle(math.random() * TAU, 3 + math.random() * 5), w = sb.nrand(1.4, 0), s = {0, 0}, a = 0} end
    animator.playSound("break")
    return
  end
  local hp = status.resourcePercentage("health")
  if (hp < 0.66 and self.phase == 1) or (hp < 0.33 and self.phase == 2) then
    self.phase = self.phase + 1
    self.pace = self.pace * 1.14
    self.co, self.push, self.hold, self.tilt, self.hide, self.line, self.lockAt = nil, nil, nil, 0, nil, nil, nil
    self.rest, self.safe = 1.6, 1.4
    status.setPersistentEffects("sflturn", {{stat = "invulnerable", amount = 1}})
    animator.playSound("break")
    fx("sflring_" .. self.look.col, pos)
    fx("sflring_" .. self.look.col, pos, {-1, 0})
    shake(1, 1.6)
    ease()
  end
  if self.safe then self.safe = self.safe - dt if self.safe <= 0 then self.safe = nil status.clearPersistentEffects("sflturn") end end
  local p = prey()
  move(dt, pos, p)
  if self.co then
    if not p then self.co, self.push, self.hold, self.line, self.lockAt = nil, nil, nil, nil, nil ease() else
      local ok, err = coroutine.resume(self.co)
      if not ok then sb.logWarn("sfl titan %s: %s", self.now, err) self.push, self.hold = nil, nil end
      if coroutine.status(self.co) == "dead" then
        self.co = nil
        ease()
        animator.setAnimationState("glow", "idle")
        monster.setDamageOnTouch(false)
        self.rest = config.getParameter("breath", 1.15) / self.pace
      end
    end
  elseif p then
    self.rest = self.rest - dt
    if self.rest <= 0 then
      local a = pick()
      self.now = a.move
      self.co = coroutine.create(function() MOVES[a.move](a, self.phase) end)
    end
  end
  sendLine(p)
  pose(dt)
end

function move(dt, pos, p)
  if self.push then mcontroller.setVelocity(edge(pos, self.push)) self.post = pos[1] return end
  local x0, x1 = bounds()
  local goal = vec2.add(self.home, {math.sin(self.t * 0.4) * 6, math.sin(self.t * 0.9) * 1.5})
  if p then
    local y = floorAt(p[1], p[2]) + self.hover + math.sin(self.t * 1.1) * 1.2
    -- 大家伙守在原位：玩家离开一段距离才慢慢跟过去，跟到就停，不来回摇摆。
    self.post = self.post or pos[1]
    local gap = world.distance(p, {self.post, p[2]})[1]
    local near, far = config.getParameter("away", 9), config.getParameter("slack", 20)
    if math.abs(gap) > far then self.post = p[1] - (gap > 0 and near or -near) end
    self.post = util.clamp(self.post, x0 + 5, x1 - 5)
    goal = {self.post, math.min(y, self.home[2] + 6)}
  end
  local v = vec2.mul(world.distance(goal, pos), 1.1)
  local top = (self.hold or self.dying) and 0 or config.getParameter("speed", 13) * (self.co and 0.55 or 1)
  if vec2.mag(v) > top then v = top > 0 and vec2.mul(vec2.norm(v), top) or {0, 0} end
  -- 冲刺结束后要立刻刹住，不能滑出去。
  local rate = (vec2.mag(mcontroller.velocity()) > config.getParameter("speed", 13) + 4 and 320 or 60) * dt
  mcontroller.setVelocity(edge(pos, {approach(mcontroller.xVelocity(), v[1], rate), approach(mcontroller.yVelocity(), v[2], rate)}))
end
function approach(a, b, d) if a < b then return math.min(b, a + d) end return math.max(b, a - d) end
function edge(pos, v)
  local x0, x1 = bounds()
  if (pos[1] < x0 + 3 and v[1] < 0) or (pos[1] > x1 - 3 and v[1] > 0) then v = {0, v[2]} end
  if v[2] < 0 and pos[2] < floorAt(pos[1], pos[2]) + config.getParameter("low", 6) then v = {v[1], 0} end
  return v
end

function dyingUpdate(dt)
  self.dying = self.dying - dt
  mcontroller.setVelocity({0, -1.5})
  self.boom = (self.boom or 0) - dt
  if self.boom <= 0 then
    self.boom = 0.16
    fx(math.random() < 0.3 and "sflburstbig" or "sflburst", vec2.add(me(), {sb.nrand(5, 0), sb.nrand(5, 0)}))
    fx("sflmote_" .. self.look.col, vec2.add(me(), {sb.nrand(4, 0), sb.nrand(4, 0)}), {0, 1})
    if math.random() < 0.3 then shake(0.3, 0.8) end
  end
  if self.dying <= 0 then fx("sflring_" .. self.look.col, me()) fx("sflburstbig", me()) end
  pose(dt)
end

-- ---- 姿势
function pose(dt)
  local t = self.t
  local rate = self.castGoal > self.cast and 9 or 4
  self.cast = self.cast + util.clamp(self.castGoal - self.cast, -rate * dt, rate * dt)
  local c, ang = self.cast, {}
  local lean = util.clamp(mcontroller.xVelocity() * -0.008, -0.16, 0.16)
  self.lean = (self.lean or 0) + (lean - (self.lean or 0)) * math.min(1, dt * 4)
  self.roll = (self.roll or 0) + ((self.tilt or 0) * 0.28 - (self.roll or 0)) * math.min(1, dt * 3)
  self.at = self.at or {}
  for _, p in ipairs(self.rig) do
    local m, at, a, s = p.m, {p.at[1], p.at[2]}, 0, 1
    if m.rest then a = a + m.rest end
    if m.spin then self.turn[p.name] = self.turn[p.name] + m.spin * TAU * dt * (1 + math.abs(c) * 4) a = a - self.turn[p.name] end
    if m.sway then a = a + m.sway[1] * math.sin((t * m.sway[2] + m.sway[3]) * TAU) end
    if m.cast then a = a - m.cast * c end
    if m.bob then at[2] = at[2] + m.bob[1] * math.sin((t * m.bob[2] + m.bob[3]) * TAU) end
    if m.push then at = {at[1] + m.push[1] * c, at[2] + m.push[2] * c} end
    if m.beat then local k = (t * m.beat[2]) % 1 s = 1 + m.beat[1] * (math.exp(-((k - 0.1) / 0.06) ^ 2) + 0.6 * math.exp(-((k - 0.32) / 0.07) ^ 2)) end
    if m.orbit then
      self.turn[p.name] = self.turn[p.name] + m.orbit[2] * dt * (1 + math.max(0, c) * 3)
      local u = (self.turn[p.name] + m.orbit[3]) * TAU
      at = {at[1] + m.orbit[1] * math.cos(u), at[2] + m.orbit[1] * 0.55 * math.sin(u)}
    end
    if p.name == "beam" then a = a - self.roll end
    if m.hang then
      local b = self.rigAt and self.rigAt[m.hang[2]] or {0, 0, 0}
      local h = m.hang[3] or 0
      at = {b[1] + m.hang[1] * math.cos(b[3]) - h * math.sin(b[3]), b[2] + m.hang[1] * math.sin(b[3]) + h * math.cos(b[3])}
      a = 0.05 * math.sin(t * 1.6 + m.hang[1])
    end
    self.rigAt = self.rigAt or {}
    self.rigAt[p.name] = {at[1], at[2], a}
    local f = self.fly and self.fly[p.name]
    if f then f.v[2] = f.v[2] - 9 * dt f.s = vec2.add(f.s, vec2.mul(f.v, dt)) f.a = f.a + f.w * dt at = vec2.add(at, f.s) a = a + f.a end
    local gone = self.hide and self.hide[p.name] and self.hide[p.name] > t
    animator.resetTransformationGroup(p.name)
    animator.scaleTransformationGroup(p.name, gone and 0.001 or s)
    animator.rotateTransformationGroup(p.name, a)
    animator.translateTransformationGroup(p.name, at)
    self.at[p.name] = at
  end
  animator.resetTransformationGroup("all")
  animator.rotateTransformationGroup("all", self.lean)
end
