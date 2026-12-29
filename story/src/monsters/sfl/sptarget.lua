-- 能被打断的机关：接头、悬索、保险片、回卷销。钉在原地，只会挨打。
-- shut：平时有护板，打不动；导演发 sfl_unseal 之后松开几秒。剩一半血时裂开给人看。
function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("None")
  monster.setDeathParticleBurst(nil)
  self.home = mcontroller.position()
  self.left = 0
  self.shut = config.getParameter("shut", false)
  shield(self.shut)
  message.setHandler("sfl_unseal", function(_, _, time) self.left = time or 1e9 shield(false) end)
  message.setHandler("sfl_remove", function() self.gone = true end)
end

function shield(on)
  self.on = on
  status.setPersistentEffects("seal", on and {{stat = "invulnerable", amount = 1}} or {})
end

function shouldDie() return self.gone or not status.resourcePositive("health") end

function die()
  if not self.gone then world.spawnProjectile("sflburst", self.home, entity.id(), {0, 0}, false, {power = 0}) end
end

function update(dt)
  mcontroller.setPosition(self.home)
  mcontroller.setVelocity({0, 0})
  if self.shut and not self.on then
    self.left = self.left - dt
    if self.left <= 0 then shield(true) end
  end
  local s = self.on and "shut" or status.resourcePercentage("health") < 0.55 and "crack" or "whole"
  if animator.animationState("body") ~= s then animator.setAnimationState("body", s) end
end
