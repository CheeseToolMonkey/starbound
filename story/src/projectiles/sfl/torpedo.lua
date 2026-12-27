require "/scripts/vec2.lua"

-- 坍缩鱼雷：飞到准星处（或撞上目标）就张开引力场，再引爆。
function init() self.goal = config.getParameter("aimPosition") end

function update(dt)
  if self.goal and world.magnitude(self.goal, mcontroller.position()) < 5 then projectile.die() end
end

function destroy()
  world.spawnProjectile("sflnovapull", mcontroller.position(), projectile.sourceEntity() or 0, {1, 0}, false, {
    power = 0, powerMultiplier = 1, blast = config.getParameter("blast"), pullRange = config.getParameter("pullRange"),
    twice = config.getParameter("twice"), damageTeam = {type = "friendly", team = 0}
  })
end
