require "/scripts/vec2.lua"

-- 敌方炮弹：碰到三级护盾的举盾会被弹回去，打它自己的主人。
function init()
  message.setHandler("sfl_reflect", function(_, _, owner)
    if self.back then return end
    self.back = true
    local v = mcontroller.velocity()
    world.spawnProjectile("sflpulse", mcontroller.position(), owner, vec2.norm(vec2.mul(v, -1)), false, {
      power = projectile.power() * 2, powerMultiplier = 1, speed = 150, damageTeam = {type = "friendly", team = 0}
    })
    projectile.die()
  end)
end

function update() end
