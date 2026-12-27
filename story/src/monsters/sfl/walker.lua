require "/scripts/vec2.lua"
require "/scripts/util.lua"

-- 攻城步行机“破门者”。先打掉两条腿，机身坠地后驾驶舱才会露出来。
LEG = 9.4       -- 腿的一半高度
RIDE = 23.5     -- 机身中心离地高度

function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("None")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  status.setPersistentEffects("sfl", {{stat = "invulnerable", amount = 1}})
  self.home = mcontroller.position()
  self.facing = -1
  self.walk = 0
  self.down = {}
  self.stomp = {0, 0}
  self.cannon, self.mg, self.step, self.burst = 4, 6, 9, 0
  self.mode = "stand"
  message.setHandler("sfl_legDown", function(_, _, side) self.down[side] = true self.lurch = 1.2 end)
  message.setHandler("sfl_remove", function() self.gone = true end)
  message.setHandler("sfl_break", function() if self.mode == "down" then status.setResource("health", 0) end end)
  message.setHandler("sfl_walkerState", function() return {mode = self.mode, down = self.down, hp = status.resource("health")} end)
end

function shouldDie() return self.gone or (self.mode == "dead" and self.time <= 0) end
function die() end

function ground(x)
  local y = mcontroller.position()[2]
  local hit = world.lineTileCollisionPoint({x, y - 4}, {x, y - 70}, {"Block", "Dynamic"})
  return hit and hit[1][2] or y - RIDE
end

function legs()
  if not self.legs then
    self.legs = {}
    for side = 1, 2 do
      self.legs[side] = world.spawnMonster("sflwalkerleg", vec2.add(mcontroller.position(), {side * 8 - 12, -14}), {level = 1, persistent = false, owner = entity.id(), side = side, sflScale = config.getParameter("sflScale")})
    end
  end
  local pos = mcontroller.position()
  for side, id in ipairs(self.legs) do
    local x = (side == 1 and -5.5 or 5) * -self.facing
    local swing = self.mode == "stand" and math.sin(self.walk + side * math.pi) * 0.22 or 0
    local lift = self.stomp[side] > 0 and 3.5 or math.max(0, math.cos(self.walk + side * math.pi)) * 1.6 * math.min(1, math.abs(mcontroller.xVelocity()) / 3)
    if self.mode == "down" then swing = side == 1 and 0.9 or -0.9 lift = 3 end
    if id and world.entityExists(id) then
      world.sendEntityMessage(id, "sfl_pose", vec2.add(pos, {x, -5.5 - LEG + 1 + lift}), swing * -self.facing, self.facing > 0)
    end
  end
end

function update(dt)
  local pos = mcontroller.position()
  local id = world.playerQuery(pos, 320, {order = "nearest"})[1]
  local target = id and world.entityPosition(id)
  if self.cheat then
    for _, l in ipairs(self.legs or {}) do world.sendEntityMessage(l, "sfl_break") end
    self.down = {true, true}
    self.cheat = nil
  end
  if self.mode == "dead" then
    self.time = self.time - dt
    self.boom = (self.boom or 0) - dt
    if self.boom <= 0 then
      self.boom = 0.22
      world.spawnProjectile(math.random() < 0.3 and "sflbigboom" or "sflboom", vec2.add(pos, {math.random(-14, 14), math.random(-6, 6)}), entity.id(), {0, 0}, false, {power = 0})
    end
    mcontroller.setVelocity({0, 0})
    return
  end
  if self.mode == "stand" then stand(dt, pos, target) else fallen(dt, pos, target) end
  legs()
  -- 引擎每一帧都按移动控制器的朝向重设翻转；只改动画的话，两边会打架，看起来就是左右来回摆。
  mcontroller.controlFace(self.facing)
  animator.setFlipped(self.facing > 0)
  animator.resetTransformationGroup("body")
  animator.rotateTransformationGroup("body", self.tilt or 0)
end

