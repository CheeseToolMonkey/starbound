-- 对话框：左侧头像，右侧逐字显示的台词，下面是选项。选项可以按种族、剧情标记出现。
function init()
  self.canvas = widget.bindCanvas("canvas")
  self.story = root.assetJson("/scripts/sfl/story.config")
  self.data = root.assetJson("/scripts/sfl/dialogs.config")[config.getParameter("dialog")]
  self.state = player.getProperty("sfl") or {}
  self.state.flags = self.state.flags or {}
  self.shown = 0
  self.hover = nil
  if not self.data then pane.dismiss() return end
  for _, e in ipairs(self.data.entries) do
    if allowed(e) then go(e.node) break end
  end
  if not self.node then pane.dismiss() end
end

function allowed(e)
  for _, f in ipairs(e.flags or {}) do if not self.state.flags[f] then return false end end
  for _, f in ipairs(e.no or {}) do if self.state.flags[f] then return false end end
  if e.species then
    local ok = false
    for _, s in ipairs(e.species) do if s == player.species() then ok = true end end
    local other = false
    for _, x in ipairs(e.species) do if x == "other" then other = true end end
    if other and not self.story.vanilla[player.species()] then ok = true end
    if not ok then return false end
  end
  return true
end

function fill(t)
  local words = {
    ship = self.state.shipName or "无名号",
    player = player.name and player.name() or world.entityName(player.id()) or "你",
    species = self.story.speciesNames[player.species()] or "旅人"
  }
  return (t:gsub("<(%a+)>", words))
end

local function send(name, ...) world.sendEntityMessage(player.id(), name, ...) end

function setFlag(f)
  self.state.flags[f] = true
  send("sfl_flag", f)
end

function go(id)
  local n = self.data.nodes[id]
  if not n then pane.dismiss() return end
  self.node = n
  self.page = 1
  self.pages = type(n.text) == "table" and n.text or {n.text}
  if n.raceText then
    local t = n.raceText[player.species()] or n.raceText.other
    if t then
      self.pages = copyList(self.pages)
      for _, x in ipairs(type(t) == "table" and t or {t}) do table.insert(self.pages, x) end
    end
  end
  for _, f in ipairs(n.set or {}) do setFlag(f) end
  if n.give then send("sfl_give", n.give) end
  if n.send then send("sfl_relay", n.send[1], n.send[2], n.send[3]) end
  begin()
end

function copyList(l) local r = {} for i, v in ipairs(l) do r[i] = v end return r end

function begin()
  local t = self.pages[self.page]
  local who, text = nil, t
  if type(t) == "table" then who, text = t[1], t[2] end
  self.who = who or self.node.who or self.data.who
  self.text = fill(text)
  self.len = utf8.len(self.text) or #self.text
  self.shown = 0
  self.options = nil
  widget.setVisible("nameBox", false)
  self.voice = 0
end

function lastPage() return self.page >= #self.pages end

function finish()
  self.shown = self.len
  if lastPage() then
    self.options = {}
    for _, o in ipairs(self.node.options or {}) do if allowed(o) then table.insert(self.options, o) end end
    if #self.options == 0 then table.insert(self.options, {text = self.node.to and "继续" or "离开", to = self.node.to}) end
    if self.node.input then
      widget.setVisible("nameBox", true)
      widget.setText("nameBox", self.state.shipName or "")
      widget.focus("nameBox")
    end
  end
end

function choose(o)
  for _, f in ipairs(o.set or {}) do setFlag(f) end
  if o.data then for k, v in pairs(o.data) do self.state[k] = v send("sfl_set", k, v) end end
  if o.claim then send("sfl_claim", o.claim[1], o.claim[2]) end
  if o.quest then send("sfl_quest", o.quest) end
  if o.warp then send("sfl_warp", o.warp) end
  if o.vision then send("sfl_vision", o.vision) end
  if o.send then send("sfl_relay", o.send[1], o.send[2], o.send[3]) end
  if self.node.input and not o.skipInput then
    local name = widget.getText("nameBox"):gsub("[%^<>;]", "")
    if name:gsub("%s", "") == "" then name = self.state[self.node.input] or "无名号" end
    if (utf8.len(name) or 0) > 12 then name = name:sub(1, utf8.offset(name, 13) - 1) end
    self.state[self.node.input] = name
    send("sfl_set", self.node.input, name)
  end
  if o.to then go(o.to) else pane.dismiss() end
end

function nameDone() if self.options then choose(self.options[1]) end end

function advance()
  if self.shown < self.len then finish()
  elseif not lastPage() then self.page = self.page + 1 begin()
  elseif not self.options then finish() end
end

function click(pos, button, down)
  if not down or button ~= 0 then return end
  if self.options then
    local i = optionAt(pos)
    if i then choose(self.options[i]) end
  else advance() end
end

function optionY(i) return 12 + (#self.options - i) * 13 end

function optionAt(pos)
  for i = 1, #self.options do
    local y = optionY(i)
    if pos[1] > 88 and pos[1] < 412 and pos[2] >= y - 2 and pos[2] < y + 11 then return i end
  end
end

function update(dt)
  if not self.node then return end
  -- 点过画布以后焦点会被画布拿走，起名时要一直把键盘留给输入框。
  if self.options and self.node.input and not widget.hasFocus("nameBox") then widget.focus("nameBox") end
  local c = self.canvas
  c:clear()
  local s = self.story.speakers[self.who] or self.story.speakers.unknown
  if self.who ~= "none" then
    c:drawImage(s.portrait, {10, 74}, 1)
    c:drawText(s.name, {position = {43, 68}, horizontalAnchor = "mid", verticalAnchor = "top", wrapWidth = 74}, 8, {255, 214, 130})
    if s.title then c:drawText(s.title, {position = {43, 56}, horizontalAnchor = "mid", verticalAnchor = "top", wrapWidth = 74}, 6, {130, 170, 190}) end
  end
  if self.shown < self.len then
    self.shown = math.min(self.len, self.shown + dt * 45)
    self.voice = self.voice - dt
    if self.voice <= 0 then self.voice = 0.09 pane.playSound("/sfx/interface/aichatter3_loop.ogg", 0, 0.0) end
    if self.shown >= self.len and lastPage() then finish() end
  end
  local n = math.floor(self.shown)
  local cut = n >= self.len and self.text or self.text:sub(1, (utf8.offset(self.text, n + 1) or #self.text + 1) - 1)
  cut = cut:gsub("%^[^;]*$", "") -- 逐字显示时不露出写到一半的颜色标记
  c:drawText(cut, {position = {92, 142}, horizontalAnchor = "left", verticalAnchor = "top", wrapWidth = 318}, 8, self.who == "none" and {190, 200, 225} or {232, 238, 244})
  if self.options then
    local at = optionAt(c:mousePosition())
    for i, o in ipairs(self.options) do
      local y = optionY(i)
      if i == at then c:drawRect({88, y - 2, 412, y + 11}, {60, 110, 140, 130}) end
      c:drawText("› " .. fill(o.text), {position = {92, y + 9}, horizontalAnchor = "left", verticalAnchor = "top"}, 8, i == at and {255, 255, 255} or (o.species and {255, 200, 120} or {150, 220, 240}))
    end
  elseif self.shown >= self.len then
    c:drawText("点击继续", {position = {412, 10}, horizontalAnchor = "right", verticalAnchor = "bottom"}, 7, {120, 150, 170})
  end
end
