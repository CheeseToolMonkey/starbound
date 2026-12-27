-- 战舰装备等级的共用计算：战舰、改装台、界面都用这一份。
sflArms = {}

function sflArms.config() return root.assetJson("/scripts/sfl/arms.config") end

function sflArms.levels(cfg, saved)
  local out = {}
  for name, level in pairs(cfg.start) do out[name] = math.max(level, saved and saved[name] or 0) end
  return out
end

function sflArms.scale(track, level) return 1 + (track.grow or 0) * math.max(0, level - 1) end

-- 从 level 升到下一级的花费，满级返回 nil。
function sflArms.cost(cfg, level)
  if level >= cfg.maxLevel then return nil end
  if level == 0 then return cfg.unlock end
  return cfg.cost[level + 1]
end

function sflArms.stat(name, track, level)
  local s = sflArms.scale(track, math.max(1, level))
  if name == "pulse" then return "每秒伤害", math.floor(track.power * s * 2 / track.cooldown * (level >= 3 and 1.25 or 1)) end
  if name == "plasma" then return "单发伤害", math.floor(track.power * s) * (level >= 5 and 2 or 1) end
  if name == "lance" then return "每秒伤害", math.floor(track.power * s / track.tick) end
  if name == "arc" then return "每秒伤害", math.floor(track.power * s / track.cooldown) end
  if name == "swarm" then return "单轮伤害", math.floor(track.power * s * (track.count + track.countGrow * (math.max(1, level) - 1))) end
  if name == "nova" then return "引爆伤害", math.floor(track.power * s) end
  if name == "hull" then return "船体耐久", math.floor(track.base * s) end
  if name == "shield" then return "护盾容量", math.floor(track.base * s) end
  return "航速", math.floor(track.base * s)
end
