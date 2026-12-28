require "/scripts/vec2.lua"

-- 晨星号的布景。多数只是一张图；带参数的可以对话、被绳子拉动、跟着剧情标记换位置。
function init()
  self.p = config.getParameter("sfl") or {}
  object.setInteractive(self.p.dialog ~= nil)
  self.poll = 0
  -- 晃一下再回到原位：{shift = {格, 格}, angle = 度, time = 秒}
  message.setHandler("sfl_nudge", function(_, _, a) self.nudge, self.t = a, 0 script.setUpdateDelta(1) end)
  if not self.p.track then script.setUpdateDelta(0) end
  pose(storage.on and self.p.shift or {0, 0}, 0)
  show()
end

-- 标记亮了才出现的件
function show()
  if self.p.appear then animator.setAnimationState("prop", storage.on and "idle" or "off") end
end

function onInteraction(args)
  world.sendEntityMessage(args.sourceId, "sfl_dialog", self.p.dialog, entity.id())
end

function pose(shift, angle)
  self.at = shift
  animator.resetTransformationGroup("body")
  animator.rotateTransformationGroup("body", angle * math.pi / 180, self.p.pivot or {0, 0})
  animator.translateTransformationGroup("body", shift)
end

function update(dt)
  local rest = storage.on and self.p.shift or {0, 0}
  if self.nudge then
    self.t = self.t + dt
    local k = self.t / (self.nudge.time or 2)
    if k >= 1 then
      self.nudge = nil
      animator.playSound("move")
      script.setUpdateDelta(self.p.track and 10 or 0)
      return pose(rest, 0)
    end
    local s = math.sin(k * math.pi)
    return pose(vec2.add(rest, vec2.mul(self.nudge.shift or {0, 0}, s)), (self.nudge.angle or 0) * s)
  end
  if self.p.track then follow(dt, rest) end
end

-- 标记亮了就慢慢移到新位置，熄了就移回来
function follow(dt, rest)
  local d = vec2.sub(rest, self.at)
  local far = vec2.mag(d)
  if far > 0.01 then
    local step = math.min(far, 5 * dt)
    script.setUpdateDelta(1)
    pose(vec2.add(self.at, vec2.mul(d, step / far)), 0)
    if step == far then
      animator.playSound("move")
      script.setUpdateDelta(10)
    end
  end
  if self.look and self.look:finished() then
    if self.look:succeeded() and self.look:result() then storage.on = self.look:result()[self.p.track] == true show() end
    self.look = nil
  end
  self.poll = self.poll - dt
  if self.poll <= 0 and not self.look then
    self.poll = 1
    local id = world.players()[1]
    if id then self.look = world.sendEntityMessage(id, "sfl_flags") end
  end
end
