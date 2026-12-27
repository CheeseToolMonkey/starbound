-- 突击队长的盾：从正面来的伤害几乎全被挡下，盾有自己的耐久。
function init()
  self.flash = 0
  message.setHandler("sfl_guard", function(_, _, on, dir) self.guard = on self.dir = dir end)
end

function applyDamageRequest(request)
  if status.statPositive("invulnerable") or request.damageType == "Environment" or request.damageType == "Status" then return {} end
  local damage, hit = request.damage, "Hit"
  if self.guard and request.sourceEntityId and world.entityExists(request.sourceEntityId) then
    local dx = world.distance(world.entityPosition(request.sourceEntityId), mcontroller.position())[1]
    if dx * (self.dir or 1) > 0 then
      world.sendEntityMessage(entity.id(), "sfl_shieldHit", damage)
      damage, hit = damage * 0.08, "ShieldHit"
    end
  end
  local lost = math.min(damage, status.resource("health"))
  if lost > 0 then
    status.modifyResource("health", -lost)
    if hit == "Hit" then self.flash = 0.07 end
  end
  return {{
    sourceEntityId = request.sourceEntityId, targetEntityId = entity.id(), position = mcontroller.position(),
    damageDealt = damage, healthLost = lost, hitType = hit, damageSourceKind = request.damageSourceKind,
    targetMaterialKind = "organic", killed = not status.resourcePositive("health")
  }}
end

function update(dt)
  self.flash = math.max(0, self.flash - dt)
  status.setPrimaryDirectives(self.flash > 0 and "?fade=ffffff=0.35" or "")
end
