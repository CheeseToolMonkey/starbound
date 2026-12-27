-- 步行机的一条腿：位置由机身控制，单独有血量。打坏以后变黑，不再行动。
function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Default")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.owner = config.getParameter("owner")
  self.side = config.getParameter("side", 1)
  self.angle = 0
  message.setHandler("sfl_break", function() status.setResource("health", 0) end)
  message.setHandler("sfl_pose", function(_, _, pos, angle, flip) self.at, self.angle, self.flip = pos, angle, flip end)
end

function shouldDie() return not self.owner or not world.entityExists(self.owner) end
function die() end

function update(dt)
  if not self.broken and not status.resourcePositive("health") then
    self.broken = true
    animator.setAnimationState("body", "off")
    status.setPersistentEffects("sfl", {{stat = "invulnerable", amount = 1}})
    status.setResource("health", 1)
    monster.setDamageBar("None")
    world.sendEntityMessage(self.owner, "sfl_legDown", self.side)
    world.spawnProjectile("sflbigboom", mcontroller.position(), entity.id(), {0, 0}, false, {power = 0})
  end
  if self.at then
    mcontroller.setPosition(self.at)
    mcontroller.setVelocity({0, 0})
  end
  mcontroller.controlFace(self.flip and 1 or -1)
  animator.setFlipped(self.flip == true)
  animator.resetTransformationGroup("body")
  animator.rotateTransformationGroup("body", self.angle or 0, {0, 8})
end
