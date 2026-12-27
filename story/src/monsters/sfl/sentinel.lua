require "/scripts/vec2.lua"

-- 守钟者：悬浮、发射环形弹幕，每次重击前先变色并鸣响。
function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Default")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.home = mcontroller.position()
  self.t = math.random() * 6
  self.wait = 2 + math.random()
  self.mode = "drift"
  message.setHandler("sfl_remove", function() self.gone = true end)
end

function shouldDie() return self.gone or not status.resourcePositive("health") end

function die()
  if not self.gone then world.spawnProjectile("sflfootboom", mcontroller.position(), entity.id(), {0, 0}, false, {power = 0}) end
end

function shoot(dir, speed, power)
  world.spawnProjectile("sflfootbolt", mcontroller.position(), entity.id(), dir, false, {power = power, speed = speed, damageTeam = {type = "enemy", team = 2}})
end

function update(dt)
  mcontroller.controlFace(1)
  self.t = self.t + dt
  local id = world.playerQuery(mcontroller.position(), 70, {order = "nearest"})[1]
  local goal = vec2.add(self.home, {math.cos(self.t * 0.6) * 10, math.sin(self.t * 1.1) * 4})
  if id then
    local p = world.entityPosition(id)
    goal = {self.home[1] * 0.4 + p[1] * 0.6 + math.cos(self.t * 0.8) * 14, p[2] + 11 + math.sin(self.t * 1.3) * 4}
  end
  local d = world.distance(goal, mcontroller.position())
  local v = vec2.mul(d, 1.2)
  if vec2.mag(v) > 14 then v = vec2.mul(vec2.norm(v), 14) end
  if self.mode ~= "drift" then v = {0, 0} end
  mcontroller.controlApproachVelocity(v, 60)
  if not id then return end
  self.wait = self.wait - dt
  local aim = vec2.norm(world.distance(world.entityPosition(id), mcontroller.position()))
  if self.mode == "drift" and self.wait <= 0 then
    self.count = (self.count or 0) + 1
    if self.count % 3 == 0 then
      self.mode, self.wait, self.step = "ring", 0.9, 0
      animator.setAnimationState("body", "angry")
      animator.playSound("hum")
    else
      self.wait = 1.7
      for i = -1, 1 do shoot(vec2.rotate(aim, i * 0.18), 36, 8) end
      animator.playSound("fire")
    end
  elseif self.mode == "ring" and self.wait <= 0 then
    for i = 0, 11 do shoot(vec2.rotate(aim, i * math.pi / 6 + self.step * 0.26), 24, 9) end
    animator.playSound("fire")
    self.step = self.step + 1
    self.wait = 0.55
    if self.step >= 2 then
      self.mode, self.wait = "drift", 1.6
      animator.setAnimationState("body", "calm")
    end
  end
end
