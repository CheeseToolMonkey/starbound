require "/scripts/vec2.lua"

-- 斟酒臂：沿天花板的导轨走到导演给的位置。出不出水由 sfl_load 切换。
function init()
  mcontroller.applyParameters({gravityEnabled = false, collisionEnabled = false})
  message.setHandler("sfl_path", function(_, _, points, speed) self.route, self.speed = points, speed or 8 end)
  message.setHandler("sfl_load", function(_, _, name)
    animator.setAnimationState("load", name)
    if name == "pour" then animator.playSound("pour") end
  end)
  message.setHandler("sfl_remove", function() vehicle.destroy() end)
end

function update(dt)
  local at, to = mcontroller.position(), self.route and self.route[1]
  if not to then
    mcontroller.setVelocity({0, 0})
    if self.moving then self.moving = false animator.stopAllSounds("move") end
    return
  end
  local d = world.distance(to, at)
  local far = vec2.mag(d)
  if far <= self.speed * dt then
    mcontroller.setPosition(to)
    mcontroller.setVelocity({0, 0})
    table.remove(self.route, 1)
  else
    mcontroller.setVelocity(vec2.mul(d, self.speed / far))
  end
  if not self.moving then self.moving = true animator.playSound("move", -1) end
end
