require "/scripts/vec2.lua"
require "/scripts/util.lua"
require "/scripts/sfl/nav.lua"

-- 舰战里的敌我舰船。每种船的数值写在各自的 monstertype 的 "ship" 里。

function init()
  self.ship = config.getParameter("ship")
  self.facing = config.getParameter("facing", -1)
  self.angle = 0
  self.guns = {}
  for i, g in ipairs(self.ship.guns or {}) do
    self.guns[i] = {cfg = g, wait = (g.cooldown or 1) * (0.4 + math.random()), left = 0, gap = 0}
  end
  self.team = config.getParameter("damageTeamType", self.ship.friendly and "friendly" or "enemy")
  monster.setDamageTeam({type = self.team, team = self.team == "friendly" and 0 or 2})
  monster.setDeathParticleBurst(nil)
  monster.setDamageBar(self.ship.bar or "Default")
  monster.setName(config.getParameter("shortdescription", ""))
  if self.ship.ghost then monster.setDamageOnTouch(false) end
  self.orbit = math.random() * math.pi * 2
  self.lane = math.random() * 0.9 - 0.45
  self.heading = self.facing > 0 and 0 or math.pi
  self.nose = self.heading
  self.lastTurn = 99
  self.wantTurn = 0
  self.passTimer = 0
  self.boarded = 0
  self.marked = 0
  self.dying = nil
  self.path = config.getParameter("path")
  self.pathSpeed = config.getParameter("pathSpeed", self.ship.speed)
  self.shieldParts = {}
  local nav = config.getParameter("nav")
  self.nav = nav and sflNav.new(nav)
  animator.setGlobalTag("mark", "")
  -- 同一套部件的另一种外观，图片文件名前面多一段
  animator.setGlobalTag("skin", config.getParameter("skin", ""))
  if animator.hasSound("engine") then animator.playSound("engine", -1) end

  message.setHandler("sfl_mark", function(_, _, t) self.marked = t end)
  message.setHandler("sfl_board", function(_, _, t)
    self.boarded = t
    status.modifyResource("health", -status.resourceMax("health") * 0.12)
  end)
  message.setHandler("sfl_path", function(_, _, p, speed) self.path = p self.pathSpeed = speed or self.pathSpeed end)
  message.setHandler("sfl_kill", function() status.setResource("health", 0) end)
  message.setHandler("sfl_remove", function() self.gone = true end)
  message.setHandler("sfl_invuln", function(_, _, v) self.invuln = v status.setPersistentEffects("sfl", v and {{stat = "invulnerable", amount = 1}} or {}) end)
  message.setHandler("sfl_health", function() return {status.resource("health"), status.resourceMax("health")} end)
  message.setHandler("sfl_stun", function(_, _, t) self.boarded = math.max(self.boarded, t) end)
  -- 坍缩鱼雷的引力：小船被拖向中心，大船只是晃一下。
  message.setHandler("sfl_pull", function(_, _, at, dt)
    if self.ship.big or self.mount then return end
    local d = world.distance(at, mcontroller.position())
    self.pulled = 0.15
    mcontroller.setVelocity(vec2.mul(vec2.norm(d), math.min(90, vec2.mag(d) * 4)))
  end)
  message.setHandler("sfl_cruise", function(_, _, goal, speed) self.goal = goal self.cruiseSpeed = speed or self.ship.speed end)
  self.goal = config.getParameter("goal")
  self.cruiseSpeed = config.getParameter("cruiseSpeed", self.ship.speed)
  self.mount = config.getParameter("mount")
  self.barrel = 0
  if self.mount then
    self.under = self.mount.under
    monster.setDamageBar("Default")
  end
  if self.ship.spinal then self.spinalWait = self.ship.spinal.wait * 0.7 end
  local tough = config.getParameter("hpFactor")
  if tough then
    status.setPersistentEffects("sflhp", {{stat = "maxHealth", effectiveMultiplier = tough}})
    status.setResource("health", status.stat("maxHealth"))
  end
  if config.getParameter("invulnerable") then status.setPersistentEffects("sfl", {{stat = "invulnerable", amount = 1}}) end
