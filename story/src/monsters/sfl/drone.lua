require "/scripts/vec2.lua"

-- 小型无人机：绕着目标飘，隔一会儿打一发。
function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Default")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.home = mcontroller.position()
  self.angle = math.random() * 6.28
  self.wait = 1 + math.random() * 1.5
  self.power = config.getParameter("shotPower", 6)
  message.setHandler("sfl_remove", function() self.gone = true end)
end

function shouldDie() return self.gone or not status.resourcePositive("health") end

function die()
  if not self.gone then world.spawnProjectile("sflfootboom", mcontroller.position(), entity.id(), {0, 0}, false, {power = 0}) end
end

function update(dt)
  self.angle = self.angle + dt * 1.1
  local id = world.playerQuery(mcontroller.position(), 38, {order = "nearest"})[1]
  local seen = id and not world.lineTileCollision(mcontroller.position(), world.entityPosition(id))
  if seen then self.alert = 4 end
  self.alert = math.max(0, (self.alert or 0) - dt)
  local goal = self.home
  if id and self.alert > 0 then goal = vec2.add(world.entityPosition(id), {math.cos(self.angle) * 12, 7 + math.sin(self.angle * 1.7) * 3}) end
  local d = world.distance(goal, mcontroller.position())
  mcontroller.controlApproachVelocity(vec2.mag(d) > 1 and vec2.mul(vec2.norm(d), math.min(11, vec2.mag(d) * 2)) or {0, 0}, 40)
  local side = id and world.distance(world.entityPosition(id), mcontroller.position())[1] or 0
  if math.abs(side) > 3 then self.side = side > 0 and 1 or -1 end
  mcontroller.controlFace(self.side or 1)
  animator.setFlipped(self.side == -1)
  self.wait = self.wait - dt
  if seen and self.wait <= 0 then
    self.wait = 1.8 + math.random() * 1.2
    local dir = vec2.rotate(vec2.norm(world.distance(world.entityPosition(id), mcontroller.position())), sb.nrand(0.06, 0))
    world.spawnProjectile("sflfootbolt", mcontroller.position(), entity.id(), dir, false, {power = self.power, speed = 34, damageTeam = {type = "enemy", team = 2}})
    animator.playSound("fire")
  end
end
