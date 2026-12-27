require "/scripts/sfl/arms.lua"

-- 战舰改装台：左边选装备，右边看说明、数值和花费，点按钮升级。
local ROW, TOP = 24, 236
local PIP = 9

function init()
  self.canvas = widget.bindCanvas("canvas")
  self.cfg = sflArms.config()
  self.pick = "pulse"
  self.time, self.wait, self.glow = 0, 0, 0
end

local function text(s, x, y, size, color, align, wrap)
  self.canvas:drawText(s, {position = {x, y}, horizontalAnchor = align or "left", verticalAnchor = wrap and "top" or "mid", wrapWidth = wrap}, size, color)
end

local function box(x, y, w, h, color) self.canvas:drawRect({x, y, x + w, y + h}, color) end

local function frame(x, y, w, h, color)
  box(x, y, w, 1, color) box(x, y + h - 1, w, 1, color) box(x, y, 1, h, color) box(x + w - 1, y, 1, h, color)
end

local function dim(c, f, a) return {c[1] * f, c[2] * f, c[3] * f, a or 255} end

function update(dt)
  self.time = self.time + dt
  self.glow = math.max(0, self.glow - dt * 1.6)
  self.wait = self.wait - dt
  if self.wait <= 0 then
    self.wait = 0.25
    self.ask = world.sendEntityMessage(player.id(), "sfl_data")
  end
  if self.ask and self.ask:finished() then
    if self.ask:succeeded() then self.arms = self.ask:result().arms end
    self.ask = nil
  end
  if self.buying and self.buying:finished() then
    local r = self.buying:succeeded() and self.buying:result() or {ok = false, reason = "改装台没有响应"}
    self.buying = nil
    self.wait = 0
    self.note = not r.ok and r.reason or nil
    if r.ok then
      self.glow = 1
      pane.playSound("/sfx/interface/ship_confirm2.ogg")
    else
      pane.playSound("/sfx/interface/clickon_error.ogg")
    end
  end
  draw()
end

function draw()
  local c, cfg, a = self.canvas, self.cfg, self.arms
  c:clear()
  text("战舰改装台", 14, 257, 10, {235, 225, 200})
  if not a then return end
  text(cfg.salvageName .. "  " .. a.salvage, 300, 257, 8, {255, 205, 110}, "right")
  text("像素  " .. player.currency("money"), 412, 257, 8, {190, 225, 240}, "right")

  for i, name in ipairs(cfg.order) do
    local t, y, level = cfg.tracks[name], TOP - i * ROW, a.levels[name]
    local on = name == self.pick
    if on then box(10, y, 158, ROW - 2, dim(t.color, 0.28, 230)) box(10, y, 2, ROW - 2, t.color) end
    c:drawImage("/interface/sfl/arms/" .. name .. ".png", {14, y - 1}, 0.7, level > 0 and {255, 255, 255} or {90, 90, 100}, false)
    text(t.name, 42, y + 15, 7, level > 0 and {235, 235, 235} or {130, 130, 140})
    for k = 1, cfg.maxLevel do box(42 + (k - 1) * (PIP + 2), y + 4, PIP, 4, k <= level and t.color or {42, 50, 62}) end
    if level == 0 then text("未解锁", 162, y + 15, 6, {150, 120, 90}, "right") end
  end

  local name = self.pick
  local t, level = cfg.tracks[name], a.levels[name]
  local x = 182
  c:drawImage("/interface/sfl/arms/" .. name .. ".png", {x, 192}, 1.4, {255, 255, 255}, false)
  if self.glow > 0 then box(x - 4, 190, 246, 48, {t.color[1], t.color[2], t.color[3], self.glow * 130}) end
  text(t.name, x + 54, 226, 11, t.color)
  text(t.kind .. (level > 0 and ("  等级 " .. level .. " / " .. cfg.maxLevel) or "  未解锁"), x + 54, 211, 7, {170, 185, 195})
  text(t.about, x + 54, 203, 7, {215, 220, 225}, "left", 186)

  local label, now = sflArms.stat(name, t, level)
  local _, after = sflArms.stat(name, t, math.min(cfg.maxLevel, level + 1))
  local _, best = sflArms.stat(name, t, cfg.maxLevel)
  text(label, x, 160, 8, {200, 205, 210})
  box(x + 62, 156, 110, 8, {26, 34, 46})
  if level < cfg.maxLevel then box(x + 62, 156, 110 * after / best, 8, dim(t.color, 0.45)) end
  if level > 0 then box(x + 62, 156, 110 * now / best, 8, t.color) end
  text(level > 0 and tostring(now) or "0", x + 178, 160, 8, {255, 255, 255})
  if level < cfg.maxLevel then text("升级后 " .. after, x + 242, 148, 7, {150, 235, 170}, "right") end

  local y = 130
  for _, k in ipairs({3, 5}) do
    local got = level >= k
    box(x, y - 5, 28, 11, got and dim(t.color, 0.7) or {36, 44, 56})
    text(k .. " 级", x + 14, y, 7, {255, 255, 255}, "mid")
    text(t.milestones[tostring(k)], x + 36, y, 7, got and {240, 240, 240} or {140, 150, 160})
    y = y - 17
  end

  local cost = sflArms.cost(cfg, level)
  if cost then
    local okS, okM = a.salvage >= cost.salvage, player.currency("money") >= cost.money
    text("需要", x, 82, 7, {170, 185, 195})
    text(cfg.salvageName .. " " .. cost.salvage, x + 26, 82, 8, okS and {255, 205, 110} or {230, 90, 80})
    text("像素 " .. cost.money, x + 112, 82, 8, okM and {190, 225, 240} or {230, 90, 80})
    local ready = okS and okM
    local pulse = ready and 0.55 + 0.12 * math.sin(self.time * 4) or 0.2
    box(x, 44, 242, 26, dim(t.color, pulse))
    frame(x, 44, 242, 26, ready and t.color or {80, 88, 100})
    text(level == 0 and "解锁" or "升级到 " .. (level + 1) .. " 级", x + 121, 57, 10, ready and {255, 255, 255} or {150, 155, 165}, "mid")
  else
    text("已经升到最高等级", x + 121, 57, 10, t.color, "mid")
  end
  if self.note then text(self.note, x, 30, 7, {240, 130, 110}) else text("击毁赤环的船会得到" .. cfg.salvageName .. "，越大的船给得越多。", x, 30, 7, {130, 145, 155}) end
end

function click(at, button, down)
  if not down or button ~= 0 or not self.arms then return end
  if at[1] > 412 and at[2] > 248 then return pane.dismiss() end
  for i, name in ipairs(self.cfg.order) do
    local y = TOP - i * ROW
    if at[1] >= 10 and at[1] <= 168 and at[2] >= y and at[2] < y + ROW - 2 then
      self.pick, self.note = name, nil
      pane.playSound("/sfx/interface/clickon_success.ogg")
    end
  end
  if at[1] >= 182 and at[1] <= 424 and at[2] >= 44 and at[2] <= 70 and not self.buying then
    self.buying = world.sendEntityMessage(player.id(), "sfl_arms_buy", self.pick)
  end
end
