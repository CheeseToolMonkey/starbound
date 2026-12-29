-- 大型舰船受击只轻微泛白，不像普通怪物那样整只变红。
function init() self.flash = 0 end

function applyDamageRequest(request)
  if status.statPositive("invulnerable") or request.damageType == "Environment" or request.damageType == "Status" then return {} end
  -- sflguard：护板合着时挡掉的百分比。引擎的护甲在这里不起作用，要自己算。
  local guard = math.min(100, status.stat("sflguard"))
  local lost = math.min(request.damage * (1 - guard / 100), status.resource("health"))
  if lost > 0 then
    status.modifyResource("health", -lost)
    self.flash = 0.06
  end
  return {{
    sourceEntityId = request.sourceEntityId, targetEntityId = entity.id(), position = mcontroller.position(),
    damageDealt = request.damage, healthLost = lost, hitType = guard > 0 and "WeakHit" or "Hit", damageSourceKind = request.damageSourceKind,
    targetMaterialKind = "robotic", killed = not status.resourcePositive("health")
  }}
end

function update(dt)
  self.flash = math.max(0, self.flash - dt)
  status.setPrimaryDirectives(self.flash > 0 and "?fade=ffffff=0.18" or "")
end
