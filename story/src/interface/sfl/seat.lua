-- 四席复演：坐在谁的位子上，就只看得见谁看得见的东西。四秒分成四格，可以来回看，换座位时停在同一格。
local W, TOP = 436, 72

function init()
  self.canvas = widget.bindCanvas("canvas")
  self.seat = config.getParameter("seat")
  self.art, self.seats = config.getParameter("art"), config.getParameter("seats")
  self.say, self.kettle = config.getParameter("say"), config.getParameter("kettle")
  self.slot, self.angle, self.sent = 1, 1, {}
  look()
end

local function flag(f)
  if self.sent[f] then return end
  self.sent[f] = true
  world.sendEntityMessage(player.id(), "sfl_flag", f)
end

function look()
  self.seen = self.seen or {}
  self.seen[self.seat] = self.seen[self.seat] or {}
  self.seen[self.seat][self.slot] = true
  if self.seat == "guild" and self.slot == 1 then flag("bt_s_guild") end
  if self.seat == "priest" and self.slot == 2 then flag("bt_s_priest") end
  if self.seat == "vilga" and self.slot == 2 then flag("bt_s_vilga") end
  -- 光斑扫到闸上，而且正好有手的那两格，才算看见。
  if self.seat == "sande" and self.angle == 3 and (self.slot == 1 or self.slot == 4) then flag("bt_s_kettle") end
end

function buttons()
  local L = {{8, 8, 60, "上一秒", function() self.slot = math.max(1, self.slot - 1) end}, {72, 8, 60, "下一秒", function() self.slot = math.min(4, self.slot + 1) end}}
  for i, s in ipairs(self.seats) do L[#L + 1] = {148 + (i - 1) * 48, 8, 44, s[2], function() self.seat = s[1] end, self.seat == s[1]} end
  if self.seat == "sande" then
    L[#L + 1] = {344, 8, 40, "转壶", function() self.angle = self.angle % 3 + 1 end}
    L[#L + 1] = {388, 8, 40, self.angle == 0 and "放回" or "拿开", function() self.angle = self.angle == 0 and 1 or 0 end}
  end
  return L
end

function click(pos, button, down)
  if not down or button ~= 0 then return end
  for _, b in ipairs(buttons()) do
    if pos[1] >= b[1] and pos[1] <= b[1] + b[3] and pos[2] >= b[2] and pos[2] <= b[2] + 14 then
      b[5]()
      pane.playSound("/sfx/interface/clickon_success.ogg", 0, 0.6)
      look()
      return
    end
  end
end

function update(dt)
  local c = self.canvas
  c:clear()
  c:drawImage(self.art .. self.seat .. "_" .. self.slot .. ".png", {8, TOP + 6}, 1)
  local text = self.say[self.seat][self.slot]
  if self.seat == "sande" then
    if self.angle > 0 then c:drawImage(self.art .. "kettle" .. self.angle .. "_" .. self.slot .. ".png", {24, TOP + 62}, 1) end
    local k = self.angle == 0 and self.kettle["0"] or self.kettle[tostring(self.angle)][self.slot]
    text = text .. "\n^#ffd682;" .. k
  end
  for i = 1, 4 do
    local x = 12 + (i - 1) * 30
    c:drawRect({x, 26, x + 26, 31}, i == self.slot and {120, 226, 255} or {50, 70, 90})
  end
  c:drawText(text, {position = {12, TOP}, horizontalAnchor = "left", verticalAnchor = "top", wrapWidth = 412}, 8, {232, 238, 244})
  local at = c:mousePosition()
  for _, b in ipairs(buttons()) do
    local hot = at[1] >= b[1] and at[1] <= b[1] + b[3] and at[2] >= b[2] and at[2] <= b[2] + 14
    c:drawRect({b[1], b[2], b[1] + b[3], b[2] + 14}, b[6] and {150, 112, 40} or hot and {60, 110, 140} or {30, 48, 66})
    c:drawText(b[4], {position = {b[1] + b[3] / 2, b[2] + 12}, horizontalAnchor = "mid", verticalAnchor = "top"}, 8, {240, 244, 250})
  end
end