end

function shouldDie()
  if self.gone then return true end
  return not status.resourcePositive("health") and self.dying ~= nil and self.dying <= 0
end

-- 大船的炮塔是独立的怪物，跟着船走，可以一座一座打掉。
function spawnMounts()
  self.mounts = {}
  for _, m in ipairs(self.ship.mounts or {}) do
    local id = world.spawnMonster(m.type, place(m.at), {level = 1, persistent = false, mount = {parent = entity.id(), at = m.at, under = m.under}, facing = self.facing, damageTeamType = self.team})
    if id then table.insert(self.mounts, id) end
  end
end

function mountsLeft()
  self.mounts = util.filter(self.mounts or {}, function(id) return world.entityExists(id) end)
  return #self.mounts
end

function die()
  if self.gone then return end
  if self.mount then world.setProperty("sfl_guns_down", (world.getProperty("sfl_guns_down") or 0) + 1) end
  if self.team == "enemy" and self.ship.salvage then
    for _, id in ipairs(world.players()) do world.sendEntityMessage(id, "sfl_salvage", self.ship.salvage) end
    local frigate = world.getProperty("sfl_frigate")
    if frigate and world.entityExists(frigate) then world.sendEntityMessage(frigate, "sfl_kill_charge", 0.02 + self.ship.salvage * 0.01) end
  end
  world.spawnProjectile((self.ship.big or self.mount) and "sflbigboom" or "sflboom", mcontroller.position(), entity.id(), {0, 0}, false, {power = 0})
  if self.team == "enemy" and math.random() < (self.ship.repairChance or 0.25) then
    world.spawnProjectile("sflrepair", mcontroller.position(), entity.id(), {math.random() - 0.5, math.random() - 0.5}, false, {power = 0})
  end
end

function damage(args) end

function findTarget()
  self.targetTimer = (self.targetTimer or 0) - script.updateDt()
  if self.target and world.entityExists(self.target) and self.targetTimer > 0 then return self.target end
  self.targetTimer = 1.5
  if self.team == "friendly" then
    -- 目标还在射程附近就一直盯着，不在几艘船之间来回换。
    local reach = self.ship.big and 420 or 120
    if self.target and world.entityExists(self.target) and world.magnitude(world.entityPosition(self.target), mcontroller.position()) < reach * 1.2 then return self.target end
    local best = world.entityQuery(mcontroller.position(), reach, {includedTypes = {"monster"}, order = "nearest"})
    for _, id in ipairs(best) do
      if world.entityDamageTeam(id).type == "enemy" then self.target = id return id end
    end
    self.target = nil
    return nil
  end
  local frigate = world.getProperty("sfl_frigate")
  local convoy = world.getProperty("sfl_convoy") or {}
  -- 追船队还是追玩家，十几秒才重新决定一次。
  if self.ship.huntConvoy and (self.preyUntil or 0) < world.time() then
    self.preyUntil = world.time() + 12 + math.random() * 6
    self.prey = math.random() < self.ship.huntConvoy
  end
  if self.ship.huntConvoy and #convoy > 0 and (not frigate or self.prey) then
    if self.prey and self.target and self.target ~= frigate and world.entityExists(self.target) then return self.target end
    local near, best = nil, 1e9
    for _, id in ipairs(convoy) do
      if world.entityExists(id) then
        local d = world.magnitude(world.entityPosition(id), mcontroller.position())
        if d < best then near, best = id, d end
      end
    end
    if near then self.target = near return near end
  end
  self.target = frigate and world.entityExists(frigate) and frigate or nil
  return self.target
end

