require "/scripts/vec2.lua"
require "/scripts/util.lua"

-- 地面关卡导演：读取关卡配置里的事件表。每个事件有触发条件 when 和一串动作 act，
-- 条件可以是玩家走进区域、剧情标记、某组敌人被消灭、前一个事件过去多久。

function init()
  self.scene = root.assetJson(config.getParameter("scene"))
  local cell = config.getParameter("cell")
  self.origin = vec2.sub(vec2.floor(entity.position()), cell)
  storage.fired = storage.fired or {}
  storage.groups = storage.groups or {}
  storage.time = storage.time or 0
  self.flags = {}
  self.flagTimer = 0
  self.loadTimer = 0
  self.queue = {}
  self.ready = false
  self.skyTimer = 0
  stagehand.setUniqueId("sfl_scene")
  message.setHandler("sfl_event", function(_, _, id) for _, e in ipairs(self.scene.events) do if e.id == id then fire(e) end end end)
  message.setHandler("sfl_act", function(_, _, a) act(a) end)
  message.setHandler("sfl_mark", function(_, _, name) storage.fired["mark_" .. name] = storage.time end)
  message.setHandler("sfl_sceneState", function() return {time = storage.time, fired = storage.fired, groups = storage.groups, flags = self.flags, origin = self.origin} end)
end

function cellPos(c) return vec2.add(self.origin, {c[1] + 0.5, c[2] + 0.5}) end

function tell(name, ...)
  for _, id in ipairs(world.players()) do world.sendEntityMessage(id, name, ...) end
end

function update(dt)
  local ps = world.players()
  if #ps == 0 then return end
  self.loadTimer = self.loadTimer - dt
  if self.loadTimer <= 0 then
    self.loadTimer = 1
    local p = entity.position()
    world.loadRegion({p[1] - 6, p[2] - 6, p[1] + 6, p[2] + 6})
    -- 人物要在远处继续走动的关卡，用 keep 列出必须一直加载的范围。
    for _, r in ipairs(self.scene.keep or {}) do
      local a, b = cellPos({r[1], r[2]}), cellPos({r[3], r[4]})
      world.loadRegion({a[1], a[2], b[1], b[2]})
    end
    -- 远处的出生点要先加载几秒，否则刚生成的怪会随区块一起消失。
    for _, q in ipairs(self.queue) do
      if q.act.spawn then
        local at = cellPos(q.act.at)
        world.loadRegion({at[1] - 24, at[2] - 24, at[1] + 24, at[2] + 24})
      end
    end
    for name, g in pairs(storage.groups) do
      if g.keep then
        for _, id in ipairs(g.ids) do
          if world.entityExists(id) then
            local q = world.entityPosition(id)
            world.loadRegion({q[1] - 20, q[2] - 20, q[1] + 20, q[2] + 20})
          end
        end
      end
    end
  end
  pollFlags(dt, ps)
  if not self.ready then return end
  storage.time = storage.time + dt
  holdSky(dt)
  local due = {}
  for i = #self.queue, 1, -1 do
    local q = self.queue[i]
    q.wait = q.wait - dt
    if q.wait <= 0 then table.insert(due, 1, table.remove(self.queue, i)) end
  end
  for _, q in ipairs(due) do act(q.act) end
  for _, e in ipairs(self.scene.events) do
    if not storage.fired[e.id] and check(e.when or {}, ps) then fire(e) end
  end
  for _, r in ipairs(self.scene.spawners or {}) do spawner(r, dt, ps) end
  self.targetTimer = (self.targetTimer or 0) - dt
  if self.targetTimer <= 0 then
    self.targetTimer = 0.4
    pointTargets(ps)
  end
end

-- 目标是一群敌人或一个地点时，把坐标发给玩家的指南针。
function pointTargets(ps)
  for _, t in ipairs(self.scene.targets or {}) do
    if check(t.when or {}, ps) then
      for _, pid in ipairs(ps) do
        local from, best, dist = world.entityPosition(pid), nil, nil
        for _, g in ipairs(t.groups or {}) do
          alive(g)
          for _, id in ipairs((storage.groups[g] or {ids = {}}).ids) do
            local at = world.entityPosition(id)
            local d = world.magnitude(at, from)
            if not dist or d < dist then best, dist = at, d end
          end
          if best then break end
        end
        best = best or (t.at and cellPos(t.at))
        if best then world.sendEntityMessage(pid, "sfl_target", best) end
      end
      return
    end
  end
end

-- 剧情标记存在玩家身上，多人时合并所有人的标记。
function pollFlags(dt, ps)
  if self.promises then
    local all = true
    for _, p in ipairs(self.promises) do if not p:finished() then all = false end end
    if all then
      for _, p in ipairs(self.promises) do
        if p:succeeded() and p:result() then
          for k, v in pairs(p:result()) do self.flags[k] = v end
          self.ready = true
        end
      end
      local hp, dmg = 1, 1
      for _, p in ipairs(self.powers) do
        local r = p:finished() and p:succeeded() and p:result()
        if r then hp, dmg = math.max(hp, r.hp), math.max(dmg, r.dmg) end
      end
      self.scale = {hp = hp, dmg = dmg}
      self.promises = nil
    end
    return
  end
  self.flagTimer = self.flagTimer - dt
  if self.flagTimer <= 0 then
    self.flagTimer = 0.5
    self.promises = {}
    self.powers = {}
    for _, id in ipairs(ps) do
      table.insert(self.powers, world.sendEntityMessage(id, "sfl_power"))
      table.insert(self.promises, world.sendEntityMessage(id, "sfl_flags"))
    end
  end
