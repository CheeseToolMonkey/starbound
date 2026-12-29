require "/scripts/util.lua"
require "/scripts/vec2.lua"
require "/quests/scripts/portraits.lua"
require "/quests/scripts/questutil.lua"

-- 通用剧情任务：scriptConfig.stages 里每一步给出目标文字和完成它的剧情标记。
local function flags()
  local d = player.getProperty("sfl")
  return type(d) == "table" and d.flags or {}
end

function init()
  setPortraits()
  self.stages = config.getParameter("stages")
  storage.stage = storage.stage or 0
  self.timer = 0
  self.story = (player.worldId() or ""):find("InstanceWorld:sfl") ~= nil
  self.world = (player.worldId() or ""):match("InstanceWorld:(%w+)") or ""
  self.allPlaces = root.assetJson("/scripts/sfl/places.config")
  self.links = root.assetJson("/scripts/sfl/links.config")
  self.places = self.allPlaces[self.world] or {}
  message.setHandler("sfl_compass", function() return {stage = self.stage and self.stage.flag, at = self.pointed, goal = self.goal, next = self.nextWorld} end)
  if storage.stage > 0 then show() end
end

function questStart()
  storage.stage = 0
  world.sendEntityMessage(player.id(), "sfl_track")
  local m = config.getParameter("mission")
  if m then player.enableMission(m) end
  if config.getParameter("startFlag") then world.sendEntityMessage(player.id(), "sfl_flag", config.getParameter("startFlag")) end
  if config.getParameter("startRadio") then world.sendEntityMessage(player.id(), "sfl_radio", config.getParameter("startRadio")) end
  if config.getParameter("opening") then world.sendEntityMessage(player.id(), "sfl_opening") end
end

function show()
  local list = {}
  for i, s in ipairs(self.stages) do
    if i <= storage.stage and not s.hidden then table.insert(list, {s.text, i < storage.stage}) end
  end
  while #list > 4 do table.remove(list, 1) end
  local now = self.stages[storage.stage]
  if not self.story and now and not now.computer and player.hasItem("sflcommunicator") then
    table.insert(list, 1, {"使用 ^orange;晨星号信标^reset;，回到晨星号", false})
  end
  quest.setObjectiveList(list)
  local s = self.stages[storage.stage]
  self.stage = s
  self.goal = nil
  self.search = nil
  self.searchTimer = 0
  self.marked = nil
  self.route, self.nextWorld = nil, nil
  quest.setIndicators({})
end

-- 目标在别的地图时，沿着各地图之间的通道找最近的一条路，返回该走的第一个出口。
local function route(targets)
  if not self.links[self.world] then return end
  local seen, line = {[self.world] = true}, {{self.world}}
  while #line > 0 do
    local node = table.remove(line, 1)
    if node[1] ~= self.world then
      for _, uid in ipairs(targets) do
        if (self.allPlaces[node[1]] or {})[uid] then return node[2], node[3] end
      end
    end
    for _, l in ipairs(self.links[node[1]] or {}) do
      if not seen[l[1]] then
        seen[l[1]] = true
        table.insert(line, {l[1], node[2] or l[2], node[3] or l[1]})
      end
    end
  end
end

-- 当前这一步可以指向的东西，排在前面的优先；目标不在这张地图时，指向通往它的出入口。
local function candidates()
  local s, f, list = self.stage or {}, flags(), {}
  for _, u in ipairs(s.uids or {}) do if not f[u[1]] and (not u[3] or f[u[3]]) then table.insert(list, u[2]) end end
  if s.uid then table.insert(list, s.uid) end
  if self.route == nil then
    local here = false
    for _, u in ipairs(list) do here = here or self.places[u] ~= nil end
    self.route = false
    if not here and #list > 0 then
      local exit, to = route(list)
      if exit then self.route, self.nextWorld = exit, to end
      -- 中途离开的回忆和插曲没有常设入口，指回这个任务里最近一个能到的人。
      local i = storage.stage - 1
      while not self.route and i > 0 do
        local uid = self.stages[i].uid
        if uid and self.places[uid] then self.route = uid
        elseif uid then
          exit, to = route({uid})
          if exit then self.route, self.nextWorld = exit, to end
        end
        i = i - 1
      end
    end
  end
  if self.route then table.insert(list, self.route) end
  for _, u in ipairs(s.via or {}) do table.insert(list, u) end
  return list
