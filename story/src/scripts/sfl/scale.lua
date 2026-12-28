-- 按玩家装备调整强度：剧情导演在生成时给出 sflScale = {hp, dmg}，这里把它换成血量和伤害倍率。
local baseInit = init

-- 人形小兵：普通兵最多约 350 血，精英最多 500，玩家装备再好也不会超过。
-- 引擎会按等级给 NPC 加护甲（4 级时挡掉七成伤害），这里去掉，让显示的血量就是实际要打掉的血量。
local SOLDIER_MAX = 500

local function soldier()
  return npc and entity.damageTeam().type == "enemy"
end

local function applyScale(hp, dmg)
  local effects = {
    {stat = "maxHealth", effectiveMultiplier = hp},
    {stat = "powerMultiplier", effectiveMultiplier = dmg}
  }
  if soldier() then table.insert(effects, {stat = "protection", effectiveMultiplier = 0}) end
  status.setPersistentEffects("sflscale", effects)
end

function init()
  local s = config.getParameter("sflScale")
  if s then
    if SHIELD then SHIELD = SHIELD * s.hp end
    applyScale(s.hp, s.dmg)
    if soldier() then
      local full = status.stat("maxHealth")
      local limit = math.min(SOLDIER_MAX, 280 + full / s.hp)
      if full > limit then applyScale(s.hp * limit / full, s.dmg) end
    end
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
  -- 导演收场时让小兵直接退场，不掉东西。
  if npc then
    local baseDie = shouldDie
    message.setHandler("sfl_remove", function()
      npc.setDropPools({})
      npc.setDeathParticleBurst(nil)
      self.sflGone = true
    end)
    shouldDie = function() return self.sflGone or (baseDie and baseDie()) end
  end
end