function update(dt)
  if self.ship.mounts and not self.mounts then spawnMounts() end
  if self.mount then
    if not world.entityExists(self.mount.parent) then
      self.gone = true
      return
    end
    follow()
  end
  if self.dying then
    self.dying = self.dying - dt
    self.boom = (self.boom or 0) - dt
    if not self.mount then mcontroller.controlApproachVelocity({0, -3}, self.ship.force or 100) end
    if self.boom <= 0 then
      self.boom = 0.2
      local w, h = self.ship.size[1] * 0.4, self.ship.size[2] * 0.35
      world.spawnProjectile("sflboom", vec2.add(mcontroller.position(), {(math.random() * 2 - 1) * w, (math.random() * 2 - 1) * h}), entity.id(), {0, 0}, false, {power = 0})
    end
    return
  end
  if not status.resourcePositive("health") then
    self.dying = self.ship.deathTime or 0.05
    if self.ship.deathMessage then world.setProperty(self.ship.deathMessage, true) end
    return
  end

  self.boarded = math.max(0, self.boarded - dt)
  if self.marked > 0 then
    self.marked = self.marked - dt
    animator.setGlobalTag("mark", self.marked > 0 and "?outline=1;33ddffcc;33ddff44" or "")
  end

  if self.ship.mountsShield then
    local shut = mountsLeft() > 0
    if shut ~= self.invuln then
      self.invuln = shut
      status.setPersistentEffects("sfl", shut and {{stat = "invulnerable", amount = 1}} or {})
    end
  end
  animator.setParticleEmitterActive("stun", self.boarded > 0)
  local target = findTarget()
  -- 出场时直接面向目标，不用先掉一次头。
  if target and not self.faced and not self.ship.fixedFacing and not self.path then
    self.facing = world.distance(world.entityPosition(target), mcontroller.position())[1] >= 0 and 1 or -1
    self.heading = self.facing > 0 and 0 or math.pi
    self.nose = self.heading
  end
  self.faced = true
  if self.pulled then
    self.pulled = self.pulled - dt
    if self.pulled <= 0 then self.pulled = nil end
  elseif self.mount then -- 炮塔的位置由母舰决定
  elseif self.path then followPath(dt)
  elseif target or self.ship.ai == "cruise" then _ENV["ai_" .. self.ship.ai](dt, target)
  else steer({0, 0}) end
  pose(dt)
  if target and self.boarded <= 0 then
    fireGuns(dt, target)
    if self.ship.spinal then fireSpinal(dt, target) end
  end
  if status.resource("health") < status.resourceMax("health") * 0.45 then animator.setParticleEmitterActive("smoke", true) end
end

-- 炮塔贴在母舰上，炮管自己转向目标。
function follow()
  local p = self.mount.parent
  local at = world.entityPosition(p)
  mcontroller.setPosition(vec2.add(at, {self.mount.at[1] * self.facing, self.mount.at[2]}))
  mcontroller.setVelocity(world.entityVelocity(p) or {0, 0})
end

-- 旗舰主炮：先沿射线画出警示线，再整条线一起开火，看到红线就要让开。
function fireSpinal(dt, target)
  local s = self.ship.spinal
  self.spinalWait = self.spinalWait - dt
  local from = place(s.offset)
  local ahead = world.distance(world.entityPosition(target), from)[1] * self.facing
  if self.spinalFire then
    self.spinalFire = self.spinalFire - dt
    if self.spinalFire <= 0 then
      self.spinalFire = nil
      world.spawnProjectile("sflspinal", vec2.add(from, {192 * self.facing, 0}), entity.id(), {self.facing, 0}, true, {power = s.power, powerMultiplier = 1, damageTeam = {type = self.team, team = 2}})
      animator.playSound("heavy")
      for _, id in ipairs(world.players()) do world.sendEntityMessage(id, "sfl_shake", 1, 1) end
    end
  elseif self.spinalWait <= 0 and ahead > 10 then
    self.spinalWait = s.wait
    self.spinalFire = s.charge
    animator.playSound("charge")
    world.spawnProjectile("sflwarnline", vec2.add(from, {192 * self.facing, 0}), entity.id(), {self.facing, 0}, true, {power = 0})
  end
end

