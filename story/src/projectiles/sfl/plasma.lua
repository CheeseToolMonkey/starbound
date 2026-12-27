require "/scripts/vec2.lua"

-- 等离子球：撞上东西就爆成一片，高等级时再甩出小火球。
function destroy()
  local at, power = mcontroller.position(), config.getParameter("blast", 100)
  local team = {damageTeam = {type = "friendly", team = 0}, powerMultiplier = 1}
  team.power = power
  world.spawnProjectile("sflplasmablast", at, projectile.sourceEntity() or 0, {1, 0}, false, team)
  if config.getParameter("split") then
    local near = world.entityQuery(at, 60, {includedTypes = {"monster"}, order = "nearest"})
    for i = 1, 6 do
      local goal = near[(i - 1) % math.max(1, #near) + 1]
      world.spawnProjectile("sflember", at, projectile.sourceEntity() or 0, vec2.withAngle(i * math.pi / 3 + math.random() * 0.5), false, {
        power = power * 0.18, powerMultiplier = 1, speed = 80, target = goal, damageTeam = team.damageTeam
      })
    end
  end
end
