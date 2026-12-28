require "/scripts/vec2.lua"

-- 吊篮：挂在横梁下面，沿导演给的点移动。人可以站上去一起走。
function init()
  mcontroller.applyParameters({gravityEnabled = false, collisionEnabled = false})
  self.beam = config.getParameter("beam")
  self.length = config.getParameter("ropeLength")
  message.setHandler("sfl_path", function(_, _, points, speed) self.route, self.speed = points, speed or 8 end)
  message.setHandler("sfl_load", function(_, _, name) animator.setAnimationState("load", name) end)
  message.setHandler("sfl_remove", function() vehicle.destroy() end)
  rope()
end

function rope()
  animator.resetTransformationGroup("rope")
  animator.scaleTransformationGroup("rope", {1, math.max(0.02, (self.beam - mcontroller.position()[2] - 4) / self.length)}, {0, 4})
end

-- 篮子动的时候，站在里面的人跟着走
function riders(dt)
  self.look = (self.look or 0) - dt
  if self.look > 0 then return end
  self.look = 0.1
  local at = mcontroller.position()
  self.aboard = self.aboard or {}
  for _, id in ipairs(world.playerQuery(vec2.add(at, {-6, -4}), vec2.add(at, {6, 8}))) do
    -- 已经在篮子里的人，服务器看到的位置总是慢一点，所以放宽
    local d, slack = world.distance(world.entityPosition(id), at), self.aboard[id] and 2.4 or 0
    self.aboard[id] = math.abs(d[1]) < 3.6 + slack and d[2] > 1.8 - slack and d[2] < 4.5 + slack or nil
    if self.aboard[id] then
      world.sendEntityMessage(id, "applyStatusEffect", "sflride", 0.4, entity.id())
    end
  end
end

function update(dt)
  local at, to = mcontroller.position(), self.route and self.route[1]
  if to then
    riders(dt)
    local d = world.distance(to, at)
    local far = vec2.mag(d)
    if far <= self.speed * dt then
      mcontroller.setPosition(to)
      mcontroller.setVelocity({0, 0})
      table.remove(self.route, 1)
    else
      mcontroller.setVelocity(vec2.mul(d, self.speed / far))
    end
    if not self.moving then self.moving = true animator.playSound("chain", -1) end
  else
    mcontroller.setVelocity({0, 0})
    if self.moving then self.moving = false self.aboard = nil animator.stopAllSounds("chain") animator.playSound("stop") end
  end
  rope()
end
