require "/scripts/vec2.lua"

function update(dt)
  local at = mcontroller.position()
  for _, id in ipairs(world.entityQuery(at, config.getParameter("pullRange", 44), {includedTypes = {"monster"}})) do
    if world.entityDamageTeam(id).type == "enemy" then world.sendEntityMessage(id, "sfl_pull", at, dt) end
  end
end

function destroy()
  local at, source, power = mcontroller.position(), projectile.sourceEntity() or 0, config.getParameter("blast", 1000)
  local team = {type = "friendly", team = 0}
  world.spawnProjectile("sflnovablast", at, source, {1, 0}, false, {power = power, powerMultiplier = 1, damageTeam = team})
  for _, id in ipairs(world.players()) do world.sendEntityMessage(id, "sfl_shake", 0.8, 1) end
  if config.getParameter("twice") then
    world.spawnProjectile("sflnovapull", at, source, {1, 0}, false, {power = 0, powerMultiplier = 1, blast = power * 0.5, pullRange = 62, damageTeam = team})
  end
end
