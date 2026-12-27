-- 选站界面：晨星号的侧影上排着十二座城区，点一下就过去。
local X0, STEP, Y = 33, 41.2, 118

function init()
  self.canvas = widget.bindCanvas("canvas")
  self.cfg = root.assetJson("/interface/sfl/stations.config")
  self.here = config.getParameter("here")
  self.time, self.wait = 0, 0
end

local function text(s, x, y, size, color, align, wrap)
  self.canvas:drawText(s, {position = {x, y}, horizontalAnchor = align or "left", verticalAnchor = "mid", wrapWidth = wrap}, size, color)
end

local function box(x, y, w, h, color) self.canvas:drawRect({x, y, x + w, y + h}, color) end

local function at(i) return X0 + (i - 1) * STEP end

local function hovered(p)
  if p[2] < 44 or p[2] > 190 then return end
  local i = math.floor((p[1] - X0) / STEP + 1.5)
  if self.cfg.stations[i] then return i end
end

-- 任务目标落在哪个城区：不在这一区时，是去目标路上的下一站。
local function goalStation(r)
  if not r.goal then return end
  if not r.next then return (self.here or 0) + 1 end
  for i, s in ipairs(self.cfg.stations) do if s.world == r.next then return i end end
end

function update(dt)
  self.time = self.time + dt
  self.wait = self.wait - dt
  if self.wait <= 0 then
    self.wait = 0.5
    self.ask = world.sendEntityMessage(player.id(), "sfl_compass")
  end
  if self.ask and self.ask:finished() then
    local r = self.ask:succeeded() and self.ask:result() or {}
    self.goal = goalStation(r)
    self.ask = nil
  end
  local c = self.canvas
  c:clear()
  local pick = hovered(c:mousePosition())
  text("晨星号 · 城区传送门", 14, 197, 10, {235, 225, 200})
  text("船尾", 14, 176, 7, {120, 150, 170})
  text("船头", 500, 176, 7, {120, 150, 170}, "right")
  for i, s in ipairs(self.cfg.stations) do
    local x, on, here = at(i), i == pick, i - 1 == self.here
    local pulse = 0.5 + 0.5 * math.sin(self.time * 5)
    local col = here and {120, 226, 255} or {235, 215, 170}
    if on then box(x - 19, 48, 38, 140, {120, 226, 255, 26}) end
    c:drawLine({x, Y - 26}, {x, Y - 6}, {col[1], col[2], col[3], 160}, 1)
    if i == self.goal then
      box(x - 7, Y - 7, 14, 14, {255, 190, 70, 90 + math.floor(120 * pulse)})
      text("目标", x, Y + 40 + 2 * pulse, 7, {255, 200, 90}, "mid")
    end
    box(x - 5, Y - 5, 10, 10, {16, 24, 34})
    box(x - 4, Y - 4, 8, 8, on and {255, 255, 255} or col)
    text(tostring(i), x, Y - 32, 7, {120, 150, 170}, "mid")
    text(s.name, x, (i % 2 == 1) and Y - 42 or Y - 53, 7, on and {255, 255, 255} or col, "mid")
  end
  local s = self.cfg.stations[pick or (self.here or 0) + 1]
  text(s.name, 14, 32, 9, {255, 214, 130})
  text(s.text, 14, 17, 8, {200, 215, 225})
  if not pick then text("你在这里", 506, 32, 8, {120, 226, 255}, "right") elseif pick - 1 ~= self.here then text("点击前往", 506, 32, 8, {255, 255, 255}, "right") end
end

function click(pos, button, down)
  if not down or button ~= 0 then return end
  local i = hovered(pos)
  if not i or i - 1 == self.here then return end
  local s = self.cfg.stations[i]
  world.sendEntityMessage(player.id(), "sfl_warp", string.format("InstanceWorld:%s=%d.%d", s.world, s.at[1], s.at[2]), "beam")
  pane.playSound("/sfx/interface/ship_confirm1.ogg")
  pane.dismiss()
end
