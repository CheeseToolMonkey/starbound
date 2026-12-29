require "/scripts/vec2.lua"
require "/scripts/util.lua"
require "/scripts/sfl/nav.lua"

-- 舰战导演：按配置里的阶段出兵、发无线电、推进目标；战舰被毁时从当前阶段重来。

function init()
  self.battle = root.assetJson(config.getParameter("battle"))
  local cell = config.getParameter("cell")
  self.origin = vec2.sub(vec2.floor(entity.position()), cell)
  storage.phase = storage.phase or 1
  self.navs = {}
  self.alive = {}
  self.friends = {}
  self.timer = 0
  self.state = "wait"
  self.counter = 0
  world.setProperty("sfl_convoy", nil)
  world.setProperty("sfl_frigate", nil)
  stagehand.setUniqueId("sfl_director")
  message.setHandler("sfl_skip", function(_, _, n) if n then storage.phase = n storage.done = nil launch() else nextPhase() end end)
  message.setHandler("sfl_battle", function() local c = {} for _, id in ipairs(self.convoy or {}) do if world.entityExists(id) then c[#c + 1] = world.entityPosition(id)[1] - self.origin[1] end end return {phase = storage.phase, state = self.state, alive = #self.alive, done = storage.done, convoy = c, progress = self.progress, ships = shipReport()} end)
end

-- 测试用：每艘敌舰的位置，以及它是不是在打得到的空处。
function shipReport()
  local out = {}
  for _, id in ipairs(prune(self.alive)) do
    local type, at = world.monsterType(id), world.entityPosition(id)
    local n = navFor(type).nav
    out[#out + 1] = {type:sub(4), math.floor(at[1] - self.origin[1]), math.floor(at[2] - self.origin[2]), n == nil or n:clear(at), world.pointCollision(at)}
  end
  return out
end

function cellPos(c) return vec2.add(self.origin, {c[1] + 0.5, c[2] + 0.5}) end

function players() return world.players() end

function tell(name, ...)
  for _, id in ipairs(players()) do world.sendEntityMessage(id, name, ...) end
end

function phase() return self.battle.phases[storage.phase] end

function frigatePos()
  local f = world.getProperty("sfl_frigate")
  if f and world.entityExists(f) then return world.entityPosition(f), f end
end

-- 引擎只运算玩家附近的区域，导演自己和船队所在的区域要手动保持加载。
-- 巨舰两端的炮塔离船心一百多格，加载范围要盖住整艘船，否则炮塔会被卸载、凭空消失。
function reachOf(type) return type == "sfldread" and 160 or 80 end

function keepLoaded(pos, w, h)
  return world.loadRegion({pos[1] - w, pos[2] - h, pos[1] + w, pos[2] + h})
end

function update(dt)
  if #players() == 0 then return end
  self.loadTimer = (self.loadTimer or 0) - dt
  if self.loadTimer <= 0 then
    self.loadTimer = 0.5
    keepLoaded(entity.position(), 8, 8)
    for _, id in ipairs(self.convoy or {}) do if world.entityExists(id) then keepLoaded(world.entityPosition(id), 40, 24) end end
    for _, id in ipairs(self.alive or {}) do if world.entityExists(id) then keepLoaded(world.entityPosition(id), reachOf(world.monsterType(id)), 60) end end
    -- 远处的出兵点要提前几秒加载，否则引擎会丢掉刚生成的船。
    for _, q in ipairs(self.pending or {}) do
      local at = knownSpot(q.cfg)
      if at then keepLoaded(at, reachOf(q.cfg.type), 60) end
    end
    for _, id in ipairs(self.friends or {}) do if world.entityExists(id) then keepLoaded(world.entityPosition(id), 80, 50) end end
  end
  if storage.done then
    self.timer = self.timer - dt
    if self.timer <= 0 and self.battle.exit then
      self.timer = 10
      tell("sfl_unboard")
      tell("sfl_warp", self.battle.exit, "beam")
    end
    return
  end
  if self.state == "wait" then
    self.timer = self.timer + dt
    if self.timer > 1.5 then launch() end
    return
  end
  if self.state == "boarding" then
    self.timer = self.timer + dt
    local prom = self.crew and self.crew.prom
    if prom and prom:finished() then
      board(prom:succeeded() and prom:result() or {})
    elseif self.timer > 2 then
      board({})
    end
    return
  end
  if self.state == "lost" then
    self.timer = self.timer - dt
    if self.timer <= 0 then launch() end
    return
  end
  local pos, f = frigatePos()
  if not pos then
    self.missing = (self.missing or 0) + dt
    if self.missing > 0.8 then
      self.missing = 0
      self.state = "lost"
      -- 同一段连续失败时，下一艘船会更结实一些，免得卡关。
      local at = storage.phase
      self.losses = self.lossPhase == at and (self.losses or 0) + 1 or 1
      self.lossPhase = at
      self.timer = 3.5
      tell("sfl_radio", self.battle.lostRadio or {{"wrench", "船体解体了。备用船体正在充能，准备重新出击。"}})
    end
    return
  end
  self.missing = 0
  run(dt, pos)
end

function launch()
  clearAll()
  for _, pid in ipairs(players()) do
    local prom = world.sendEntityMessage(pid, "sfl_data")
    self.crew = {pid = pid, prom = prom}
    break
  end
  self.state = "boarding"
  self.timer = 0
end

-- 阶段里的 alts 按剧情标记取舍：成立的那几项并进这一阶段，出兵和无线电接在后面。
function sift(flags)
  self.base = self.base or copy(self.battle.phases)
  self.battle.phases = copy(self.base)
  local function ok(w)
    for _, f in ipairs(w.flags or {}) do if not flags[f] then return false end end
    for _, f in ipairs(w.no or {}) do if flags[f] then return false end end
    return true
  end
  for _, p in ipairs(self.battle.phases) do
    for _, a in ipairs(p.alts or {}) do
      if ok(a.when or {}) then
        for k, v in pairs(a) do
          if k == "spawn" or k == "radio" then p[k] = util.mergeLists(p[k] or {}, v) elseif k ~= "when" then p[k] = v end
        end
      end
    end
  end
end

function board(data)
  sift(data.flags or {})
  local p = phase()
  local at = cellPos(p.start or self.battle.start)
  local params = {facing = 1, copilot = self.battle.copilot or data.copilot or "wrench", arms = data.arms and data.arms.levels, main = data.arms and data.arms.main, hullFactor = (self.battle.hullFactor or 1) * (data.hullFactor or 1) * (1 + 0.3 * math.min(self.losses or 0, 4))}
  params.shieldFactor = 1 + 0.3 * math.min(self.losses or 0, 4)
  local id = world.spawnVehicle("sflfrigate", at, params)
  self.frigate = id
  tell("sfl_board", id, at)
  self.state = "run"
  beginPhase()
end

function clearAll()
  for _, id in ipairs(world.entityQuery(entity.position(), 6000, {includedTypes = {"monster", "projectile"}})) do
    if world.entityExists(id) then world.sendEntityMessage(id, "sfl_remove") end
  end
  if self.frigate and world.entityExists(self.frigate) then world.sendEntityMessage(self.frigate, "sfl_despawn") end
  self.alive, self.friends, self.convoy = {}, {}, {}
  world.setProperty("sfl_convoy", nil)
end

function beginPhase()
  local p = phase()
  self.time = 0
  self.reachStart = nil
  self.counter = 0
  self.wrongTimer = 0
  self.pending = {}
  self.orders = copy(p.orders or {})
  world.setProperty("sfl_guns_down", 0)
  for _, s in ipairs(p.spawn or {}) do table.insert(self.pending, {cfg = s, wait = s.delay or 0}) end
  if p.convoy then orderConvoy(p.convoy) end
  if p.radio then tell("sfl_radio", p.radio, true) end
  if p.barrier and self.frigate then world.sendEntityMessage(self.frigate, "sfl_barrier", p.barrier) end
  if p.cinematic then tell("sfl_cinematic", p.cinematic) end
  self.total = 0
  for _, s in ipairs(p.spawn or {}) do if not s.friendly then self.total = self.total + (s.count or 1) end end
  objective(0)
end

function convoyPath(c, i)
  local path = {}
  for _, q in ipairs(c.path or {}) do table.insert(path, vec2.add(cellPos(q), {-(i - 1) * 48, ((i % 2) * 2 - 1) * 22})) end
  return path
end

function orderConvoy(c)
  self.convoy = prune(self.convoy or {})
  if #self.convoy == 0 then
    for i = 1, self.battle.convoyCount or 4 do
      local at = vec2.add(cellPos(c.at), {-(i - 1) * 48, ((i % 2) * 2 - 1) * 22})
      keepLoaded(at, 40, 24)
      -- 刚生成的船还收不到消息，航线随生成参数一起给。
      local id = world.spawnMonster("sfltransport", at, {level = 1, persistent = false, facing = 1, path = convoyPath(c, i), pathSpeed = c.speed or 10})
      if id then table.insert(self.convoy, id) end
    end
  end
  for i, id in ipairs(self.convoy) do
    world.sendEntityMessage(id, "sfl_path", convoyPath(c, i), c.speed or 10)
  end
  world.setProperty("sfl_convoy", self.convoy)
end

function objective(f) tell("sfl_objective", phase().objective or "", f) end

function navFor(type)
  local class = type:gsub("^sfl", "")
  if not self.navs[class] then
    local cfg = {path = self.battle.nav, class = class, origin = self.origin}
    self.navs[class] = {cfg = cfg, nav = self.battle.nav and sflNav.new(cfg)}
  end
  return self.navs[class]
end

-- 出兵点落在残骸里时，挪到最近的空处；不贴着玩家，也不和同批的船叠在一起。
function clearSpot(nav, at, used, gap)
  local pos = frigatePos()
  return nav:nearest(at, function(q)
    if pos and world.magnitude(q, pos) < 60 then return false end
    for _, u in ipairs(used) do if world.magnitude(q, u) < gap then return false end end
    return true
  end) or nav:nearest(at) or at
end

function knownSpot(cfg) return cfg.at and cellPos(cfg.at) or cfg.near and nearFrigate(cfg.near) end

-- 旗舰或炮台万一没打掉就从地图上消失，重新派一艘，不让这一段卡住。
function checkBoss(p, dt)
  if p["until"].type ~= "guns" and p["until"].type ~= "property" then return end
  for _, s in ipairs(p.spawn or {}) do
    if s.type == "sfldread" or s.type == "sflplatform" then
      for _, q in ipairs(self.pending) do if q.cfg == s then self.bossGone = 0 return end end
      for _, id in ipairs(self.alive) do if world.monsterType(id) == s.type then self.bossGone = 0 return end end
      self.bossGone = (self.bossGone or 0) + dt
      if self.bossGone > 3 then
        self.bossGone = 0
        sb.logWarn("[sfl] %s vanished, sending another", s.type)
        table.insert(self.pending, {cfg = s, wait = 0})
      end
      return
    end
  end
end

-- 相对玩家战舰的位置，留在地图范围内。
function nearFrigate(offset)
  local at = vec2.add(frigatePos() or cellPos(self.battle.start), offset)
  at[2] = util.clamp(at[2], self.origin[2] + self.battle.bounds[1] + 76, self.origin[2] + self.battle.bounds[2] - 76)
  return at
end

function spawn(s)
  local ids, used = {}, {}
  local n = not s.friendly and not s.path and navFor(s.type)
  for i = 1, s.count or 1 do
    local at
    if s.at then at = cellPos(s.at)
    elseif s.near then at = nearFrigate(s.near)
    else
      local pos = frigatePos() or cellPos(self.battle.start)
      local side = s.side or 1
      at = vec2.add(pos, {side * (s.ahead or 130) + sb.nrand(8, 0), sb.nrand(s.spread or 22, 0)})
      local lo, hi = self.origin[2] + self.battle.bounds[1], self.origin[2] + self.battle.bounds[2]
      at[2] = util.clamp(at[2], lo + 12, hi - 12)
    end
    if s.step then at = vec2.add(at, vec2.mul(s.step, i - 1)) end
    if s.jitter then at = vec2.add(at, {sb.nrand(s.jitter[1], 0), sb.nrand(s.jitter[2], 0)}) end
    local params = copy(s.params or {})
    if s.goal then params.goal = cellPos(s.goal) end
    if s.nearGoal then params.goal = {nearFrigate(s.nearGoal)[1], at[2]} end
    params.level = 1
    params.persistent = false
    if n and n.nav then
      at = clearSpot(n.nav, at, used, s.type == "sflmine" and 7 or 16)
      table.insert(used, at)
      params.nav = n.cfg
    end
    if s.path then
      params.path = {}
      for _, c in ipairs(s.path) do
        local q = cellPos(c)
        if s.step then q = vec2.add(q, vec2.mul(s.step, i - 1)) end
        table.insert(params.path, q)
      end
    end
    local id = world.spawnMonster(s.type, at, params)
    if not id then sb.logWarn("[sfl] could not spawn %s", s.type) end
    if id then table.insert(ids, id) end
  end
  for _, id in ipairs(ids) do
    if s.friendly then table.insert(self.friends, id) else table.insert(self.alive, id) end
    if s.convoy then
      self.convoy = self.convoy or {}
      table.insert(self.convoy, id)
    end
  end
  if s.convoy then
    world.setProperty("sfl_convoy", self.convoy)
    self.convoyTotal = #self.convoy
  end
  if s.radio then tell("sfl_radio", s.radio) end
end

function prune(list) return util.filter(list, function(id) return world.entityExists(id) end) end

function run(dt, pos)
  local p = phase()
  self.time = self.time + dt
  -- 已经在场的船到时间后收到新的航向，比如旗舰撤退。
  for i = #self.orders, 1, -1 do
    local o = self.orders[i]
    if self.time >= (o.delay or 0) then
      table.remove(self.orders, i)
      for _, id in ipairs(world.entityQuery(entity.position(), 6000, {includedTypes = {"monster"}})) do
        if world.monsterType(id) == o.type then world.sendEntityMessage(id, "sfl_cruise", cellPos(o.goal), o.speed) end
      end
    end
  end
  for i = #self.pending, 1, -1 do
    local s = self.pending[i]
    s.wait = s.wait - dt
    if s.wait <= 0 and (not s.cfg.afterKills or #prune(self.alive) <= s.cfg.afterKills) then
      -- 旗舰太长，先定好位置再加载，否则会生成在还没加载的区域里，一出场就消失。
      if s.cfg.type == "sfldread" and s.cfg.ahead then
        s.cfg = copy(s.cfg)
        s.cfg.near = {(s.cfg.side or 1) * math.max(230, s.cfg.ahead), 0}
        s.cfg.ahead = nil
        s.cfg.at = vec2.sub(nearFrigate(s.cfg.near), self.origin)
        s.wait = 0
      end
      -- 固定位置的船要等整片区域真的加载完才出场，最多多等十二秒。
      local at = knownSpot(s.cfg)
      s.ready = (not at or keepLoaded(at, reachOf(s.cfg.type), 60)) and (s.ready or 0) + dt or 0
      if not at or s.ready > 0.5 or s.wait < -12 then
        table.remove(self.pending, i)
        spawn(s.cfg)
      end
    end
  end
  self.alive = prune(self.alive)
  checkBoss(p, dt)

  if self.convoy and #self.convoy > 0 then
    local before = #self.convoy
    self.convoy = prune(self.convoy)
    if #self.convoy < before then
      world.setProperty("sfl_convoy", self.convoy)
      tell("sfl_radio", {{"dropship", "我们失去了一艘空降船！剩下 " .. #self.convoy .. " 艘。"}})
    end
    if #self.convoy < (self.battle.convoyMin or 1) then
      self.state = "lost"
      self.timer = 3
      if self.frigate and world.entityExists(self.frigate) then world.sendEntityMessage(self.frigate, "sfl_despawn") end
      tell("sfl_radio", self.battle.convoyLost or {{"hawk", "护航失败，编队重新集结，再来一次。"}})
      return
    end
  end

  -- 越界时轻推回战场
  local u = p["until"]
  local done, f = false, nil
  if u.type == "kill" then
    local left = #self.alive + pendingCount()
    f = 1 - left / math.max(1, self.total)
    done = left <= (u.left or 0)
  elseif u.type == "time" then
    f = self.time / u.time
    done = self.time >= u.time
  elseif u.type == "reach" then
    local goal = cellPos(u.at)
    local d = world.distance(goal, pos)[1]
    self.reachStart = self.reachStart or math.max(1, d)
    f = 1 - d / self.reachStart
    done = d <= (u.within or 10)
    -- 几个出口里只有一个是真的，另外两个后面是墙。
    if done and u.band and math.abs(goal[2] - pos[2]) > u.band then
      done = false
      if (self.wrongTimer or 0) < self.time then
        self.wrongTimer = self.time + 6
        tell("sfl_radio", u.wrong, true)
      end
    end
  elseif u.type == "convoy" then
    local best = 1e9
    local goal = cellPos(u.at)
    for _, id in ipairs(self.convoy or {}) do best = math.min(best, world.distance(goal, world.entityPosition(id))[1]) end
    self.reachStart = self.reachStart or math.max(1, best)
    f = 1 - best / self.reachStart
    done = best <= 12
  elseif u.type == "guns" then
    local down = (world.getProperty("sfl_guns_down") or 0)
    f = down / u.count
    done = down >= u.count
  elseif u.type == "property" then
    done = world.getProperty(u.name) == true
  end
  if u.minTime and self.time < u.minTime then done = false end
  self.objTimer = (self.objTimer or 0) - dt
  if self.objTimer <= 0 then
    self.objTimer = 0.4
    self.progress = f
    local at = battleTarget(u, pos)
    if at then tell("sfl_target", at) end
    objective(f and util.clamp(f, 0, 1) or nil)
  end
  if done then nextPhase() end
end

-- 指南针：要去的地方优先，其次是最近的敌舰，护航时没有敌人就指船队。
function battleTarget(u, pos)
  if u.type == "reach" then return cellPos(u.blind and {u.at[1], u.blind} or u.at) end
  local best, dist
  for _, id in ipairs(self.alive) do
    local at = world.entityPosition(id)
    local d = at and world.magnitude(at, pos)
    if d and (not dist or d < dist) then best, dist = at, d end
  end
  if best and (u.type ~= "convoy" or dist < 260) then return best end
  if self.convoy and self.convoy[1] and world.entityExists(self.convoy[1]) then return world.entityPosition(self.convoy[1]) end
end

function pendingCount()
  local n = 0
  for _, s in ipairs(self.pending) do if not s.cfg.friendly then n = n + (s.cfg.count or 1) end end
  return n
end

function nextPhase()
  local p = phase()
  if p.flag then tell("sfl_flag", p.flag) end
  self.reachStart = nil
  if self.frigate and world.entityExists(self.frigate) then world.sendEntityMessage(self.frigate, "sfl_heal", 0.25) end
  if storage.phase >= #self.battle.phases then
    storage.done = true
    self.timer = self.battle.exitDelay or 6
    tell("sfl_flag", self.battle.flag)
    tell("sfl_objective", self.battle.doneText or "战斗结束", 1)
    if self.battle.doneRadio then tell("sfl_radio", self.battle.doneRadio) end
    return
  end
  storage.phase = storage.phase + 1
  beginPhase()
end
