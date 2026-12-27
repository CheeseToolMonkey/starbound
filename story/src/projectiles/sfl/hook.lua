-- 抓钩：打中玩家就把人拖到发射者面前。
function hit(id)
  if self.done or not world.entityExists(id) or world.entityType(id) ~= "player" then return end
  self.done = true
  local src = projectile.sourceEntity()
  if src and world.entityExists(src) then
    world.sendEntityMessage(id, "sfl_pull", world.entityPosition(src), 0.7)
    world.sendEntityMessage(src, "sfl_hooked", id)
  end
  projectile.die()
end
