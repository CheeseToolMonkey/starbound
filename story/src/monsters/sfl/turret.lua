require "/scripts/vec2.lua"

-- 固定火炮：对远处的玩家抛射炮弹，只有挖掘机能把它碾坏。
function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Default")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.wait = 2 + math.random() * 4
  message.setHandler("sfl_crush", function() self.crushed = true end)
  message.setHandler("sfl_remove", function() self.gone = true end)
end

function shouldDie() return self.gone or self.crushed or not status.resourcePositive("health") end

function die()
  if not self.gone then world.spawnProjectile("sflbigboom", mcontroller.position(), entity.id(), {0, 0}, false, {power = 0}) end
end

function lob(from, to, speed)
  local d = world.distance(to, from)
  local g = world.gravity(from) * 0.55
  local x, y, v2 = math.abs(d[1]), d[2], speed * speed
  local root = v2 * v2 - g * (g * x * x + 2 * y * v2)
  if root < 0 then return nil end
  local a = math.atan(v2 + math.sqrt(root), g * x)
  return {math.cos(a) * (d[1] < 0 and -1 or 1), math.sin(a)}
end

function update(dt)
  mcontroller.setVelocity({0, 0})
  local id = world.playerQuery(mcontroller.position(), 130, {order = "nearest"})[1]
  if not id then return end
  local d = world.distance(world.entityPosition(id), mcontroller.position())
  if math.abs(d[1]) > 3 then self.side = d[1] > 0 and 1 or -1 end
  mcontroller.controlFace(self.side or -1)
  animator.setFlipped(self.side == 1)
  self.wait = self.wait - dt
  if self.wait <= 0 and vec2.mag(d) > 14 then
    self.wait = 4.5 + math.random() * 2
    local from = vec2.add(mcontroller.position(), {0, 3})
    local dir = lob(from, vec2.add(world.entityPosition(id), {sb.nrand(5, 0), 0}), 62)
    if dir then
      world.spawnProjectile("sflshell", from, entity.id(), dir, false, {speed = 62})
      animator.playSound("fire")
    end
  end
end
