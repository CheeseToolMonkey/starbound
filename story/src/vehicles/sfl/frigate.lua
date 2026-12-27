require "/scripts/vec2.lua"
require "/scripts/util.lua"
require "/scripts/sfl/arms.lua"

-- 玩家护卫舰。A/D/W/S 推进，鼠标瞄准，左键主炮，右键蜂群导弹，空格冲刺，Shift 举盾，F 副驾能力，G 换主炮，H 坍缩鱼雷。

function init()
  self.cfg = config.getParameter
  self.arms = sflArms.config()
  self.level = sflArms.levels(self.arms, self.cfg("arms"))
  self.maxHull = track("hull").base * power("hull") * self.cfg("hullFactor", 1)
  self.maxShield = track("shield").base * power("shield") * self.cfg("shieldFactor", 1)
  self.speed = track("engine").base * power("engine")
  self.dashCooldown = track("engine").dash / power("engine")
  self.maxDashes = self.level.engine >= 5 and 2 or 1
  self.hull = self.maxHull
  self.shield = self.maxShield
  self.shieldWait = 0
  self.main = self.cfg("main", "pulse")
  if (self.level[self.main] or 0) < 1 then self.main = "pulse" end
  self.maxVolleys = track("swarm").charges + (self.level.swarm >= 3 and 1 or 0)
  self.volleys = self.maxVolleys
  self.volleyTimer = 0
  self.queue = {}
  self.queueTimer = 0
  self.gunTimer = 0
  self.gunSide = 1
  self.heat = 0
  self.overheat = false
  self.beamTimer = 0
  self.nova = self.cfg("novaCharge", 0.35)
  self.dashTimer, self.dashReady, self.dashes = 0, 0, self.maxDashes
  self.abilityWait = 0
  self.copilot = self.cfg("copilot", "wrench")
  self.facing = self.cfg("facing", 1)
  self.tilt = 0
  self.hudTimer = 0
  self.scan = 0
  self.barrier = 0
  self.alarmTimer = 0
  self.lastStand = self.level.hull >= 5
  self.pressed = {}
  self.dead = false
  self.locked = false
  vehicle.setDamageTeam({type = "friendly", team = 0})
  world.setProperty("sfl_frigate", entity.id())
  animator.playSound("engine", -1)
  animator.setSoundVolume("engine", 0, 0)
  setMain(self.main)
  hideBeam()

  message.setHandler("sfl_heal", function(_, _, n) self.hull = math.min(self.maxHull, self.hull + n * self.maxHull) end)
  message.setHandler("sfl_barrier", function(_, _, t) self.barrier = t self.shield = self.maxShield end)
  message.setHandler("sfl_kill_charge", function(_, _, n) self.nova = math.min(1, self.nova + n) end)
  message.setHandler("sfl_lock", function(_, _, v) self.locked = v end)
  message.setHandler("sfl_despawn", function() vehicle.destroy() end)
  message.setHandler("sfl_state", function() return state() end)
  message.setHandler("sfl_damage", function(_, _, n) hurt(n) end)
  message.setHandler("sfl_test", function(_, _, t) self.test = t end)
  message.setHandler("sfl_testset", function(_, _, k, v) if k == "main" then setMain(v) else self[k] = v end end)
end

function track(name) return self.arms.tracks[name] end
function power(name) return sflArms.scale(track(name), math.max(1, self.level[name])) end
function damageOf(name) return track(name).power * power(name) * (self.scan > 0 and 1.5 or 1) end

function setMain(name)
  if name == self.gunShown then return end
  self.gunShown = name
  self.main = name
  self.gunTimer = 0.25
  animator.setGlobalTag("gun", name)
  hideBeam()
end

function state()
  local t = track("swarm")
  local mains = {}
  for i, n in ipairs(self.arms.mains) do mains[i] = {n, self.level[n]} end
  return {
    hull = self.hull, maxHull = self.maxHull, shield = self.shield, maxShield = self.maxShield,
    volleys = self.volleys, maxVolleys = self.maxVolleys, volleyLoad = 1 - self.volleyTimer / t.reload,
    dash = self.dashes >= self.maxDashes and 1 or 1 - math.max(0, self.dashReady) / self.dashCooldown, dashes = self.dashes,
    ability = 1 - math.max(0, self.abilityWait) / 30, copilot = self.copilot,
    main = self.main, mains = mains, heat = self.heat, overheat = self.overheat, nova = self.nova,
    holding = self.holding, dead = self.dead, id = entity.id(), pos = mcontroller.position()
  }
