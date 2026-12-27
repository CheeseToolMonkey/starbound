require "/scripts/vec2.lua"
require "/scripts/util.lua"

function init()
  self.target = config.getParameter("target")
  self.rate = config.getParameter("rotationRate", 3)
  self.speed = config.getParameter("speed", 60)
  self.arm = config.getParameter("armTime", 0.25)
end

function update(dt)
  self.arm = self.arm - dt
  local vel = mcontroller.velocity()
  if self.arm <= 0 then
    local goal = self.target and world.entityExists(self.target) and world.entityPosition(self.target)
    if goal then
      local angle = vec2.angle(vel)
      local diff = util.angleDiff(angle, vec2.angle(world.distance(goal, mcontroller.position())))
      angle = angle + util.clamp(diff, -self.rate * dt, self.rate * dt)
      local s = math.min(self.speed, vec2.mag(vel) + dt * self.speed * 2)
      mcontroller.setVelocity(vec2.withAngle(angle, s))
    end
  end
  vel = mcontroller.velocity()
  mcontroller.setRotation(math.atan(vel[2], vel[1]))
end
