require "/scripts/vec2.lua"
require "/scripts/util.lua"

-- 舰战地图的可航行区域。表在制作地图时算好（build/nav.py），不依赖区域是否已经加载。
-- nav = {path, class, origin}
sflNav = {}
sflNav.__index = sflNav

local BITS = {}
for n = 0, 15 do BITS[string.format("%x", n)] = (n & 1) .. (n >> 1 & 1) .. (n >> 2 & 1) .. (n >> 3 & 1) end

function sflNav.new(nav)
  local step = root.assetJson(nav.path .. ":step")
  local class = root.assetJson(nav.path .. ":classes")[nav.class]
  -- 一个十六进制字符存四格，低位在左；展开成 0 和 1 再用。
  if not class then return nil end
  local rows = {}
  for i, r in ipairs(class.rows) do rows[i] = r:gsub(".", BITS):sub(1, class.w) end
  return setmetatable({step = step, rows = rows, origin = nav.origin, w = #rows[1], h = #rows}, sflNav)
end

function sflNav:grid(pos)
  return math.floor((pos[1] - self.origin[1]) / self.step) + 1, math.floor((pos[2] - self.origin[2]) / self.step) + 1
end

function sflNav:open(x, y)
  return x >= 1 and y >= 1 and x <= self.w and y <= self.h and self.rows[y]:byte(x) == 49
end

function sflNav:clear(pos) return self:open(self:grid(pos)) end

function sflNav:center(x, y)
  return {self.origin[1] + (x - 0.5) * self.step, self.origin[2] + (y - 0.5) * self.step}
end

-- 离 pos 最近、并且满足 accept 的空位。一圈一圈往外找。
function sflNav:nearest(pos, accept)
  local cx, cy = self:grid(pos)
  if self:open(cx, cy) and (not accept or accept(pos)) then return pos end
  for r = 1, 60 do
    local best, dist
    for dx = -r, r do
      local edge = math.abs(dx) == r
      for dy = -r, r, edge and 1 or 2 * r do
        if self:open(cx + dx, cy + dy) then
          local at = self:center(cx + dx, cy + dy)
          local d = vec2.mag(vec2.sub(at, pos))
          if (not dist or d < dist) and (not accept or accept(at)) then best, dist = at, d end
        end
      end
    end
    if best then return best end
  end
end

function sflNav:lineClear(from, dir, length)
  for l = self.step, length, self.step do
    if not self:clear(vec2.add(from, vec2.mul(dir, l))) then return false end
  end
  return true
end

local TURNS = {0.35, 0.7, 1.05, 1.4, 1.8, 2.2, 2.7}

-- 前方被残骸挡住时，换一个最接近原方向的空方向。记住上次绕的那一侧，免得左右来回。
function sflNav:steer(pos, v, look)
  local speed = vec2.mag(v)
  if speed < 0.5 then return v end
  local dir = vec2.div(v, speed)
  if self:lineClear(pos, dir, look) then return v end
  local side = self.side or 1
  for _, a in ipairs(TURNS) do
    for _, s in ipairs({side, -side}) do
      local d = vec2.rotate(dir, a * s)
      if self:lineClear(pos, d, look) then
        self.side = s
        return vec2.mul(d, speed)
      end
    end
  end
  return {0, 0}
end
