-- 忆砂幻象：画面慢慢浮现，一句一句点下去，最后记下剧情标记。
function init()
  self.canvas = widget.bindCanvas("canvas")
  self.v = config.getParameter("vision")
  self.page, self.time = 1, 0
end

function next()
  if self.time < 0.6 then return end
  if self.page >= #self.v.pages then
    if self.v.flag then world.sendEntityMessage(player.id(), "sfl_flag", self.v.flag) end
    self.closing = true
    pane.dismiss()
    return
  end
  self.page, self.time = self.page + 1, 0
end

function click(pos, button, down) if down then next() end end
function key(k, down) if down then next() end end

function update(dt)
  self.time = self.time + dt
  local c = self.canvas
  c:clear()
  local p, cap = self.v.pages[self.page], self.v.caption or 58
  local last = self.v.pages[self.page - 1]
  -- 同一张画的下一句不重新淡入。
  local same = last and last.image == p.image
  local a = math.min(255, math.floor(self.time * 220))
  if p.image then c:drawImage(p.image, {0, cap}, 1, {255, 255, 255, same and 255 or a}) end
  local name = world.entityName(player.id()) or ""
  local top = cap - 14
  if p.title then
    c:drawText("^shadow;" .. p.title, {position = {240, cap - 9}, horizontalAnchor = "mid", verticalAnchor = "top"}, 9, {240, 196, 92})
    top = cap - 23
  end
  c:drawText((p.text:gsub("<player>", name)), {position = {240, top}, horizontalAnchor = "mid", verticalAnchor = "top", wrapWidth = 420}, 8, {232, 236, 244, a})
  if self.time > 1.2 then c:drawText("点击继续", {position = {454, 4}, horizontalAnchor = "right", verticalAnchor = "bottom"}, 7, {130, 150, 170}) end
end

function uninit()
  -- 中途关掉窗口也算看过，避免剧情卡住。
  if not self.closing and self.v.flag then world.sendEntityMessage(player.id(), "sfl_flag", self.v.flag) end
end
