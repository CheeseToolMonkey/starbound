require "/scripts/vec2.lua"
require "/scripts/util.lua"

-- 赤环突击队长：举盾推进、点射、抓钩拖人、跃起投弹。盾打碎后会有一段破绽。
SHIELD = 150

function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Special")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.shield = SHIELD
  self.dir = -1
  self.phase = 1
  self.time = 0
  self.home = mcontroller.position()
  message.setHandler("sfl_shieldHit", function(_, _, n)
    if self.shield <= 0 then return end
    self.shield = self.shield - n
    animator.playSound("clang")
    animator.burstParticleEmitter("spark")
    if self.shield <= 0 then
      animator.playSound("break")
      set("stunned", 3.2)
    end
  end)
  message.setHandler("sfl_hooked", function(_, _, id) self.hooked = id set("slam", 0.75) end)
  message.setHandler("sfl_remove", function() self.gone = true end)
  message.setHandler("sfl_kill", function() status.setResource("health", 0) end)
  set("guard", 1.5)
end

function shouldDie() return self.gone or not status.resourcePositive("health") end

function die()
  if self.gone then return end
  for i = -1, 1 do world.spawnProjectile("sflfootboom", vec2.add(mcontroller.position(), {i * 2, 0}), entity.id(), {0, 0}, false, {power = 0}) end
end

function set(name, time)
  self.state, self.time, self.age, self.step = name, time, 0, 0
end

function guard(on)
  on = on and self.shield > 0
  if self.guarding ~= on or self.guardDir ~= self.dir then
    self.guarding, self.guardDir = on, self.dir
    world.sendEntityMessage(entity.id(), "sfl_guard", on, self.dir)
  end
end

function choose(range)
  if self.phase > 1 and math.random() < 0.3 then return set("leap", 1.6) end
  if range > 9 and math.random() < 0.55 then return set("hook", 1.1) end
  if range > 6 or math.random() < 0.4 then return set("shoot", 1.7) end
  return set("bash", 0.8)
end

function update(dt)
  local id = world.playerQuery(mcontroller.position(), 90, {order = "nearest"})[1]
  if not id or world.entityHealth(id)[1] <= 0 then
    animator.setAnimationState("body", "idle")
    guard(true)
    return
  end
  local d = world.distance(world.entityPosition(id), mcontroller.position())
  local range = vec2.mag(d)
  local hp = status.resourcePercentage("health")
  if (hp < 0.62 and self.phase == 1) or (hp < 0.3 and self.phase == 2) then
    self.phase = self.phase + 1
    world.sendEntityMessage("sfl_scene", "sfl_event", "boss_help" .. (self.phase - 1))
    self.shield = SHIELD
  end
  self.age = self.age + dt
  self.time = self.time - dt
  local s = self.state
  if s ~= "stunned" and s ~= "slam" and s ~= "leap" and s ~= "bash" and math.abs(d[1]) > 1.5 then self.dir = d[1] >= 0 and 1 or -1 end
  local body = "idle"
  guard(s == "guard" or s == "hook" and self.age < 0.5)

  if s == "guard" then
    if math.abs(d[1]) > 4 then
      mcontroller.controlMove(self.dir, false)
      mcontroller.controlParameters({walkSpeed = 5 + self.phase * 1.5})
      body = "walk"
      if math.abs(mcontroller.xVelocity()) < 0.5 and mcontroller.onGround() and self.age > 0.4 then mcontroller.controlJump() end
    end
    if self.time <= 0 then choose(range) end
  elseif s == "shoot" then
    if self.step == 0 then animator.playSound("warn") self.step = 1 self.next = 0.55 end
    body = self.phase >= 2 and "duck" or "idle"
    if self.age > self.next and self.step <= 4 + self.phase * 2 then
      self.step = self.step + 1
      self.next = self.age + 0.12
      local from = vec2.add(mcontroller.position(), {self.dir * 2.4, body == "duck" and -0.9 or 0.1})
      local dir = vec2.rotate(vec2.norm(world.distance(world.entityPosition(id), from)), sb.nrand(0.05, 0))
      world.spawnProjectile("sflfootbolt", from, entity.id(), dir, false, {power = 7, speed = 48, damageTeam = {type = "enemy", team = 2}})
      animator.playSound("fire")
    end
    if self.time <= 0 then set("guard", 1.8) end
  elseif s == "hook" then
    body = self.age > 0.45 and "hook" or "idle"
    if self.step == 0 and self.age > 0.5 then
      self.step = 1
      animator.playSound("hook")
      world.spawnProjectile("sflhook", vec2.add(mcontroller.position(), {self.dir * 1.5, 0.3}), entity.id(), vec2.norm(d), false, {damageTeam = {type = "enemy", team = 2}})
    end
    if self.time <= 0 then set("guard", 1.4) end
  elseif s == "slam" or s == "bash" then
    body = "slam"
    if self.step == 0 and self.age > (s == "slam" and 0.5 or 0.35) then
      self.step = 1
      animator.playSound("slam")
      world.spawnProjectile("sflfootboom", vec2.add(mcontroller.position(), {self.dir * 2.5, -0.5}), entity.id(), {0, 0}, false, {power = s == "slam" and 18 or 12, damageTeam = {type = "enemy", team = 2}})
      mcontroller.addMomentum({self.dir * 30, 0})
    end
    if self.time <= 0 then set("guard", 1.8) end
  elseif s == "leap" then
    body = "jump"
    if self.step == 0 then
      self.step = 1
      mcontroller.setVelocity({util.clamp(d[1] * 1.5, -28, 28), 40})
    end
    if self.step <= 3 and self.age > 0.25 + self.step * 0.18 then
      self.step = self.step + 1
      world.spawnProjectile("sflgrenade", mcontroller.position(), entity.id(), {sb.nrand(0.5, 0), -0.4}, false, {damageTeam = {type = "enemy", team = 2}})
    end
    if self.age > 0.8 and mcontroller.onGround() then set("guard", 1.5) end
  elseif s == "stunned" then
    body = "duck"
    if self.time <= 0 then self.shield = SHIELD set("guard", 1.2) end
  end
  animator.setAnimationState("body", body)
  animator.setAnimationState("shield", (self.shield <= 0 or s == "shoot" or s == "slam" or s == "leap") and "off" or (self.shield < SHIELD * 0.5 and "hurt" or "on"))
  mcontroller.controlFace(self.dir)
  animator.setFlipped(self.dir < 0)
  monster.setDamageOnTouch(s == "guard" or s == "bash")
end