function stand(dt, pos, target)
  if self.down[1] and self.down[2] then
    self.mode, self.fall = "down", 0
    animator.playSound("crash")
    return
  end
  local limp = (self.down[1] or self.down[2]) and 0.5 or 1
  local want = 0
  if target then
    local d = world.distance(target, pos)[1]
    -- 只有玩家真的绕到背后很远、并且待了一阵，才转一次身；不会跟着玩家左右摇摆。
    self.behind = d * self.facing < -14 and (self.behind or 0) + dt or 0
    if self.behind > 2.5 and self.stomp[1] <= 0 and self.stomp[2] <= 0 then self.facing, self.behind = -self.facing, -4 end
    local ahead = d * self.facing
    if self.going then self.going = ahead > 30 elseif ahead > 44 then self.going = true end
    if self.going then want = 5 * self.facing end
    want = want * limp
    if pos[1] + want * dt < self.home[1] - 170 or pos[1] + want * dt > self.home[1] + 50 then want = 0 end
  end
  local vx = util.clamp(want - mcontroller.xVelocity(), -8 * dt, 8 * dt) + mcontroller.xVelocity()
  local before = math.floor(self.walk / math.pi)
  self.walk = self.walk + math.abs(vx) * dt * 0.42
  if math.floor(self.walk / math.pi) ~= before then
    animator.playSound("step")
    for _, p in ipairs(world.playerQuery(pos, 70)) do world.sendEntityMessage(p, "sfl_shake", 0.4, 0.5) end
  end
  self.lurch = math.max(0, (self.lurch or 0) - dt)
  local base = (ground(pos[1] - 6) + ground(pos[1] + 6)) / 2 + RIDE - self.lurch * 3 - (limp < 1 and 1.5 or 0)
  mcontroller.setVelocity({vx, util.clamp((base + math.sin(self.walk * 2) * 0.4 - pos[2]) * 4, -20, 20)})
  self.tilt = (limp < 1 and (self.down[1] and 0.1 or -0.1) or 0) + math.sin(self.walk) * 0.02
  if not target then return end
  attack(dt, pos, target, 1)
  -- 站到脚下会被踩
  self.step = self.step - dt
  for side = 1, 2 do
    if self.stomp[side] > 0 then
      self.stomp[side] = self.stomp[side] - dt
      if self.stomp[side] <= 0 then
        local x = pos[1] + (side == 1 and -5.5 or 5) * -self.facing - 2
        local y = ground(x) + 3
        animator.playSound("crash")
        for _, dir in ipairs({-1, 1}) do world.spawnProjectile("sflwave", {x + dir * 4, y}, entity.id(), {dir, 0}, false, {damageTeam = {type = "enemy", team = 2}}) end
        for _, p in ipairs(world.playerQuery(pos, 70)) do world.sendEntityMessage(p, "sfl_shake", 0.8, 1) end
      end
    end
  end
  if self.step <= 0 and math.abs(world.distance(target, pos)[1]) < 22 then
    local side = math.random(2)
    if self.down[side] then side = 3 - side end
    self.stomp[side] = 0.9
    self.step = 5
  end
end

function fallen(dt, pos, target)
  self.fall = self.fall + dt
  local base = (ground(pos[1] - 9) + ground(pos[1] + 9)) / 2 + 8.5
  mcontroller.setVelocity({0, util.clamp((base - pos[2]) * 5, -45, 20)})
  self.tilt = 0.06 * -self.facing
  if not self.opened and self.fall > 1 then
    self.opened = true
    animator.setAnimationState("body", "open")
    status.clearPersistentEffects("sfl")
    monster.setDamageBar("Special")
    world.sendEntityMessage("sfl_scene", "sfl_event", "boss_help2")
    for _, p in ipairs(world.playerQuery(pos, 90)) do world.sendEntityMessage(p, "sfl_shake", 2, 1.5) end
  end
  if not status.resourcePositive("health") then
    self.mode, self.time = "dead", 4
    for _, l in ipairs(self.legs or {}) do if l and world.entityExists(l) then world.sendEntityMessage(l, "sfl_pose", {pos[1], pos[2] - 200}, 0, false) end end
    return
  end
  if target and self.fall > 2.5 then attack(dt, pos, target, 0.65) end
end

function attack(dt, pos, target, pace)
  local dir = self.facing
  self.cannon = self.cannon - dt
  if self.cannon <= 0 then
    self.shells = (self.shells or 0) + 1
    self.cannon = self.shells % 3 == 0 and 4.2 * pace or 0.7
    local from = vec2.add(pos, {dir * 18, -0.6})
    local aim = lob(from, vec2.add(target, {sb.nrand(4, 0), 0}), 58)
    if aim then
      world.spawnProjectile("sflshell", from, entity.id(), aim, false, {speed = 58})
      animator.playSound("cannon")
    end
  end
  self.mg = self.mg - dt
  if self.mg <= 0 then
    if self.burst <= 0 then self.burst = 12 self.sweep = 0.35 end
    self.burst = self.burst - 1
    self.mg = self.burst > 0 and 0.09 or 5 * pace
    self.sweep = self.sweep - 0.06
    local from = vec2.add(pos, {dir * 12, -2.7})
    local aim = vec2.rotate(vec2.norm(world.distance(target, from)), self.sweep * dir)
    world.spawnProjectile("sflfootbolt", from, entity.id(), aim, false, {power = 7, speed = 52, timeToLive = 2.5, damageTeam = {type = "enemy", team = 2}})
    animator.playSound("mg")
  end
end

function lob(from, to, speed)
  local d = world.distance(to, from)
  local g = world.gravity(from) * 0.55
  local x, y, v2 = math.abs(d[1]), d[2], speed * speed
  local root = v2 * v2 - g * (g * x * x + 2 * y * v2)
  if root < 0 then return nil end
  local a = math.atan(v2 - math.sqrt(root), g * x)
  return {math.cos(a) * (d[1] < 0 and -1 or 1), math.sin(a)}
end
