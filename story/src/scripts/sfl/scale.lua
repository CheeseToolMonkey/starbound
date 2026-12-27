-- 按玩家装备调整强度：剧情导演在生成时给出 sflScale = {hp, dmg}，这里把它换成血量和伤害倍率。
local baseInit = init

function init()
  local s = config.getParameter("sflScale")
  if s then
    if SHIELD then SHIELD = SHIELD * s.hp end
    status.setPersistentEffects("sflscale", {
      {stat = "maxHealth", effectiveMultiplier = s.hp},
      {stat = "powerMultiplier", effectiveMultiplier = s.dmg}
    })
    status.setResourcePercentage("health", 1)
    if monster then
      -- 怪物自己发射的弹幕不吃 powerMultiplier，要逐发带上倍率。
      local shoot = world.spawnProjectile
      world.spawnProjectile = function(name, pos, source, dir, track, params)
        local p = {}
        for k, v in pairs(params or {}) do p[k] = v end
        p.powerMultiplier = (p.powerMultiplier or 1) * s.dmg
        return shoot(name, pos, source, dir, track, p)
      end
    end
  end
  baseInit()
end