function followPath(dt)
  local p = self.path[1]
  if not p then
    self.path = nil
    mcontroller.controlApproachVelocity({0, 0}, self.ship.force)
    if self.ship.leaveAtEnd then self.gone = true end
    return
  end
  local d = world.distance(p, mcontroller.position())
  if vec2.mag(d) < 6 then
    if #self.path > 1 or not config.getParameter("holdAtEnd") then table.remove(self.path, 1) return end
  end
  steer(vec2.mul(vec2.norm(d), math.min(self.pathSpeed, vec2.mag(d))))
end

function steer(v)
  if self.nav and not self.path then
    local pos = mcontroller.position()
    if self.nav:clear(pos) then
      self.escape = nil
      v = self.nav:steer(pos, v, util.clamp(vec2.mag(mcontroller.velocity()) * 0.5, 8, 28))
    else
      v = escapeWreck(pos)
    end
  end
  mcontroller.controlApproachVelocity(v, self.ship.force)
  return v
end

-- 贴进残骸时直接退回最近的空处；真的卡进墙里就暂时穿过去，不会留在打不到的地方。
function escapeWreck(pos)
  if not self.escape then self.escape = {to = self.nav:nearest(pos), time = 0} end
  local e = self.escape
  if not e.to then return {0, 0} end
  e.time = e.time + script.updateDt()
  if e.time > 0.8 then mcontroller.controlParameters({collisionEnabled = false}) end
  local d = world.distance(e.to, pos)
  return vec2.mul(vec2.norm(d), math.max(self.ship.speed, 14))
end

function separation()
  local push = {0, 0}
  for _, id in ipairs(world.entityQuery(mcontroller.position(), self.ship.size[1] * 0.8 + 6, {includedTypes = {"monster"}, withoutEntityId = entity.id()})) do
    local d = world.distance(mcontroller.position(), world.entityPosition(id))
    local m = math.max(1, vec2.mag(d))
    push = vec2.add(push, vec2.mul(d, 14 / (m * m)))
  end
  return vec2.mul(push, self.ship.speed * 0.4)
end

function angleOf(v) return math.atan(v[2], v[1]) end

function approachAngle(from, to, step)
  return from + util.clamp(util.angleDiff(from, to), -step, step)
end

-- 截击艇像飞机一样飞：机头有最大转向速度，掠过目标后先冲出去，再绕一个弧回来。
function ai_fighter(dt, target)
  local d = world.distance(world.entityPosition(target), mcontroller.position())
  local m = vec2.mag(d)
  self.passTimer = self.passTimer - dt
  if self.passTimer <= 0 then
    self.attackTime = (self.attackTime or 0) + dt
    if m < 26 or (m < 60 and self.attackTime > 5) then
      self.attackTime = 0
      self.passTimer = 2.2 + math.random()
      self.breakaway = self.heading + (math.random() < 0.5 and -1 or 1) * (0.3 + math.random() * 0.5)
    end
  end
  local want
  if (self.avoidTime or 0) > 0 then
    self.avoidTime = self.avoidTime - dt
    want = self.avoid
  elseif self.passTimer > 0 then
    want = self.breakaway
  else
    local lead = vec2.add(d, vec2.mul(world.entityVelocity(target) or {0, 0}, 0.3))
    want = angleOf(vec2.add(vec2.mul(vec2.norm(lead), self.ship.speed), vec2.mul(separation(), 0.5)))
  end
  self.heading = approachAngle(self.heading, want, dt * 2.3)
  local v = vec2.withAngle(self.heading, self.ship.speed)
  local out = steer(v)
  -- 被残骸挡住就认准绕行方向飞一小段，不在两个方向之间摇摆。
  if vec2.mag(out) > 1 then
    local a = angleOf(out)
    if math.abs(util.angleDiff(a, self.heading)) > 0.1 then
      self.avoid, self.avoidTime = a, 0.5
      self.heading = approachAngle(self.heading, a, dt * 9)
      if self.passTimer > 0 then self.breakaway = a end
    end
  end
end

