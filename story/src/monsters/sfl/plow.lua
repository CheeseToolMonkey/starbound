require "/scripts/vec2.lua"
require "/scripts/util.lua"

-- 巨型挖掘机：沿着沙面爬行，朝最近敲响的桩子开过去；撞上炮塔就把炮塔碾碎。
function init()
  monster.setDamageTeam({type = "enemy", team = 2})
  monster.setDamageBar("None")
  monster.setName(config.getParameter("shortdescription", ""))
  monster.setDeathParticleBurst(nil)
  status.setPersistentEffects("sfl", {{stat = "invulnerable", amount = 1}})
  self.speed = 0
  self.facing = 1
  self.tilt = 0
  self.home = mcontroller.position()[1]
  self.half = 11.5
  animator.playSound("engine", -1)
  message.setHandler("sfl_goto", function(_, _, x) self.goal = x animator.playSound("roar") end)
  message.setHandler("sfl_remove", function() self.gone = true end)
end

function shouldDie() return self.gone == true end
function die() end

function ground(x)
  local y = mcontroller.position()[2]
  local hit = world.lineTileCollisionPoint({x, y + 30}, {x, y - 50}, {"Block", "Dynamic"})
  return hit and hit[1][2] or y - self.half
end

function update(dt)
  local pos = mcontroller.position()
  if self.wrecked then
    self.tilt = self.tilt + (2.9 - self.tilt) * math.min(1, dt * 1.5)
    pose()
    mcontroller.setVelocity({0, 0})
    return
  end
  local goal = self.goal or pos[1]
  local dx = goal - pos[1]
  local top = self.goal and (world.getProperty("sfl_plow_run") and 15 or 11) or 4
  local want = math.abs(dx) < 2 and 0 or util.clamp(dx * 0.5, -top, top)
  self.speed = self.speed + util.clamp(want - self.speed, -8 * dt, 8 * dt)
  if math.abs(self.speed) > 2.5 and math.abs(dx) > 8 then self.facing = self.speed > 0 and 1 or -1 end
  local a, b = ground(pos[1] - 13), ground(pos[1] + 13)
  local y = (a + b) / 2 + self.half + math.sin(world.time() * 9) * 0.12
  local slope = math.atan(b - a, 26)
  self.tilt = self.tilt + (slope * self.facing - self.tilt) * math.min(1, dt * 4)
  mcontroller.setVelocity({self.speed, util.clamp((y - pos[2]) * 5, -25, 25)})
  pose()
  monster.setDamageOnTouch(math.abs(self.speed) > 2)
  self.scan = (self.scan or 0) - dt
  if self.scan <= 0 then
    self.scan = 0.25
    local nose = {pos[1] + self.facing * 18, pos[2] - 5}
    for _, id in ipairs(world.monsterQuery(nose, 13)) do
      if world.entityTypeName(id) == "sflturret" then world.sendEntityMessage(id, "sfl_crush") end
    end
    if math.abs(self.speed) > 3 then
      for _, id in ipairs(world.playerQuery(pos, 60)) do world.sendEntityMessage(id, "sfl_shake", 0.5, 0.35) end
    end
    if self.goal and world.getProperty("sfl_plow_run") and math.abs(dx) < 4 then
      self.wrecked = true
      animator.stopAllSounds("engine")
      for i = -2, 2 do world.spawnProjectile("sflbigboom", vec2.add(pos, {i * 7, math.random(-5, 5)}), entity.id(), {0, 0}, false, {power = 0}) end
    end
  end
end

function pose()
  -- 引擎每一帧都按移动控制器的朝向重设翻转；只改动画的话，两边会打架，看起来就是左右来回摆。
  mcontroller.controlFace(self.facing)
  animator.setFlipped(self.facing < 0)
  animator.resetTransformationGroup("body")
  animator.rotateTransformationGroup("body", self.tilt)
end
