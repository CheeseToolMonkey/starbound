-- 进攻方士兵：带 advance 参数时先朝目标推进，接近守军后交回普通的敌兵行为。
local baseInit, baseUpdate = init, update

function init()
  baseInit()
  self.advance = config.getParameter("advance")
  self.advanceStuck = 0
  message.setHandler("sfl_remove", function() npc.setPersistent(false) npc.setDropPools({}) npc.setDeathParticleBurst(nil) status.setResource("health", 0) end)
end

local function foeNear()
  for _, id in ipairs(world.entityQuery(mcontroller.position(), 48, {includedTypes = {"player", "npc"}, order = "nearest"})) do
    if entity.isValidTarget(id) then return true end
  end
end

function update(dt)
  if not self.advance then return baseUpdate(dt) end
  local dx = world.distance({self.advance, 0}, mcontroller.position())[1]
  if math.abs(dx) < 4 or foeNear() then
    self.advance = nil
    storage.spawnPosition = mcontroller.position()
    if self.board then self.board:setPosition("spawn", storage.spawnPosition) end
    return baseUpdate(dt)
  end
  local dir = dx > 0 and 1 or -1
  npc.setAimPosition(vec2.add(mcontroller.position(), {dir * 8, 0}))
  mcontroller.controlMove(dir, true)
  if math.abs(mcontroller.velocity()[1]) < 2 then self.advanceStuck = self.advanceStuck + dt else self.advanceStuck = 0 end
  if self.advanceStuck > 0.3 and mcontroller.onGround() then mcontroller.controlJump() self.advanceJump = 0.4 end
  if (self.advanceJump or 0) > 0 then self.advanceJump = self.advanceJump - dt mcontroller.controlHoldJump() end
end