end

-- 只在按下的那一刻返回 true。
function tapped(name)
  local now = held(name)
  local first = now and not self.pressed[name]
  self.pressed[name] = now
  return first
end

function held(name)
  if self.locked then return false end
  if self.test then return self.test[name] == true end
  return vehicle.controlHeld("seat", name)
end

function aim()
  if self.test and self.test.aim then return self.test.aim end
  return vehicle.aimPosition("seat")
end

function update(dt)
  if self.dead then return updateDead(dt) end
  local driver = vehicle.entityLoungingIn("seat")
  if driver and driver ~= self.driver then
    self.driver = driver
    vehicle.setInteractive(false)
  end

  move(dt, driver)
  weapons(dt, driver)
  defense(dt)

  self.hudTimer = self.hudTimer - dt
  if self.hudTimer <= 0 and driver then
    self.hudTimer = 0.1
    world.sendEntityMessage(driver, "sfl_hud", state())
  end
end

function move(dt, driver)
  local want = {0, 0}
  if driver or self.test then
    if held("left") then want[1] = want[1] - 1 end
    if held("right") then want[1] = want[1] + 1 end
    if held("up") then want[2] = want[2] + 1 end
    if held("down") then want[2] = want[2] - 1 end
  end
  local thrust = vec2.mag(want) > 0
  if thrust then want = vec2.norm(want) end

  if self.dashes < self.maxDashes then
    self.dashReady = self.dashReady - dt
    if self.dashReady <= 0 then
      self.dashes = self.dashes + 1
      self.dashReady = self.dashCooldown
    end
  end
  if self.dashTimer > 0 then
    self.dashTimer = self.dashTimer - dt
    mcontroller.setVelocity(vec2.mul(self.dashDir, self.cfg("dashSpeed")))
    if self.level.engine >= 3 then ram(driver) end
    if self.dashTimer <= 0 then mcontroller.setVelocity(vec2.mul(self.dashDir, self.speed)) end
  else
    if tapped("jump") and self.dashes > 0 then
      self.dashDir = thrust and want or {self.facing, 0}
      self.dashTimer = self.cfg("dashTime")
      if self.dashes == self.maxDashes then self.dashReady = self.dashCooldown end
      self.dashes = self.dashes - 1
      self.rammed = {}
      animator.playSound("dash")
      animator.burstParticleEmitter("trail")
    end
    local force = self.cfg("force") * (thrust and 1 or 0.45)
    mcontroller.approachVelocity(vec2.mul(want, self.speed), force)
  end

  if driver or (self.test and self.test.aim) then
    local d = world.distance(aim(), mcontroller.position())
    if math.abs(d[1]) > 4 then self.facing = d[1] > 0 and 1 or -1 end
  end

  local v = mcontroller.velocity()
  local target = util.clamp(v[2] / self.speed, -1, 1) * 0.2
  self.tilt = self.tilt + (target - self.tilt) * math.min(1, dt * 6)
  mcontroller.setRotation(self.tilt * self.facing)
  animator.setFlipped(self.facing < 0)
  animator.resetTransformationGroup("tilt")
  animator.rotateTransformationGroup("tilt", self.tilt)

  local on = thrust or self.dashTimer > 0
  animator.setAnimationState("engine", on and "on" or "off")
  animator.resetTransformationGroup("flame")
  local s = self.dashTimer > 0 and 1.9 or 1
  animator.scaleTransformationGroup("flame", {s, 1}, {-22, -0.4})
  animator.setLightActive("engine", on)
  animator.setParticleEmitterActive("trail", self.dashTimer > 0)
  animator.setSoundVolume("engine", on and 0.7 or 0.15, 0.2)
end

function world2(offset)
  local o = vec2.rotate(offset, self.tilt)
  return vec2.add(mcontroller.position(), {o[1] * self.facing, o[2]})
end

