-- 剧情物件：终端、黑匣子、闸门、零件。行为全部由参数决定。
function init()
  self.p = config.getParameter("sfl") or {}
  -- track：外观一直跟着剧情标记走，标记撤掉就变回原样。可以写一串，全亮才算；trackNo 里有一个亮了就不算。
  self.track = self.p.track
  if self.track then storage.on = nil end
  local uid = config.getParameter("uniqueId") or self.p.uid
  if uid and not object.uniqueId() then object.setUniqueId(uid) end
  object.setInteractive(self.p.interactive ~= false and not self.p.gate)
  self.flags = {}
  self.poll = 0
  setState(storage.used and "used" or "idle")
  if self.p.gate then setGate(storage.open or self.p.open or false) end
  message.setHandler("sfl_open", function(_, _, v) setGate(v ~= false) end)
  message.setHandler("sfl_poke", function(_, _, id) onInteraction({sourceId = id}) end)
  message.setHandler("sfl_use", function() storage.used = true setState("used") end)
  message.setHandler("sfl_reset", function() storage.used = nil setState("idle") end)
end

function setState(s)
  if animator.animationState("prop") ~= nil then animator.setAnimationState("prop", s) end
  if self.p.light then object.setLightColor(s == "used" and (self.p.usedLight or {0, 0, 0}) or self.p.light) end
end

function setGate(open)
  if storage.open ~= nil and storage.open ~= open and animator.hasSound("gate") then animator.playSound("gate") end
  storage.open = open
  animator.setAnimationState("prop", open and "used" or "idle")
  -- step：平放在地上的舱盖，掀开以后留一道能踩、也能按住下键穿过去的格栅。
  if open and not self.p.step then object.setMaterialSpaces({}) else
    local m = {}
    for _, s in ipairs(object.spaces()) do table.insert(m, {s, open and "metamaterial:objectplatform" or "metamaterial:door"}) end
    object.setMaterialSpaces(m)
  end
end

function tracked(flags)
  for _, f in ipairs(type(self.track) == "table" and self.track or {self.track}) do if not flags[f] then return false end end
  for _, f in ipairs(self.p.trackNo or {}) do if flags[f] then return false end end
  return true
end

-- 平时只是背景，标记亮起以后，mat 列出的几行才能站上去。
function setTrack(on)
  if storage.on == on then return end
  storage.on = on
  setState(on and "used" or "idle")
  local m = {}
  if on then
    for _, s in ipairs(object.spaces()) do
      for _, y in ipairs(self.p.mat or {}) do if s[2] == y then table.insert(m, {s, "metamaterial:objectplatform"}) end end
    end
  end
  object.setMaterialSpaces(m)
end

function onInteraction(args)
  local id = args.sourceId
  if storage.used and not self.p.reuse then
    if self.p.usedText then world.sendEntityMessage(id, "sfl_radio", self.p.usedText) end
    return
  end
  self.pending = {id = id, prom = world.sendEntityMessage(id, "sfl_flags")}
end

function update(dt)
  -- 剧情已经推进过的物件，重新进图时直接显示为完成状态。
  self.poll = self.poll - dt
  -- label：有人走近时冒一句字，舱门用它说明通往哪一区。
  if self.p.label then
    self.near = (self.near or 0) - dt
    if self.near <= 0 then
      local seen = #world.playerQuery(object.position(), 16) > 0
      if seen and not self.seen then object.say(self.p.label) end
      self.seen = seen
      self.near = 0.5
    end
  end
  if self.track then
    if self.look and self.look:finished() then
      if self.look:succeeded() and self.look:result() then setTrack(tracked(self.look:result())) end
      self.look = nil
    end
    if self.poll <= 0 and not self.look then
      self.poll = 0.5
      local pid = world.players()[1]
      if pid then self.look = world.sendEntityMessage(pid, "sfl_flags") end
    end
  end
  if self.poll <= 0 and self.p.doneFlag and not storage.used then
    self.poll = 1
    local pid = world.players()[1]
    if pid then self.check = world.sendEntityMessage(pid, "sfl_flags") end
  end
  if self.check and self.check:finished() then
    if self.check:succeeded() and self.check:result() and self.check:result()[self.p.doneFlag] then
      if self.p.gate then setGate(true) end
      storage.used = true
      setState("used")
    end
    self.check = nil
  end
  local w = self.pending
  if not w or not w.prom:finished() then return end
  self.pending = nil
  local flags = w.prom:succeeded() and w.prom:result() or {}
  for _, f in ipairs(self.p.need or {}) do
    if not flags[f] then
      local text = self.p.needTexts and self.p.needTexts[f] or self.p.needText
      if text then world.sendEntityMessage(w.id, "sfl_radio", text, true) end
      if animator.hasSound("deny") then animator.playSound("deny") end
      return
    end
  end
  if animator.hasSound("use") then animator.playSound("use") end
  if not self.p.reuse then storage.used = true setState("used") end
  if self.p.flag then world.sendEntityMessage(w.id, "sfl_flag", self.p.flag) end
  if self.p.radio then world.sendEntityMessage(w.id, "sfl_radio", self.p.radio, true) end
  if self.p.dialog then world.sendEntityMessage(w.id, "sfl_dialog", self.p.dialog, entity.id()) end
  if self.p.give then world.sendEntityMessage(w.id, "sfl_give", self.p.give) end
  if self.p.move then
    local at = object.position()
    world.sendEntityMessage(w.id, "sfl_move", {at[1] + self.p.move[1], at[2] + self.p.move[2]})
  end
  if self.p.warp then world.sendEntityMessage(w.id, "sfl_warp", self.p.warp) end
  if self.p.mark then world.sendEntityMessage("sfl_scene", "sfl_mark", self.p.mark) end
  if self.p.event then world.sendEntityMessage("sfl_scene", "sfl_event", self.p.event) end
  if self.p.opens then world.sendEntityMessage(self.p.opens, "sfl_open", true) end
  if self.p.vanish then object.smash(true) end
end