-- 炮艇和驱逐舰守在目标的左侧或右侧开火。只有目标真的绕到身后一阵子，才换边。
function keepRange(target, near, far, swing)
  local dt = script.updateDt()
  local d = world.distance(mcontroller.position(), world.entityPosition(target))
  if not self.side then self.side = d[1] >= 0 and 1 or -1 end
  self.sideTime = d[1] * self.side < -12 and (self.sideTime or 0) + dt or 0
  if self.sideTime > 2.5 then self.side, self.sideTime = -self.side, 0 end
  self.orbit = self.orbit + dt * 0.5
  local range = (near + far) * 0.5
  local goal = {self.side * range * (1 + 0.1 * math.cos(self.orbit * 0.7)), range * (self.lane + 0.3 * swing * math.sin(self.orbit))}
  local to = vec2.sub(goal, d)
  local v = vec2.mul(vec2.norm(to), self.ship.speed * math.min(1, vec2.mag(to) / 18))
  steer(vec2.add(v, vec2.mul(separation(), 0.6)))
end

function ai_gunboat(dt, target) keepRange(target, 58, 84, 0.7) end
function ai_destroyer(dt, target) keepRange(target, 78, 100, 0.5) end
function ai_hold(dt, target) steer({0, 0}) end
function ai_mounted() end
-- 巨舰巡航：平稳地驶向指定位置，到了就停住。
function ai_cruise(dt)
  local v = {0, 0}
  if self.goal then
    local d = world.distance(self.goal, mcontroller.position())
    v = vec2.mul(vec2.norm(d), math.min(self.cruiseSpeed, vec2.mag(d) * 0.5))
  end
  mcontroller.controlApproachVelocity(v, self.ship.force)
end
function ai_mine(dt, target)
  local d = world.distance(world.entityPosition(target), mcontroller.position())
  if vec2.mag(d) < 34 then
    self.armed = true
    steer(vec2.mul(vec2.norm(d), self.ship.speed))
  else
    steer({0, 0})
  end
  if vec2.mag(d) < (self.ship.triggerRange or 12) then
    world.spawnProjectile("sflmineblast", mcontroller.position(), entity.id(), {0, 0}, false, {power = self.ship.blast or 60, damageTeam = {type = "enemy", team = 2}})
    status.setResource("health", 0)
  end
end

-- 引擎每一帧都按移动控制器的朝向重设翻转；只改动画的话，两边会打架，看起来就是左右来回摆。
function face()
  mcontroller.controlFace(self.facing < 0 and -1 or 1)
  animator.setFlipped(self.facing < 0)
end

function pose(dt)
  local v = mcontroller.velocity()
  if self.ship.ai == "mounted" then
    local target = self.target and world.entityExists(self.target) and world.entityPosition(self.target)
    if target then
      local d = world.distance(target, place(self.ship.pivot))
      local want = math.atan(d[2] * (self.under and -1 or 1), d[1] * self.facing)
      self.barrel = self.barrel + util.angleDiff(self.barrel, want) * math.min(1, dt * 6)
    end
    face()
    animator.resetTransformationGroup("body")
    if self.under then animator.scaleTransformationGroup("body", {1, -1}) end
    animator.resetTransformationGroup("barrel")
    animator.rotateTransformationGroup("barrel", self.barrel, self.ship.pivot)
    if self.under then mcontroller.setRotation(math.pi) end
    return
  elseif self.ship.level then
    self.angle = 0
  elseif self.ship.spin then
    self.angle = self.angle + dt * self.ship.spin
  elseif self.ship.turning then
    if vec2.mag(v) > 3 then self.nose = approachAngle(self.nose, angleOf(v), dt * 6) end
    local c = math.cos(self.nose)
    if c * self.facing < -0.2 and not self.turn then self.turn = {time = 0, length = 0.26} end
    updateTurn(dt)
    self.angle = util.angleDiff(0, self.facing > 0 and self.nose or math.pi - self.nose)
  else
    local ref = self.path and v[1] or (self.target and world.entityExists(self.target) and world.distance(world.entityPosition(self.target), mcontroller.position())[1])
    local big = self.ship.big
    local margin = self.path and 6 or self.ship.size[1] * 0.35
    self.lastTurn = self.lastTurn + dt
    if ref and ref * self.facing < -margin and not self.ship.fixedFacing then self.wantTurn = self.wantTurn + dt else self.wantTurn = 0 end
    -- 目标在身后停留一阵子才掉头，掉完头一段时间内不再掉。
    if self.wantTurn > (big and 1.8 or 1.3) and self.lastTurn > (big and 14 or 9) and not self.turn then
      self.turn = {time = 0, length = big and 1.1 or 0.6}
      self.lastTurn = 0
    end
    updateTurn(dt)
    self.angle = self.angle + (util.clamp(v[2] / 40, -0.12, 0.12) - self.angle) * math.min(1, dt * 3)
  end
  face()
  animator.resetTransformationGroup("body")
  if self.turn then
    local k = math.max(0.12, math.abs(math.cos(self.turn.time / self.turn.length * math.pi)))
    animator.scaleTransformationGroup("body", self.ship.turning and {1, k} or {k, 1})
  end
  animator.rotateTransformationGroup("body", self.angle)
  mcontroller.setRotation(self.angle * self.facing)