function weapons(dt, driver)
  self.gunTimer = self.gunTimer - dt
  self.scan = math.max(0, self.scan - dt)
  self.nova = math.min(1, self.nova + dt / track("nova").charge)
  if self.volleys < self.maxVolleys then
    self.volleyTimer = self.volleyTimer - dt
    if self.volleyTimer <= 0 then
      self.volleys = self.volleys + 1
      self.volleyTimer = self.volleys < self.maxVolleys and track("swarm").reload or 0
    end
  end

  local active = driver or self.test
  local at = active and aim() or world2({40, 0})
  local source = driver or entity.id()
  local dirs = {}
  for i, name in ipairs({"gun", "gun2"}) do
    local offset = self.cfg(name .. "Offset")
    local pivot = world2(offset)
    local d = world.distance(at, pivot)
    if vec2.mag(d) < 3 then d = {self.facing, 0} end
    dirs[i] = {pivot = pivot, dir = vec2.norm(d)}
    animator.resetTransformationGroup(name)
    animator.rotateTransformationGroup(name, math.atan(d[2], d[1] * self.facing) - self.tilt, offset)
  end
  if not active then return hideBeam() end

  if tapped("special2") then nextMain(driver) end
  local firing = held("primaryFire") and not self.holding
  if self.main == "lance" then
    lance(dt, source, dirs[1], firing)
  else
    self.heat = math.max(0, self.heat - track("lance").cool * dt)
    if firing and self.gunTimer <= 0 then _ENV["fire_" .. self.main](source, dirs, at) end
  end

  if tapped("altFire") and self.volleys > 0 then
    local t = track("swarm")
    self.volleys = self.volleys - 1
    if self.volleyTimer <= 0 then self.volleyTimer = t.reload end
    launchSwarm(at, t.count + t.countGrow * (self.level.swarm - 1))
  end
  self.queueTimer = self.queueTimer - dt
  if #self.queue > 0 and self.queueTimer <= 0 then
    self.queueTimer = 0.045
    fireMissile(source, table.remove(self.queue, 1), at)
  end

  if tapped("special3") and self.nova >= 1 then
    self.nova = 0
    local bow = world2(self.cfg("bowOffset"))
    shot("sfltorpedo", bow, source, vec2.norm(world.distance(at, bow)), {
      power = 0, blast = damageOf("nova"), pullRange = self.level.nova >= 3 and 62 or 44, twice = self.level.nova >= 5, aimPosition = at
    })
    animator.playSound("torpedo")
  end

  self.abilityWait = math.max(0, self.abilityWait - dt)
  if tapped("special1") and self.abilityWait <= 0 then useAbility(driver) end
end

function shot(kind, pos, source, dir, params)
  params.powerMultiplier = 1
  params.damageTeam = {type = "friendly", team = 0}
  return world.spawnProjectile(kind, pos, source, dir, false, params)
end

