-- 闸锁：钉在墙上的箱子，只会挨打。炮还通着电时护板合着，挡掉四分之三的伤害；炮坏了护板松开。打到一半裂开给人看。
function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Default")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.home = mcontroller.position()
  status.setPersistentEffects("seal", {{stat = "protection", amount = 75}})
  message.setHandler("sfl_unseal", function()
    status.clearPersistentEffects("seal")
    animator.setAnimationState("body", "whole")
  end)
  message.setHandler("sfl_remove", function() self.gone = true end)
end

function shouldDie() return self.gone or not status.resourcePositive("health") end

function die()
  if not self.gone then world.spawnProjectile("sflburst", self.home, entity.id(), {0, 0}, false, {power = 0}) end
end

function update(dt)
  mcontroller.setPosition(self.home)
  mcontroller.setVelocity({0, 0})
  if status.resourcePercentage("health") < 0.55 then animator.setAnimationState("body", "crack") end
end