end

function inside(r, pos)
  local a, b = cellPos({r[1], r[2]}), cellPos({r[3], r[4]})
  return pos[1] >= a[1] and pos[1] <= b[1] and pos[2] >= a[2] and pos[2] <= b[2]
end

function alive(name)
  local g = storage.groups[name]
  if not g then return 0 end
  g.ids = util.filter(g.ids, function(id) return world.entityExists(id) end)
  return #g.ids
end

function check(w, ps)
  for _, f in ipairs(w.flags or {}) do if not self.flags[f] then return false end end
  for _, f in ipairs(w.no or {}) do if self.flags[f] then return false end end
  if w.unfired and storage.fired[w.unfired] then return false end
  if w.after then
    local t = storage.fired[w.after[1]]
    if not t or storage.time - t < (w.after[2] or 0) then return false end
  end
  if w.dead then
    if not storage.groups[w.dead] or alive(w.dead) > (w.left or 0) or pending(w.dead) then return false end
  end
  if w.prop and not world.getProperty(w.prop) then return false end
  if w.uidGone and world.findUniqueEntity(w.uidGone):result() then return false end
  if w.enter then
    local any = false
    for _, id in ipairs(ps) do
      local p = world.entityPosition(id)
      if p and inside(w.enter, p) then any = true end
    end
    if not any then return false end
  end
  if w.time and storage.time < w.time then return false end
  return true
end

-- 固定昼夜：storage.sky 是一天里的时刻，0 是清晨，0.25 是正午，0.75 是午夜。
function holdSky(dt)
  self.skyTimer = self.skyTimer - dt
  if not storage.sky or self.skyTimer > 0 then return end
  self.skyTimer = 5
  world.setSkyTime((10 + storage.sky) * world.dayLength())
end

