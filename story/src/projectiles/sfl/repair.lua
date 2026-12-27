require "/scripts/vec2.lua"

-- 敌舰残骸里飘出的维修件，护卫舰靠近时自动吸入。
function update(dt)
  local id = world.getProperty("sfl_frigate")
  if not id or not world.entityExists(id) then return end
  local d = world.distance(world.entityPosition(id), mcontroller.position())
  local m = vec2.mag(d)
  if m < 6 then
    world.sendEntityMessage(id, "sfl_heal", config.getParameter("heal", 0.09))
    projectile.die()
  elseif m < 45 then
    mcontroller.approachVelocity(vec2.mul(vec2.norm(d), 70), 400)
  end
end
