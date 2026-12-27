-- 大型舰船受击只轻微泛白，不像普通怪物那样整只变红。
function init() self.flash = 0 end

function applyDamageRequest(request)
  if status.statPositive("invulnerable") or request.damageType == "Environment" or request.damageType == "Status" then return {} end
  local lost = math.min(request.damage, status.resource("health"))
  if lost > 0 then
    status.modifyResource("health", -lost)
    self.flash = 0.06
  end
  return {{
    sourceEntityId = request.sourceEntityId, targetEntityId = entity.id(), position = mcontroller.position(),
    damageDealt = request.damage, healthLost = lost, hitType = "Hit", damageSourceKind = request.damageSourceKind,
    targetMaterialKind = "robotic", killed = not status.resourcePositive("health")
  }}
end

function update(dt)
  self.flash = math.max(0, self.flash - dt)
  status.setPrimaryDirectives(self.flash > 0 and "?fade=ffffff=0.18" or "")
end
