
local basePose = pose
function pose(dt)
  local before = self.facing
  basePose(dt)
  self.alive0 = (self.alive0 or 0) + dt
  if self.facing ~= before then
    self.turnsN = (self.turnsN or 0) + 1
    if self.lastT and self.alive0 - self.lastT < 1 then self.quick = (self.quick or 0) + 1 end
    self.lastT = self.alive0
  end
  self.logT = (self.logT or 0) - dt
  if self.logT <= 0 then self.logT = 2 sb.logInfo("TURN %s %s %s %s %s", world.monsterType(entity.id()), entity.id(), math.floor(self.alive0 * 10) * 0.1, self.turnsN or 0, self.quick or 0) end
end