function nextMain(driver)
  local list = self.arms.mains
  local at = 1
  for i, n in ipairs(list) do if n == self.main then at = i end end
  for i = 1, #list do
    local n = list[(at + i - 1) % #list + 1]
    if self.level[n] > 0 then
      setMain(n)
      break
    end
  end
  animator.playSound("switch")
  if driver then world.sendEntityMessage(driver, "sfl_arms_main", self.main) end
end

function muzzle(g, length, side)
  return vec2.add(g.pivot, vec2.add(vec2.mul(g.dir, length), vec2.mul({-g.dir[2], g.dir[1]}, side or 0)))
end

function flash(i) animator.setAnimationState("flash" .. i, "fire", true) end

function fire_pulse(source, dirs)
  local t, level = track("pulse"), self.level.pulse
  self.gunTimer = t.cooldown
  self.gunSide = -self.gunSide
  local kind = level >= 5 and "sflpulse2" or "sflpulse"
  local sides = level >= 3 and {0.75 * self.gunSide, 0.25 * self.gunSide} or {0.5 * self.gunSide}
  for i, g in ipairs(dirs) do
    for _, side in ipairs(sides) do
      shot(kind, muzzle(g, 5, side), source, vec2.rotate(g.dir, sb.nrand(0.01, 0)), {power = damageOf("pulse") * (#sides > 1 and 0.62 or 1), speed = t.speed})
    end
    flash(i)
  end
  animator.playSound("pulse")
end

function fire_plasma(source, dirs)
  local t, level = track("plasma"), self.level.plasma
  self.gunTimer = t.cooldown
  self.gunSide = -self.gunSide
  for i, g in ipairs(dirs) do
    if level >= 5 or (i == 1) == (self.gunSide > 0) then
      shot("sflplasma", muzzle(g, 6), source, g.dir, {power = 0, blast = damageOf("plasma"), split = level >= 3, speed = t.speed})
      flash(i)
    end
  end
  animator.playSound("plasma")
  mcontroller.addMomentum(vec2.mul(dirs[1].dir, -40))
end

function fire_arc(source, _, at)
  local t, level = track("arc"), self.level.arc
  local from = world2(self.cfg("bowOffset"))
  local target = self.arcAt and world.entityExists(self.arcAt) and world.magnitude(world.entityPosition(self.arcAt), at) < 16 and self.arcAt
  if not target then
    for _, id in ipairs(enemies(at, 30)) do
      if world.magnitude(world.entityPosition(id), from) < t.range + 20 then target = id break end
    end
  end
  self.arcAt = target
  self.gunTimer = t.cooldown
  animator.playSound("arc")
  if not target then
    local d = world.distance(at, from)
    local to = vec2.add(from, vec2.mul(vec2.norm(d), math.min(t.range * 0.6, vec2.mag(d))))
    bolt(from, to, source)
    return
  end
  local hit, damage = {}, damageOf("arc")
  for _ = 1, 2 + level + (level >= 3 and 2 or 0) do
    hit[target] = true
    local to = nearPoint(target, from)
    bolt(from, to, source)
    shot("sflarchit", to, source, {1, 0}, {power = damage})
    if level >= 5 and math.random() < 0.06 then world.sendEntityMessage(target, "sfl_stun", 2.5) end
    damage = damage * 0.85
    from, target = to, nil
    for _, id in ipairs(enemies(to, t.jump)) do if not hit[id] then target = id break end end
    if not target then break end
  end
end

-- 大船的中心可能离得很远，闪电和光束打在它朝向我们的一侧。
function nearPoint(id, from)
  local at = world.entityPosition(id)
  local d = world.distance(at, from)
  local box = world.entityMetaBoundBox and world.entityMetaBoundBox(id)
  if not box or vec2.mag(d) < 1 then return at end
  local rx, ry = (box[3] - box[1]) * 0.32, (box[4] - box[2]) * 0.32
  local n = vec2.norm(d)
  local r = 1 / math.sqrt((n[1] / math.max(1, rx)) ^ 2 + (n[2] / math.max(1, ry)) ^ 2)
  return vec2.sub(vec2.add(from, d), vec2.mul(n, math.min(r, vec2.mag(d) * 0.8)))
end

function bolt(from, to, source)
  local d = world.distance(to, from)
  local length = math.max(4, math.floor(vec2.mag(d) / 2 + 0.5) * 2)
  local mid = vec2.add(from, vec2.mul(d, 0.5))
  shot("sflarc", mid, source, vec2.norm(d), {power = 0, processing = string.format("?scalenearest=%.4f;1", length / 32)})
end

function lance(dt, source, g, firing)
  local t, level = track("lance"), self.level.lance
  if self.heat >= 1 then self.overheat = true end
  if self.overheat or not firing then
    self.heat = math.max(0, self.heat - t.cool * dt)
    if self.heat <= 0.25 then self.overheat = false end
    return hideBeam()
  end
  self.heat = math.min(1, self.heat + t.heat * (level >= 3 and 0.7 or 1) * dt)
  local from = muzzle(g, 5.5)
  local far = vec2.add(from, vec2.mul(g.dir, t.range))
  local wall = world.lineTileCollisionPoint(from, far)
  local length = wall and world.magnitude(wall[1], from) or t.range
  local to = vec2.add(from, vec2.mul(g.dir, length))
  showBeam(length)
  self.beamTimer = self.beamTimer - dt
  if self.beamTimer > 0 then return end
  self.beamTimer = t.tick
  for _, id in ipairs(world.entityLineQuery(from, to, {includedTypes = {"monster"}})) do
    if world.entityDamageTeam(id).type == "enemy" then
      local along = util.clamp(vec2.dot(world.distance(nearPoint(id, from), from), g.dir), 0, length)
      local at = vec2.add(from, vec2.mul(g.dir, along))
      shot("sfllancehit", at, source, g.dir, {power = damageOf("lance")})
      if level >= 5 and math.random() < 0.2 then shot("sflplasmablast", at, source, {1, 0}, {power = damageOf("lance") * 1.5}) end
    end
  end
  if wall then shot("sfllancehit", to, source, g.dir, {power = 0}) end
end

local SEGMENT = 32

function showBeam(length)
  if not self.beam then
    self.beam = true
    animator.setAnimationState("beam", self.level.lance >= 3 and "wide" or "on")
    animator.playSound("lance", -1)
  end
  local full = math.floor(length / SEGMENT)
  for i = 1, 4 do animator.setPartTag("beam" .. i, "cut", i <= full and "" or "?multiply=ffffff00") end
  local rest = math.floor((length - full * SEGMENT) / 2) * 2
  animator.setPartTag("beamtip", "cut", rest > 0 and string.format("?crop=0;0;%d;40", rest * 8) or "?multiply=ffffff00")
  animator.resetTransformationGroup("beamtip")
  animator.translateTransformationGroup("beamtip", {full * SEGMENT + rest / 2, 0})
end

function hideBeam()
  if self.beam == false then return end
  self.beam = false
  animator.setAnimationState("beam", "off")
  animator.stopAllSounds("lance")
end

function enemies(pos, range)
  return util.filter(world.entityQuery(pos, range, {includedTypes = {"monster"}, order = "nearest"}), function(id)
    return world.entityDamageTeam(id).type == "enemy"
  end)
end

function launchSwarm(at, count)
  local near = enemies(at, 34)
  if #near == 0 then near = enemies(mcontroller.position(), 110) end
  for i = 1, count do table.insert(self.queue, near[(i - 1) % math.max(1, #near) + 1] or false) end
end

function fireMissile(source, target, at)
  self.missileSide = -(self.missileSide or 1)
  local side = self.missileSide
  local pos = world2({-6 + math.random() * 8, 4.5 * side})
  shot(self.level.swarm >= 5 and "sflswarm2" or "sflswarm", pos, source, vec2.norm({-self.facing * (0.3 + math.random() * 0.8), side}), {
    power = damageOf("swarm"), target = target or nil, aimPosition = at
  })
  animator.playSound("missile")
end

-- 三级以上的引擎冲刺时会撞伤敌舰。
function ram(driver)
  for _, id in ipairs(enemies(mcontroller.position(), 20)) do
    if not self.rammed[id] then
      self.rammed[id] = true
      shot("sflarchit", nearPoint(id, mcontroller.position()), driver or entity.id(), {1, 0}, {power = 650 * power("engine")})
    end
  end
end

function useAbility(driver)
  local c = self.copilot
  self.abilityWait = 30
  animator.playSound("ability")
  if c == "wrench" then
    self.hull = math.min(self.maxHull, self.hull + self.maxHull * 0.35)
  elseif c == "hawk" then
    self.shield = self.maxShield
    self.barrier = 5
  elseif c == "yiluo" then
    self.scan = 10
    for _, id in ipairs(enemies(mcontroller.position(), 150)) do world.sendEntityMessage(id, "sfl_mark", 10) end
  elseif c == "siya" then
    local big = nil
    for _, id in ipairs(enemies(mcontroller.position(), 150)) do
      if not big or (world.entityHealth(id) or {0})[1] > (world.entityHealth(big) or {0})[1] then big = id end
    end
    if big then world.sendEntityMessage(big, "sfl_board", 10) end
  elseif c == "yeduo" then
    launchSwarm(aim() or mcontroller.position(), 16)
  elseif c == "saimi" then
    world.setProperty("sfl_precog", world.time() + 8)
  end
  if driver then world.sendEntityMessage(driver, "sfl_ability", c) end
end

function defense(dt)
  self.shieldWait = math.max(0, self.shieldWait - dt)
  self.barrier = math.max(0, self.barrier - dt)
  self.holding = held("walk") and self.shield > self.maxShield * 0.03
  if self.holding then
    self.shield = math.max(0, self.shield - self.maxShield * 0.1 * dt)
    if animator.animationState("shield") ~= "hold" then animator.setAnimationState("shield", "hold") end
  elseif self.barrier > 0 then
    if animator.animationState("shield") ~= "hold" then animator.setAnimationState("shield", "hold") end
  else
    if animator.animationState("shield") == "hold" then animator.setAnimationState("shield", "off") end
    if self.shieldWait <= 0 then
      self.shield = math.min(self.maxShield, self.shield + track("shield").regen * power("shield") * dt)
    end
  end

  if self.level.shield >= 3 and self.holding then reflect() end
  if self.level.hull >= 3 and self.shieldWait <= 0 then self.hull = math.min(self.maxHull, self.hull + self.maxHull * 0.01 * dt) end

  if mcontroller.isColliding() then
    local speed = vec2.mag(self.lastVelocity or {0, 0})
    if speed > 32 and (self.bumpTimer or 0) <= 0 then
      self.bumpTimer = 0.8
      hurt((speed - 25) * 8)
    end
  end
  self.bumpTimer = math.max(0, (self.bumpTimer or 0) - dt)
  self.lastVelocity = mcontroller.velocity()

  local f = self.hull / self.maxHull
  animator.setParticleEmitterActive("smoke", f < 0.55)
  animator.setParticleEmitterActive("fire", f < 0.3)
  self.alarmTimer = self.alarmTimer - dt
  if f < 0.3 and self.alarmTimer <= 0 then
    self.alarmTimer = 2
    animator.playSound("alarm")
  end
  if self.flash then
    self.flash = self.flash - dt
    if self.flash <= 0 then
      self.flash = nil
      animator.setGlobalTag("hurt", "")
    end
  end
end

-- 举盾时把附近的敌方炮弹弹回去。
function reflect()
  for _, id in ipairs(world.entityQuery(mcontroller.position(), 30, {includedTypes = {"projectile"}})) do
    local team = world.entityDamageTeam(id)
    if team and team.type == "enemy" then world.sendEntityMessage(id, "sfl_reflect", self.driver or entity.id()) end
  end
end

function hurt(damage)
  if self.dead or self.locked or damage <= 0 then return end
  if self.dashTimer > 0 then return end
  self.shieldWait = self.cfg("shieldDelay")
  if self.barrier > 0 then
    animator.playSound("shieldhit")
    return
  end
  if self.shield > 0 then
    local taken = damage * (self.holding and 0.25 or 1)
    local absorbed = math.min(self.shield, taken)
    self.shield = self.shield - absorbed
    damage = taken - absorbed
    if not self.holding then animator.setAnimationState("shield", "hit", true) end
    animator.playSound(self.shield > 0 and "shieldhit" or "shieldbreak")
    if self.shield <= 0 and self.level.shield >= 5 then
      shot("sflnovablast", mcontroller.position(), entity.id(), {1, 0}, {power = self.maxShield * 1.0})
    end
  end
  if damage > 0 then
    self.hull = self.hull - damage
    if self.hull <= 0 and self.lastStand then
      self.lastStand = false
      self.hull = self.maxHull * 0.25
      self.barrier = 4
      animator.playSound("ability")
    end
    self.flash = 0.08
    animator.setGlobalTag("hurt", "?fade=ff5544=0.45")
    animator.playSound("hurt")
    if self.hull <= 0 then
      self.hull = 0
      self.dead = true
      self.deadTimer = 2.2
      self.boom = 0
      hideBeam()
      animator.setAnimationState("engine", "off")
      animator.setSoundVolume("engine", 0, 0)
      world.setProperty("sfl_frigate_lost", world.time())
    end
  end
end

function applyDamage(request)
  if self.dead then return {} end
  local before = self.hull + self.shield
  hurt(request.damage)
  return {{
    sourceEntityId = request.sourceEntityId, targetEntityId = entity.id(), position = mcontroller.position(),
    damageDealt = request.damage, healthLost = math.max(0, before - self.hull - self.shield), hitType = "Hit",
    damageSourceKind = request.damageSourceKind, targetMaterialKind = "robotic", killed = self.hull <= 0
  }}
end

function updateDead(dt)
  self.deadTimer = self.deadTimer - dt
  self.boom = self.boom - dt
  mcontroller.setVelocity(vec2.mul(mcontroller.velocity(), 0.96))
  if self.boom <= 0 then
    self.boom = 0.18
    local p = world2({math.random() * 44 - 22, math.random() * 10 - 5})
    world.spawnProjectile("sflboom", p, entity.id(), {0, 0}, false, {power = 0})
  end
  if self.hudTimer then
    self.hudTimer = self.hudTimer - dt
    if self.hudTimer <= 0 and self.driver then
      self.hudTimer = 0.1
      world.sendEntityMessage(self.driver, "sfl_hud", state())
    end
  end
  if self.deadTimer <= 0 then
    world.spawnProjectile("sflbigboom", mcontroller.position(), entity.id(), {0, 0}, false, {power = 0})
    vehicle.destroy()
  end
end

function uninit()
  if world.getProperty("sfl_frigate") == entity.id() then world.setProperty("sfl_frigate", nil) end
end
