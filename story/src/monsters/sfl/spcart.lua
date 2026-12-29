require "/scripts/vec2.lua"

-- 检修机：在两块挡板之间来回冲。冲锋的方向在起步前就定好，撞上挡板才露出侧板。
-- 护板合着只吃两成伤害，撞停以后全吃。只在起步前转身，不会来回摇摆。
local WIND, REST, OPEN, SPEED = 0.8, 0.9, 2.8, 25

function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("Default")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  self.home = mcontroller.position()
  local zone = config.getParameter("zone")
  self.x0, self.x1 = self.home[1] + zone[1], self.home[1] + zone[2]
  self.face, self.x = -1, self.home[1]
  message.setHandler("sfl_drop", function() status.setResource("health", 0) end)
  message.setHandler("sfl_remove", function() self.gone = true end)
  message.setHandler("sfl_cart", function() return {mode = self.mode, x = self.x} end)
  to("rest")
end

function to(mode)
  self.mode, self.t = mode, 0
  status.setPersistentEffects("plate", {{stat = "sflguard", amount = mode == "open" and 0 or 80}})
  animator.setAnimationState("body", ({rest = "idle", wind = "wind", dash = "dash", open = "open"})[mode])
  monster.setDamageOnTouch(mode == "dash")
end

function shouldDie() return self.gone or not status.resourcePositive("health") end

function die()
  if not self.gone then world.spawnProjectile("sflburstbig", mcontroller.position(), entity.id(), {0, 0}, false, {power = 0}) end
end

function prey()
  for _, id in ipairs(world.playerQuery({self.x, self.home[2]}, 60, {order = "nearest"})) do
    local p = world.entityPosition(id)
    if math.abs(p[2] - self.home[2]) < 9 and p[1] > self.x0 - 8 and p[1] < self.x1 + 8 then return p end
  end
end

function update(dt)
  self.t = self.t + dt
  if self.mode == "rest" and self.t >= REST then
    local p = prey()
    if p then
      self.face = p[1] < self.x and -1 or 1
      -- 已经贴着这一头的挡板，就换另一头冲
      if self.face < 0 and self.x < self.x0 + 3 then self.face = 1 elseif self.face > 0 and self.x > self.x1 - 3 then self.face = -1 end
      to("wind")
      animator.playSound("wind")
    end
  elseif self.mode == "wind" and self.t >= WIND then
    to("dash")
  elseif self.mode == "dash" then
    self.x = self.x + self.face * SPEED * dt
    if self.x <= self.x0 or self.x >= self.x1 then
      self.x = math.max(self.x0, math.min(self.x1, self.x))
      to("open")
      animator.playSound("bump")
      world.spawnProjectile("sflburst", {self.x + self.face * 3, self.home[2]}, entity.id(), {0, 0}, false, {power = 0})
    end
  elseif self.mode == "open" and self.t >= OPEN then
    to("rest")
  end
  mcontroller.setPosition({self.x, self.home[2]})
  mcontroller.setVelocity({0, 0})
  mcontroller.controlFace(self.face)
end