-- 把一批事件恢复成没发生过，连同还在排队的动作。names 里写事件编号，或者以 * 结尾的前缀。
function rearm(names)
  local function hit(id)
    for _, n in ipairs(names) do
      if n == id or (n:sub(-1) == "*" and id:sub(1, #n - 1) == n:sub(1, -2)) then return true end
    end
  end
  for id in pairs(copy(storage.fired)) do if hit(id) then storage.fired[id] = nil end end
  self.queue = util.filter(self.queue, function(q) return not (q.id and hit(q.id)) end)
end

function clearGroup(name)
  alive(name)
  for _, id in ipairs((storage.groups[name] or {ids = {}}).ids) do world.sendEntityMessage(id, "sfl_remove") end
  storage.groups[name] = nil
end

function pending(name)
  for _, q in ipairs(self.queue) do if q.act.spawn and q.act.group == name then return true end end
  return false
end

function fire(e)
  storage.fired[e.id] = storage.time
  sb.logInfo("[sfl] event %s", e.id)
  for _, a in ipairs(e.act or {}) do
    if a.delay then table.insert(self.queue, {wait = a.delay, act = a, id = e.id}) else act(a) end
  end
end

function act(a)
  if a.when and not check(a.when, world.players()) then return end
  if a.unflag then
    -- 正在路上的标记查询带的是旧值，丢掉重查。
    self.promises = nil
    for _, f in ipairs(a.unflag) do
      self.flags[f] = nil
      tell("sfl_flag", f, false)
    end
  end
  if a.rearm then rearm(a.rearm) end
  for _, g in ipairs(a.clear or {}) do clearGroup(g) end
  if a.sky then storage.sky = a.sky self.skyTimer = 0 end
  if a.place then for _, p in ipairs(a.place) do world.sendEntityMessage(p[1], "sfl_place", cellPos(p[2]), p[3]) end end
  if a.path then world.sendEntityMessage(a.path[1], "sfl_path", route(a.path[2]), a.path[3]) end
  if a.carry then
    alive(a.carry[1])
    for _, id in ipairs((storage.groups[a.carry[1]] or {ids = {}}).ids) do world.sendEntityMessage(id, "sfl_path", route(a.carry[2]), a.carry[3]) end
  end
  if a.go then world.sendEntityMessage(a.go[1], "sfl_mode", "goto", cellPos(a.go[2])) end
  if a.move then
    for _, id in ipairs(world.players()) do
      if not a.from or inside(a.from, world.entityPosition(id)) then world.sendEntityMessage(id, "sfl_move", cellPos(a.move)) end
    end
  end
  if a.flag then self.promises = nil self.flags[a.flag] = true tell("sfl_flag", a.flag) end
  if a.radio then tell("sfl_radio", a.radio, a.fresh) end
  if a.objective then tell("sfl_objective", a.objective) end
  if a.dialog then tell("sfl_dialog", a.dialog) end
  if a.effect then tell("sfl_effect", a.effect[1], a.effect[2]) end
  if a.cinematic then tell("sfl_cinematic", a.cinematic) end
  if a.fade then tell("sfl_vision", a.fade) end
  if a.warp then tell("sfl_warp", a.warp, a.anim) end
  if a.give then tell("sfl_give", a.give) end
  if a.money then tell("sfl_money", a.money) end
  if a.quest then tell("sfl_quest", a.quest) end
  if a.shake then tell("sfl_shake", a.shake[1], a.shake[2]) end
  if a.sound then tell("sfl_sound", a.sound) end
  if a.prop then world.setProperty(a.prop[1], a.prop[2] == nil and true or a.prop[2]) end
  if a.checkpoint then world.setPlayerStart(cellPos(a.checkpoint), true) end
  if a.send then
    for _, uid in ipairs(type(a.send[1]) == "table" and a.send[1] or {a.send[1]}) do
      world.sendEntityMessage(uid, a.send[2], a.send[3], a.send[4])
    end
  end
  if a.group and a.order then
    alive(a.group)
    for _, id in ipairs((storage.groups[a.group] or {ids = {}}).ids) do world.sendEntityMessage(id, a.order, a.arg) end
  end
  if a.lure then
    alive(a.lure[1])
    for _, id in ipairs((storage.groups[a.lure[1]] or {ids = {}}).ids) do world.sendEntityMessage(id, "sfl_lure", {at = cellPos(a.lure[2]), time = a.lure[3]}) end
  end
  if a.projectile then
    local p = a.projectile
    for i = 1, p.count or 1 do
      local at = vec2.add(cellPos(p.at), {sb.nrand((p.jitter or {0, 0})[1], 0), sb.nrand((p.jitter or {0, 0})[2], 0)})
      local params = copy(p.params or {})
      params.powerMultiplier = (self.scale or {dmg = 1}).dmg
      world.spawnProjectile(p.type, at, entity.id(), p.dir or {0, -1}, false, params)
    end
  end
  if a.spawn then spawn(a) end
end

function route(cells)
  local r = {}
  for i, c in ipairs(cells) do r[i] = cellPos(c) end
  return r
end

function spawn(a)
  local g = a.group or "misc"
  storage.groups[g] = storage.groups[g] or {ids = {}}
  storage.groups[g].keep = storage.groups[g].keep or a.keep
  for i = 1, a.count or 1 do
    local at = cellPos(a.at)
    if a.step then at = vec2.add(at, vec2.mul(a.step, i - 1)) end
    if a.jitter then at = vec2.add(at, {sb.nrand(a.jitter[1], 0), sb.nrand(a.jitter[2], 0)}) end
    local params = copy(a.params or {})
    params.persistent = false
    local id
    world.loadRegion({at[1] - 12, at[2] - 12, at[1] + 12, at[2] + 12})
    local scale = self.scale or {hp = 1, dmg = 1}
    -- 友军要扛得住敌人、也打得动敌人，所以两个倍率对调。小兵血量有上限，友军的伤害也要封顶，否则会抢光玩家的战斗。
    if string.find(a.type, "^sflally") or string.find(a.type, "^sflsand") then scale = {hp = scale.dmg, dmg = math.min(1.5, scale.hp)} end
    if a.spawn == "npc" then
      params.scriptConfig = params.scriptConfig or {}
      params.scriptConfig.sflScale = scale
      local sp = a.species or "human"
      if type(sp) == "table" then sp = sp[math.random(#sp)] end
      id = world.spawnNpc(at, sp, a.type, a.level or world.threatLevel(), math.random(1, 2 ^ 30), params)
    elseif a.spawn == "vehicle" then
      id = world.spawnVehicle(a.type, at, params)
    else
      -- 借用别的模组的首领和怪物：血量、伤害换成本剧情的基准值，再乘上玩家装备的倍率。
      if a.foe then
        params.healthLevelFunction, params.powerLevelFunction = "sflflat", "sflflat"
        params.statusSettings = {stats = {
          maxHealth = {baseValue = a.foe[1] * scale.hp}, powerMultiplier = {baseValue = a.foe[2] * scale.dmg}, protection = {baseValue = 0}
        }}
      end
      params.level = a.level or world.threatLevel()
      params.sflScale = scale
      id = world.spawnMonster(a.type, at, params)
    end
    if id then
      table.insert(storage.groups[g].ids, id)
      if not a.quiet then world.spawnProjectile("sflarrive", at, entity.id(), {0, 0}, false, {}) end
    end
  end
end

-- 持续刷怪点：在 when 满足、until 未满足时保持场上最多 max 个。
function spawner(r, dt, ps)
  r.timer = (r.timer or 0) - dt
  if r.timer > 0 then return end
  r.timer = r.every or 6
  if not check(r.when or {}, ps) or (r.stop and check(r.stop, ps)) then return end
  if alive(r.act.group) < (r.max or 4) then act(r.act) end
end