end

local function shipComputer()
  if player.worldId() ~= player.ownShipWorldId() then return end
  for _, id in ipairs(world.objectQuery(mcontroller.position(), 250, {order = "nearest"})) do
    if (world.entityName(id) or ""):find("techstation") then return world.entityPosition(id) end
  end
end

-- 地图左右相连，引擎会取绕过边界的近路；剧情地图边界走不通，所以直接按坐标算方向。
local function point(at)
  if not at then quest.setCompassDirection(nil) return end
  local from = mcontroller.position()
  local d = self.story and {at[1] - from[1], at[2] - from[2]} or world.distance(at, from)
  quest.setCompassDirection(vec2.angle(d))
end

function updateCompass(dt)
  -- 舰战和战斗场面由导演直接给出坐标。
  local m = world.sendEntityMessage(player.id(), "sfl_targetget")
  local live = m:finished() and m:succeeded() and m:result() or nil
  if live then
    self.pointed = live
    point(live)
    return
  end
  if not self.goal then
    for _, uid in ipairs(candidates()) do if self.places[uid] then self.goal = self.places[uid] break end end
  end
  if self.search then
    local done = true
    for _, x in ipairs(self.search) do if not x.promise:finished() then done = false end end
    if done then
      self.goal = nil
      for _, x in ipairs(self.search) do
        -- 离得远的区域还没生成时引擎找不到目标，用地图里的已知位置。
        local at = x.promise:succeeded() and x.promise:result() or self.places[x.uid]
        if at then
          self.goal = at
          if self.marked ~= x.uid and x.promise:succeeded() and x.promise:result() then
            self.marked = x.uid
            quest.setParameter("target", {type = "entity", uniqueId = x.uid})
            quest.setIndicators({"target"})
          end
          break
        end
      end
      if not self.goal and self.stages[1].computer and not self.story then self.goal = shipComputer() end
      self.search = nil
    end
  else
    self.searchTimer = self.searchTimer - dt
    if self.searchTimer <= 0 then
      self.searchTimer = 0.5
      self.search = {}
      for _, uid in ipairs(candidates()) do table.insert(self.search, {uid = uid, promise = world.findUniqueEntity(uid)}) end
    end
  end
  self.pointed = self.goal
  point(self.pointed)
end

function completeOnce()
  self.retry = (self.retry or 0) - 0.4
  if self.retry <= 0 then self.retry = 4 storage.done = true quest.complete() end
end

function update(dt)
  self.timer = self.timer - dt
  if self.timer <= 0 then
    self.timer = 0.4
    local f = flags()
    local n = storage.stage
    -- 只按最靠后的已完成步骤推进，跳过的步骤视为完成。
    local reach = 1
    for i, s in ipairs(self.stages) do if f[s.flag] then reach = i + 1 end end
    -- 刚接任务的那一刻完成不会生效，任务会停在进行中；还在更新就说明没完成，隔几秒再试。
    if n > #self.stages then completeOnce() return end
    if reach > n then
      storage.stage = reach
      if reach > #self.stages then
        completeOnce()
        return
      end
      show()
      local r = self.stages[reach].radio
      if r and n > 0 then world.sendEntityMessage(player.id(), "sfl_radio", r) end
    end
  end
  updateCompass(dt)
end

function questComplete()
  setPortraits()
  questutil.questCompleteActions()
  local f = config.getParameter("completeFlag")
  if f then world.sendEntityMessage(player.id(), "sfl_flag", f) end
  local n = config.getParameter("next")
  if n then world.sendEntityMessage(player.id(), "sfl_quest", n) end
end
