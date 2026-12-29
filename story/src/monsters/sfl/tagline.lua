-- 锁定线：从胸口的识别灯连到它认准的那块牌子。跟随是走动的虚线，锁住是不动的实线加方框，击中时闪白。
-- 状态由 titan.lua 每一帧送来：line = {from, to, mode, dim}
local clock = 0
local HOT, AMBER, RED = {255, 250, 230}, {255, 196, 92}, {255, 72, 56}

-- 位置要用线头的真实坐标：地图首尾相接，写 {0, 0} 会被挪到另一头去
local function draw(a, b, color, width, alpha)
  localAnimator.addDrawable({position = a, line = {{0, 0}, {b[1] - a[1], b[2] - a[2]}}, width = width, color = {color[1], color[2], color[3], alpha or 255}, fullbright = true}, "ForegroundEntity+5")
end

-- 目标上的框。open 时只画四个角，锁住以后合拢
local function frame(c, r, color, width, closed)
  local P = {{c[1] - r, c[2] - r}, {c[1] + r, c[2] - r}, {c[1] + r, c[2] + r}, {c[1] - r, c[2] + r}}
  for i = 1, 4 do
    local a, b = P[i], P[i % 4 + 1]
    if closed then draw(a, b, color, width) else
      local d = {(b[1] - a[1]) * 0.28, (b[2] - a[2]) * 0.28}
      draw(a, {a[1] + d[1], a[2] + d[2]}, color, width)
      draw(b, {b[1] - d[1], b[2] - d[2]}, color, width)
    end
  end
end

function update()
  localAnimator.clearDrawables()
  localAnimator.clearLightSources()
  local L = animationConfig.animationParameter("line")
  if not L or not L.to then return end
  clock = clock + 1 / 60
  local a, b = L.from, L.to
  local d = {b[1] - a[1], b[2] - a[2]}
  local len = math.sqrt(d[1] * d[1] + d[2] * d[2])
  if len < 0.5 then return end
  d = {d[1] / len, d[2] / len}
  if L.mode == "follow" then
    local step, on = 1.6, 0.8
    local s = (clock * 9) % step - step
    while s < len do
      local p, q = math.max(0, s), math.min(len, s + on)
      if q > p then draw({a[1] + d[1] * p, a[2] + d[2] * p}, {a[1] + d[1] * q, a[2] + d[2] * q}, AMBER, L.dim and 1 or 2, L.dim and 110 or 235) end
      s = s + step
    end
    frame(b, L.dim and 1.6 or 2.2 + 0.4 * math.sin(clock * 12), AMBER, L.dim and 1 or 2, false)
    localAnimator.addLightSource({position = a, color = {120, 80, 24}})
  elseif L.mode == "lock" then
    draw(a, b, RED, 4, 200)
    draw(a, b, HOT, 1)
    frame(b, 2, RED, 3, true)
    localAnimator.addLightSource({position = a, color = {190, 40, 30}})
    localAnimator.addLightSource({position = b, color = {190, 40, 30}})
  else
    draw(a, b, HOT, 5, 170)
    frame(b, 3, HOT, 4, true)
    localAnimator.addLightSource({position = b, color = {255, 240, 210}})
  end
end