end

-- 掉头动画：小艇横滚，大船慢慢转过来，转到一半时换朝向。
function updateTurn(dt)
  local t = self.turn
  if not t then return end
  t.time = t.time + dt
  if not t.done and t.time >= t.length / 2 then
    t.done = true
    self.facing = -self.facing
  end
  if t.time >= t.length then self.turn = nil end
end

function place(offset)
  local o = vec2.rotate(offset, self.angle)
  if self.under then o[2] = -o[2] end
  return vec2.add(mcontroller.position(), {o[1] * self.facing, o[2]})
end

function fireGuns(dt, target)
  local tp = world.entityPosition(target)
  if not tp then return end
  local tv = world.entityVelocity(target) or {0, 0}
  local slow = (world.getProperty("sfl_precog") or 0) > world.time()
  local range = vec2.mag(world.distance(tp, mcontroller.position()))
  for _, g in ipairs(self.guns) do
    local c = g.cfg
    g.wait = g.wait - dt
    if g.left > 0 then
      g.gap = g.gap - dt
      if g.gap <= 0 then
        g.gap = c.burstGap or 0.12
        g.left = g.left - 1
        local from = place(c.offset or {0, 0})
        if c.barrel then from = place(vec2.add(self.ship.pivot, vec2.withAngle(self.barrel, c.barrel))) end
        local speed = (c.speed or 60) * (slow and 0.5 or 1)
        local d = world.distance(tp, from)
        local t = vec2.mag(d) / speed
        local lead = vec2.add(d, vec2.mul(tv, t * (c.lead or 0.5)))
        local dir = c.forward and {math.cos(self.angle) * self.facing, math.sin(self.angle)} or vec2.norm(lead)
        dir = vec2.rotate(dir, sb.nrand(c.spread or 0.04, 0))
        if c.ring then dir = vec2.withAngle((g.turn or 0) + g.left * 2 * math.pi / c.ring) end
        world.spawnProjectile(c.projectile or "sflredbolt", from, entity.id(), dir, false, {
          power = c.power or 8, powerMultiplier = 1, speed = speed, target = target, aimPosition = tp,
          damageTeam = {type = self.team, team = self.team == "friendly" and 0 or 2}
        })
        if animator.hasSound(c.sound or "fire") then animator.playSound(c.sound or "fire") end
      end
    elseif g.wait <= 0 then
      local ok = range < (c.range or 80)
      if ok and c.forward then
        local fwd = {math.cos(self.angle) * self.facing, math.sin(self.angle)}
        ok = vec2.dot(fwd, vec2.norm(world.distance(tp, mcontroller.position()))) > 0.93
      end
      if ok and c.arc then
        local d = world.distance(tp, place(c.offset or {0, 0}))
        ok = (c.arc == "up" and d[2] > -8) or (c.arc == "down" and d[2] < 8) or c.arc == "all"
      end
      if ok then
        g.wait = (c.cooldown or 2) * (0.85 + math.random() * 0.3)
        g.left = c.burst or 1
        g.turn = math.random() * math.pi
        g.gap = 0
      end
    end
  end
end

function uninit() end
