require "/scripts/vec2.lua"
require "/scripts/sfl/arms.lua"

-- 玩家侧总控：剧情标记、无线电、对话框、护卫舰镜头与界面、种族开场。
local PROP = "sfl"

local function load()
  local d = player.getProperty(PROP)
  if type(d) ~= "table" then d = {} end
  d.flags = d.flags or {}
  d.copilot = d.copilot or "wrench"
  d.arms = d.arms or {}
  d.arms.levels = sflArms.levels(sflArms.config(), d.arms.levels)
  d.arms.main = d.arms.main or "pulse"
  d.arms.salvage = d.arms.salvage or 0
  return d
end

local function save() player.setProperty(PROP, self.data) end

function setFlag(name, value)
  if value == nil then value = true end
  if name == "rev_restart" then
    -- 从头体验新版：清掉剧情标记，改装、合金、船名都留着。
    self.data.flags = {}
    self.data.rev = 2
    save()
    return startQuest("sfl2_p1")
  elseif name == "rev_keep" then
    self.data.rev = 2
    self.resumeWait = 40
    save()
    return
  end
  if self.data.flags[name] == value then return end
  self.data.flags[name] = value
  save()
  sb.logInfo("[sfl] flag %s = %s", name, value)
end

function init()
  self.data = load()
  self.cfg = root.assetJson("/scripts/sfl/story.config")
  self.radio = {}
  self.radioTimer = 0
  self.hud = nil
  self.checkTimer = 1

  message.setHandler("sfl_flag", function(_, _, name, value) setFlag(name, value) end)
  message.setHandler("sfl_flags", function(_, isLocal) return self.data.flags end)
  message.setHandler("sfl_track", function() self.track = true end)
  message.setHandler("sfl_target", function(_, _, at) self.target = at self.targetAge = 0 end)
  message.setHandler("sfl_targetget", function() return self.target end)
  message.setHandler("sfl_power", function() return gearPower() end)
  message.setHandler("sfl_data", function(_, isLocal) return self.data end)
  message.setHandler("sfl_set", function(_, isLocal, key, value) self.data[key] = value save() end)
  message.setHandler("sfl_salvage", function(_, _, n)
    self.data.arms.salvage = self.data.arms.salvage + n
    self.gained = (self.gained or 0) + n
    save()
  end)
  message.setHandler("sfl_arms_main", function(_, _, name) self.data.arms.main = name save() end)
  message.setHandler("sfl_arms_buy", function(_, _, name) return buyArms(name) end)
  message.setHandler("sfl_arms", function(_, _, source)
    player.interact("ScriptPane", "/interface/sfl/armory.config", source or player.id())
  end)
  message.setHandler("sfl_radio", function(_, _, list, fresh)
    if fresh then self.radio = {} end
    queueRadio(list)
  end)
  message.setHandler("sfl_dialog", function(_, _, id, source) openDialog(id, source) end)
  message.setHandler("sfl_board", function(_, _, id, at)
    self.boardId, self.boardAt, self.boardTimer, self.boardLost = id, at, 0, 0
  end)
  message.setHandler("sfl_unboard", function() self.boardId = nil player.stopLounging() end)
  message.setHandler("sfl_hud", function(_, _, state) self.hud = state self.hudAge = 0 end)
  message.setHandler("sfl_hudget", function() self.hudPing = 0 return {ship = self.hud, objective = self.objective, name = shipName(), salvage = self.data.arms.salvage} end)
  message.setHandler("sfl_objective", function(_, _, text, progress) self.objective = {text = text, progress = progress} end)
  message.setHandler("sfl_ability", function(_, _, who)
    local line = self.cfg.abilityLines[who]
    if line then queueRadio({{who, line}}) end
  end)
  message.setHandler("sfl_warp", function(_, _, target, anim) player.warp(target, anim or "beam", false) end)
  message.setHandler("sfl_cinematic", function(_, _, file) player.playCinematic(file) end)
  message.setHandler("sfl_give", function(_, _, items) for _, i in ipairs(items) do player.giveItem(i) end end)
  -- 只能领一次的东西：标记和物品一起落账，已经有标记就什么都不给。
  message.setHandler("sfl_claim", function(_, _, flag, items)
    if self.data.flags[flag] then return false end
    setFlag(flag)
    for _, i in ipairs(items) do player.giveItem(i) end
    return true
  end)
  message.setHandler("sfl_money", function(_, _, n) player.addCurrency("money", n) end)
  message.setHandler("sfl_effect", function(_, _, name, time) status.addEphemeralEffect(name, time) end)
  message.setHandler("sfl_relay", function(_, _, uid, name, arg) world.sendEntityMessage(uid, name, arg) end)
  message.setHandler("sfl_shake", function(_, _, time, power) self.shake = {time = time, total = time, power = power or 1} end)
  message.setHandler("sfl_vision", function(_, _, id) player.interact("ScriptPane", root.assetJson("/interface/sfl/vision.config:" .. id), player.id()) end)
  message.setHandler("sfl_sound", function(_, _, file) world.sendEntityMessage(player.id(), "playAltMusic", {file}, 1) end)
  message.setHandler("sfl_pull", function(_, _, at, time) self.pull = {at = at, time = time} end)
  message.setHandler("sfl_drag", function(_, _, at, power)
    local d = world.distance(at, mcontroller.position())
    local l = math.max(1, vec2.mag(d))
    mcontroller.setVelocity(vec2.add(mcontroller.velocity(), {d[1] / l * power * 0.05, d[2] / l * power * 0.05}))
  end)
  message.setHandler("sfl_move", function(_, _, at)
    status.addEphemeralEffect("translocate", 0.4)
    mcontroller.setPosition(at)
    mcontroller.setVelocity({0, 0})
  end)
  message.setHandler("sfl_push", function(_, _, v) mcontroller.setVelocity(v) end)
  message.setHandler("sfl_opening", function() queueRadio(self.cfg.openings[player.species()] or self.cfg.openings.other) end)
  message.setHandler("sfl_quest", function(_, _, id)
    -- 试玩样板已经走到结局就不再给任务。否则任务窗口一弹出来就当场完成、发钱，再点拒绝又能重新接。
    for _, own in pairs(self.cfg.worldQuest) do
      if own == id then
        local s = root.questConfig(id).scriptConfig.stages
        if self.data.flags[s[#s].flag] then return end
        break
      end
    end
    startQuest(id)
  end)

  -- 进入剧情地图时把剧情任务设为追踪，指南针才会指它。
  self.track = (player.worldId() or ""):find("InstanceWorld:sfl") ~= nil
  -- 0.2.0 里被击沉再出击，会把战斗时的远景误存成平时的视野。修一次。
  if camera and not self.data.zoom and not self.data.zoomChecked then
    local z = camera.pixelRatio()
    if math.abs(z - math.floor(z + 0.5)) > 0.01 then camera.setPixelRatio(3) end
  end
  self.data.zoomChecked = true
  if self.data.zoom and not inBattle() then restoreZoom() end
end

-- 改装台：用击毁敌舰得到的合金和像素升级战舰装备。
function buyArms(name)
  local cfg, arms = sflArms.config(), self.data.arms
  local cost = cfg.tracks[name] and sflArms.cost(cfg, arms.levels[name])
  if not cost then return {ok = false, reason = "已经是最高等级"} end
  if arms.salvage < cost.salvage then return {ok = false, reason = cfg.salvageName .. "不够，击毁赤环的船可以得到"} end
  if player.currency("money") < cost.money then return {ok = false, reason = "像素不够"} end
  if cost.money > 0 and not player.consumeCurrency("money", cost.money) then return {ok = false, reason = "像素不够"} end
  arms.salvage = arms.salvage - cost.salvage
  arms.levels[name] = arms.levels[name] + 1
  save()
  return {ok = true}
end

function trackStory()
  -- 试玩样板有自己的任务，进了那张图就先指它。
  local own = self.cfg.worldQuest[(player.worldId() or ""):match("InstanceWorld:(%w+)") or ""]
  if own and player.hasActiveQuest(own) then
    if player.setTrackedQuest and player.trackedQuestId() ~= own then player.setTrackedQuest(own) end
    self.track = false
    return
  end
  for _, q in ipairs(self.cfg.questOrder) do
    if player.hasActiveQuest(q) then
      if player.setTrackedQuest and player.trackedQuestId() ~= q then player.setTrackedQuest(q) end
      self.track = false
      return
    end
  end
end

-- 按攻击倍率、生命和护甲估算玩家装备的强度，1 相当于刚做完第一个主线任务的角色。
function gearPower()
  local power = math.max(1, status.stat("powerMultiplier"))
  local tier = (power - 1) * 1.4
  local sum = 0
  for _, slot in ipairs({"head", "chest", "legs"}) do
    local item = player.equippedItem(slot)
    if item then
      local c = root.itemConfig(item)
      if c then sum = sum + (tonumber((c.parameters or {}).level or c.config.level) or 0) end
    end
  end
  tier = math.min(10, math.max(tier, sum / 3))
  return {
    hp = math.min(40, math.max(1, power * (0.5 + 0.5 * tier) / 2.5)),
    dmg = math.min(8, math.max(1, status.stat("maxHealth") / 100 * (1 + status.stat("protection") / 100) / 1.2))
  }
end

function shipName() return self.data.shipName or "无名号" end

function fill(text)
  local words = {ship = shipName(), player = world.entityName(player.id()) or "你", species = self.cfg.speciesNames[player.species()] or "旅人"}
  return (text:gsub("<(%a+)>", words))
end

function queueRadio(list)
  for _, m in ipairs(list or {}) do table.insert(self.radio, m) end
end

function sendRadio(m)
  local who, text = m[1], fill(m[2])
  local s = self.cfg.speakers[who] or self.cfg.speakers.unknown
  self.radioCount = (self.radioCount or 0) + 1
  player.radioMessage({
    messageId = "sfl_" .. who .. "_" .. self.radioCount .. "_" .. math.floor(os.time() % 100000), unique = false, type = "generic", important = false,
    text = text, senderName = s.name, portraitImage = s.portrait, portraitFrames = s.frames or 1, portraitSpeed = s.speed or 1,
    chatterSound = s.sound or "/sfx/interface/aichatter1_loop.ogg", persistTime = m[3] or math.max(2.2, #text / 28)
  })
  return math.max(1.5, #text / 24) + (m[3] or math.max(2.2, #text / 28)) * 0.55
end

function openDialog(id, source)
  local cfg = root.assetJson("/interface/sfl/dialog.config")
  cfg.dialog = id
  player.interact("ScriptPane", cfg, source or player.id())
end

-- 被抓钩拖拽、镜头震动这类短暂的身体反应。
function updateBody(dt)
  if self.pull then
    self.pull.time = self.pull.time - dt
    local d = world.distance(self.pull.at, mcontroller.position())
    if self.pull.time <= 0 or vec2.mag(d) < 3 then
      self.pull = nil
      mcontroller.setVelocity({0, 8})
    else
      mcontroller.setVelocity(vec2.mul(vec2.norm(d), 65))
    end
  end
  if self.shake then
    self.shake.time = self.shake.time - dt
    local f = self.shake.power * math.max(0, self.shake.time / self.shake.total)
    if mcontroller.onGround() and not player.isLounging() then
      mcontroller.controlModifiers({groundMovementModifier = 1 - 0.4 * math.min(1, f)})
      if math.random() < 0.2 * f then mcontroller.addMomentum({(math.random() * 2 - 1) * 4 * f, 2 * f}) end
    end
    if self.shake.time <= 0 then self.shake = nil end
  end
end

function startQuest(id)
  if not player.hasQuest(id) then
    player.startQuest(id)
    return true
  end
end

function update(dt)
  self.radioTimer = self.radioTimer - dt
  if self.radioTimer <= 0 and #self.radio > 0 then
    self.radioTimer = sendRadio(table.remove(self.radio, 1))
  end
  updateBody(dt)
  updatePilot(dt)
  self.checkTimer = self.checkTimer - dt
  if self.target then
    self.targetAge = self.targetAge + dt
    if self.targetAge > 1.5 then self.target = nil end
  end
  if self.checkTimer <= 0 then
    self.checkTimer = 2
    if self.track then trackStory() end
    checkStart()
  end
end

-- 做完原版 Erchius 采矿设施任务（或已经走得更远）就开始序章。
function checkStart()
  if self.data.started and self.data.rev then return resumeQuest() end
  if player.worldId() ~= player.ownShipWorldId() then return end
  if self.data.started then
    -- 0.1 版的存档：在船上问一次，要从头玩新版还是接着走。
    self.askWait = (self.askWait or 4) - 2
    if self.askWait <= 0 then
      self.askWait = 60
      openDialog("rev2")
    end
    return
  end
  for _, q in ipairs(self.cfg.startAfter) do
    if player.hasCompletedQuest(q) then
      self.data.started = true
      self.data.rev = 2
      save()
      startQuest("sfl2_p1")
      return
    end
  end
end

-- 主线任务被拒绝或意外丢失时，隔一段时间重新给出当前这一环。
function resumeQuest()
  self.resumeWait = (self.resumeWait or 0) + 2
  if self.resumeWait < 40 then return end
  self.resumeWait = 0
  for _, q in ipairs(self.cfg.questOrder) do
    if player.hasActiveQuest(q) then return end
    if not player.hasCompletedQuest(q) and not (not player.hasQuest(q) and self.data.flags[self.cfg.questLast[q]]) then
      if player.canStartQuest(q) then player.startQuest(q) end
      return
    end
  end
end

function inBattle()
  local w = player.worldId() or ""
  for _, b in ipairs(self.cfg.battles) do if w:find(b, 1, true) then return true end end
  return false
end

-- 平时的视野只在进战场时记一次，离开战场才还原。中途沉船再出击不会重新记。
function restoreZoom()
  if camera and self.data.zoom then camera.setPixelRatio(self.data.zoom) end
  self.data.zoom = nil
  save()
end

function updatePilot(dt)
  local seat = player.isLounging() and player.loungingIn()
  local flying = seat and world.entityExists(seat) and world.entityName and world.entityType(seat) == "vehicle" and world.getProperty("sfl_frigate") == seat
  if self.boardId then
    self.boardTimer = self.boardTimer - dt
    -- 重新出击的位置可能离玩家很远，客户端要先移过去才看得到新船。
    if not flying and self.boardAt and world.magnitude(self.boardAt, mcontroller.position()) > 30 then
      player.stopLounging()
      mcontroller.setPosition(self.boardAt)
      mcontroller.setVelocity({0, 0})
    end
    if not world.entityExists(self.boardId) then
      self.boardLost = (self.boardLost or 0) + dt
      if self.boardLost > 6 then self.boardId = nil self.boardLost = 0 end
    elseif not flying and self.boardTimer <= 0 then
      self.boardTimer = 0.6
      self.boardLost = 0
      player.lounge(self.boardId, 0)
    end
    if flying then self.boardAt = nil end
  end
  if flying and not self.flying then
    self.flying = true
    if camera then
      if not self.data.zoom then self.data.zoom = camera.pixelRatio() save() end
      local width = camera.screenSize()[1]
      camera.setPixelRatio(math.max(1, width / (8 * self.cfg.battleViewWidth)), true)
    end
    self.hudPing = 5
  elseif not flying and self.flying then
    self.flying = false
    self.hud = nil
    if not inBattle() then restoreZoom() end
  end
  if flying and self.hud then
    self.hudPing = (self.hudPing or 0) + dt
    if self.hudPing > 1 then
      self.hudPing = 0
      player.interact("ScriptPane", {baseConfig = "/interface/sfl/hud.config"}, player.id())
    end
  end
  if self.hud then
    self.hudAge = (self.hudAge or 0) + dt
    if self.hudAge > 1.5 then self.hud = nil end
  end
end

function uninit()
  if self.flying and camera and self.data.zoom then camera.setPixelRatio(self.data.zoom) end
end
