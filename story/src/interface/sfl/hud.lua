function init()
  self.canvas = widget.bindCanvas("canvas")
  self.names = root.assetJson("/scripts/sfl/story.config:copilots")
  self.tracks = root.assetJson("/scripts/sfl/arms.config:tracks")
  self.idle, self.time = 0, 0
end

local function box(c, x, y, w, h, color) c:drawRect({x, y, x + w, y + h}, color) end

-- 斜切的分段进度条。
local function bar(c, x, y, w, h, f, color, dark, cells)
  cells = cells or 20
  local step = w / cells
  f = math.max(0, math.min(1, f))
  for i = 1, cells do
    local x0 = x + (i - 1) * step
    c:drawPoly({{x0 + 2, y}, {x0 + step + 1, y}, {x0 + step - 1, y + h}, {x0, y + h}}, dark, 1)
    if f * cells >= i - 0.5 then
      c:drawTriangles({{{x0 + 2, y}, {x0 + step + 0.6, y}, {x0 + step - 1.4, y + h}}, {{x0 + 2, y}, {x0 + step - 1.4, y + h}, {x0, y + h}}}, color)
    end
  end
end

local function text(c, s, x, y, size, color, align)
  c:drawText(s, {position = {x, y}, horizontalAnchor = align or "left", verticalAnchor = "mid"}, size, color)
end

local function icon(c, name, x, y, scale, color) c:drawImage("/interface/sfl/arms/" .. name .. ".png", {x, y}, scale, color or {255, 255, 255}, false) end

function update(dt)
  self.time = self.time + dt
  local p = world.sendEntityMessage(player.id(), "sfl_hudget")
  local r = p:finished() and p:succeeded() and p:result() or nil
  local c = self.canvas
  c:clear()
  if not r or not r.ship then
    self.idle = self.idle + dt
    if self.idle > 0.3 then pane.dismiss() end
    return
  end
  self.idle = 0
  local s = r.ship
  local blink = 0.6 + 0.4 * math.sin(self.time * 9)
  text(c, r.name, 10, 53, 8, {235, 225, 200})
  if r.objective and r.objective.text then
    text(c, r.objective.text, 390, 53, 8, {255, 220, 130}, "right")
    if r.objective.progress then
      box(c, 150, 46, 240, 1, {60, 48, 24})
      box(c, 150, 46, 240 * math.max(0, math.min(1, r.objective.progress)), 1, {255, 200, 90})
    end
  end

  local f = s.hull / s.maxHull
  local low = f < 0.3
  text(c, "护盾", 10, 36, 7, {150, 210, 235})
  bar(c, 34, 33, 104, 7, s.shield / s.maxShield, s.holding and {210, 250, 255} or {80, 185, 255}, {24, 46, 66})
  text(c, "船体", 10, 24, 7, {220, 190, 170})
  bar(c, 34, 21, 104, 7, f, low and {255 * blink, 70, 50} or {235, 170, 90}, {60, 36, 26})
  text(c, "冲刺", 10, 12, 7, {180, 220, 190})
  bar(c, 34, 10, 104, 5, s.dash, s.dashes > 0 and {130, 240, 170} or {70, 120, 80}, {24, 44, 32}, 10)

  -- 四种主炮
  for i, m in ipairs(s.mains) do
    local x, on, own = 150 + (i - 1) * 27, m[1] == s.main, m[2] > 0
    local color = self.tracks[m[1]].color
    box(c, x, 17, 25, 25, on and {color[1] * 0.35, color[2] * 0.35, color[3] * 0.35, 235} or {16, 24, 34, 200})
    if on then box(c, x, 17, 25, 1, color) box(c, x, 41, 25, 1, color) end
    icon(c, m[1], x + 1, 18, 0.72, own and (on and {255, 255, 255} or {150, 150, 160}) or {45, 48, 56})
  end
  text(c, "[G] " .. self.tracks[s.main].name, 150, 9, 7, self.tracks[s.main].color)
  if s.main == "lance" or s.heat > 0.02 then
    box(c, 218, 7, 38, 4, {50, 30, 26})
    box(c, 218, 7, 38 * s.heat, 4, s.overheat and {255 * blink, 60, 40} or {255, 180 - 110 * s.heat, 70})
  end

  -- 导弹和鱼雷
  icon(c, "swarm", 264, 18, 0.72, s.volleys > 0 and {255, 255, 255} or {90, 90, 100})
  for i = 1, s.maxVolleys do
    local fill = i <= s.volleys and 1 or (i == s.volleys + 1 and s.volleyLoad or 0)
    box(c, 289, 10 + i * 8, 14, 5, {48, 36, 26})
    box(c, 289, 10 + i * 8, 14 * math.max(0, fill), 5, i <= s.volleys and {255, 170, 90} or {150, 100, 60})
  end
  text(c, "[右键]", 284, 9, 7, {200, 180, 160}, "mid")
  local ready = s.nova >= 1
  box(c, 310, 17, 34, 25, {30, 18, 44, 220})
  box(c, 310, 17, 34 * s.nova, 25, ready and {200 * blink, 90 * blink, 255 * blink, 170} or {90, 40, 130, 150})
  icon(c, "nova", 315, 18, 0.72)
  text(c, ready and "[H] 发射" or "[H] " .. math.floor(s.nova * 100) .. "%", 327, 9, 7, ready and {240, 190, 255} or {160, 130, 180}, "mid")

  local co = self.names[s.copilot]
  if co then
    local can = s.ability >= 1
    text(c, "[F] " .. co.name, 352, 36, 7, can and {160, 240, 170} or {140, 140, 140})
    text(c, co.ability, 352, 26, 7, can and {160, 240, 170} or {140, 140, 140})
    box(c, 352, 18, 40, 3, {22, 34, 26})
    box(c, 352, 18, 40 * s.ability, 3, can and {160, 240, 170} or {90, 110, 95})
  end
  text(c, "合金 " .. (r.salvage or 0), 392, 9, 7, {255, 205, 110}, "right")
end
