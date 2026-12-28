require "/scripts/vec2.lua"

-- 货闸炮：跟随，三节灯，锁死落点，开火，散热。落点打在哪里由位置判定，不靠弹丸碰撞。
-- 坐标 FRAME 是相对炮心的一块区域，落在里面就算打中了闸。
local FOLLOW, LOCK, REST = 1.35, 0.95, 1.9
local FRAME = {15.1, -12.6, 19.7, -7.4}

function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Default")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.home = mcontroller.position()
  self.angle, self.rest, self.t = -0.6, 1.5, 0
  message.setHandler("sfl_remove", function() self.gone = true end)
  message.setHandler("sfl_hush", function() self.quiet = true stop() end)
  message.setHandler("sfl_demo", function(_, _, d) self.demo = vec2.add(self.home, d) self.rest = 0 end)
  message.setHandler("sfl_gun", function() return {mode = self.mode, t = self.t, at = self.at, shots = self.shots or 0} end)
end

function shouldDie() return self.gone or not status.resourcePositive("health") end

function die()
  if not self.gone then world.spawnProjectile("sflburstbig", self.home, entity.id(), {0, 0}, false, {power = 0}) end
end

function stop()
  self.mode, self.at, self.demo = nil, nil, nil
  look("idle")
  monster.setAnimationParameter("line", nil)
end

function look(s) if animator.animationState("body") ~= s then animator.setAnimationState("body", s) end end

function muzzle() return vec2.add(self.home, vec2.rotate({4.6, -0.2}, self.angle)) end

-- 炮管有转速，所以跟随的时候肉眼看得出它在追
function turn(to, dt)
  local d = world.distance(to, self.home)
  local goal = math.atan(d[2], d[1])
  local diff = (goal - self.angle + math.pi) % (2 * math.pi) - math.pi
  self.angle = self.angle + math.max(-3 * dt, math.min(3 * dt, diff))
end

function update(dt)
  mcontroller.setVelocity({0, 0})
  mcontroller.setPosition(self.home)
  mcontroller.controlFace(1)
  animator.resetTransformationGroup("aim")
  animator.rotateTransformationGroup("aim", self.angle)
  if self.quiet then return end
  self.rest = self.rest - dt
  if not self.mode then
    if self.rest > 0 then return end
    self.id = not self.demo and world.playerQuery(self.home, 34, {order = "nearest"})[1]
    if not self.demo and not self.id then return end
    self.mode, self.t, self.stage = "follow", 0, 0
  end
  self.t = self.t + dt
  if self.mode == "follow" then
    local goal = self.demo or (self.id and world.entityPosition(self.id))
    if not goal then return stop() end
    -- 游标滑过去，不是瞬移
    self.at = self.at or goal
    local d = world.distance(goal, self.at)
    local step = 26 * dt
    self.at = vec2.mag(d) <= step and goal or vec2.add(self.at, vec2.mul(vec2.norm(d), step))
    turn(self.at, dt)
    local n = math.min(3, math.floor(self.t / FOLLOW * 3) + 1)
    if n ~= self.stage then self.stage = n look(({"one", "two", "three"})[n]) animator.playSound("tick") end
    if self.t >= FOLLOW then self.mode, self.t = "lock", 0 look("hot") animator.playSound("lock") end
  elseif self.mode == "lock" then
    turn(self.at, dt)
    if self.t >= LOCK then fire() end
  elseif self.t >= 0.18 then
    self.rest = REST
    stop()
  end
  if self.mode then monster.setAnimationParameter("line", {from = muzzle(), to = self.at, mode = self.mode}) end
end

function fire()
  self.mode, self.t, self.shots = "hit", 0, (self.shots or 0) + 1
  animator.playSound("fire")
  world.spawnProjectile("sflfootboom", self.at, entity.id(), {0, 0}, false, {power = self.demo and 0 or 26, damageTeam = {type = "enemy", team = 2}})
  local d = world.distance(self.at, self.home)
  if self.demo then world.sendEntityMessage("sfl_scene", "sfl_mark", "plate")
  elseif d[1] >= FRAME[1] and d[1] <= FRAME[3] and d[2] >= FRAME[2] and d[2] <= FRAME[4] then world.sendEntityMessage("sfl_scene", "sfl_mark", "hit") end
  self.demo = nil
end
