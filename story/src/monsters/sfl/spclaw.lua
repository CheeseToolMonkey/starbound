require "/scripts/vec2.lua"

-- 安全机的拖爪：沿顶上的导轨跟人，亮线，锁死，砸到地面，停在地上一会儿。只有停在地上的时候接头露着。
-- 打掉一只，另一只照常出手。空钩能把它骗走，断了回卷销它会被拖进制动槽（都走 sfl_lure）。
local FOLLOW, LOCK, DOWN = 1.5, 0.7, 3.2

function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Default")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.home = mcontroller.position()
  local zone = config.getParameter("zone")
  self.x0, self.x1, self.floor = self.home[1] + zone[1], self.home[1] + zone[2], self.home[2] + zone[3]
  self.x, self.y = self.home[1], self.home[2]
  self.wait = config.getParameter("wait", 1.5)
  -- time 小于零是最后一次：抓住以后不再松开
  message.setHandler("sfl_lure", function(_, _, q) self.bait = q.at self.final = self.final or q.time < 0 to("fetch") end)
  message.setHandler("sfl_release", function() if self.bait and not self.final then self.bait = nil to("lift") end end)
  message.setHandler("sfl_remove", function() self.gone = true end)
  message.setHandler("sfl_claw", function() return {mode = self.mode, x = self.x, y = self.y} end)
  to("idle")
end

function to(mode)
  self.mode, self.t = mode, 0
  status.setPersistentEffects("plate", {{stat = "sflguard", amount = mode == "down" and 0 or 85}})
  animator.setAnimationState("body", mode == "down" and "open" or (mode == "hold" or mode == "slam") and "shut" or "idle")
  if mode ~= "follow" and mode ~= "lock" then monster.setAnimationParameter("line", nil) end
end

function shouldDie() return self.gone or not status.resourcePositive("health") end

function die()
  if not self.gone then world.spawnProjectile("sflburstbig", {self.x, self.y}, entity.id(), {0, 0}, false, {power = 0}) end
end

function clampx(x) return math.max(self.x0, math.min(self.x1, x)) end

function prey()
  for _, id in ipairs(world.playerQuery({self.x, self.floor + 8}, 50, {order = "nearest"})) do
    local p = world.entityPosition(id)
    if p[1] > self.x0 - 8 and p[1] < self.x1 + 8 then return p end
  end
end

function near(v, goal, step) return math.abs(goal - v) <= step and goal or v + (goal > v and step or -step) end

function update(dt)
  self.t = self.t + dt
  if self.mode == "idle" then
    if self.t >= self.wait and not self.final and prey() then to("follow") end
  elseif self.mode == "follow" then
    local p = prey()
    if not p then to("idle") else
      self.x = near(self.x, clampx(p[1]), 20 * dt)
      if self.t >= FOLLOW then to("lock") animator.playSound("lock") end
    end
  elseif self.mode == "lock" then
    if self.t >= LOCK then to("slam") end
  elseif self.mode == "slam" then
    self.y = near(self.y, self.floor, 70 * dt)
    if self.y == self.floor then
      animator.playSound("slam")
      world.spawnProjectile("sflfootboom", {self.x, self.floor - 1}, entity.id(), {0, 0}, false, {power = 20, damageTeam = {type = "enemy", team = 2}})
      to("down")
    end
  elseif self.mode == "down" then
    if self.t >= DOWN then to("lift") end
  elseif self.mode == "lift" then
    self.y = near(self.y, self.home[2], 16 * dt)
    if self.y == self.home[2] then to("idle") end
  elseif self.mode == "fetch" then
    local at = self.bait
    if not at then return to("lift") end
    self.x, self.y = near(self.x, at[1], 30 * dt), near(self.y, at[2], 30 * dt)
    if self.x == at[1] and self.y == at[2] then to("hold") animator.playSound("lock") end
  end
  if self.mode == "follow" or self.mode == "lock" then monster.setAnimationParameter("line", {from = {self.x, self.y - 2}, to = {self.x, self.floor}, mode = self.mode}) end
  mcontroller.setPosition({self.x, self.y})
  mcontroller.setVelocity({0, 0})
  mcontroller.controlFace(1)
end
