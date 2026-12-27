-- 剧情人物：站在原地、看向玩家、可以对话，也能按剧情跟随玩家或走到指定位置。
function init()
  local uid = config.getParameter("uid")
  if uid and not world.findUniqueEntity(uid):result() then npc.setUniqueId(uid) end
  npc.setInteractive(config.getParameter("dialogId") ~= nil)
  npc.setDamageTeam({type = "ghostly", team = 0})
  npc.setDisplayNametag(true)
  self.home = mcontroller.position()
  self.mode = config.getParameter("mode", "stand")
  self.stuck = 0
  self.look = 0
  self.wander = 0
  if config.getParameter("item") then npc.setItemSlot("primary", config.getParameter("item")) end
  message.setHandler("sfl_mode", function(_, _, mode, arg) self.mode = mode self.goal = arg end)
  message.setHandler("sfl_dialogId", function(_, _, id) self.dialogId = id npc.setInteractive(true) end)
  message.setHandler("sfl_poke", function(_, _, id) interact({sourceId = id}) end)
  message.setHandler("sfl_say", function(_, _, text) npc.say(text) end)
  message.setHandler("sfl_vanish", function() self.gone = true end)
end

function shouldDie() return self.gone == true end

function interact(args)
  local id = self.dialogId or config.getParameter("dialogId")
  if id then
    self.look = 4
    npc.emote("happy")
    world.sendEntityMessage(args.sourceId, "sfl_dialog", id, entity.id())
  end
end

function nearestPlayer(range)
  return world.playerQuery(mcontroller.position(), range, {order = "nearest"})[1]
end

function walkTo(target, stop, run)
  local d = world.distance(target, mcontroller.position())
  if math.abs(d[1]) <= stop then
    self.stuck = 0
    return true
  end
  local dir = d[1] > 0 and 1 or -1
  mcontroller.controlMove(dir, run)
  mcontroller.controlFace(dir)
  if mcontroller.onGround() then
    self.stuck = math.abs(mcontroller.xVelocity()) < 1 and self.stuck + script.updateDt() or 0
    if self.stuck > 0.15 or (d[2] > 3 and math.abs(d[1]) < 8) then mcontroller.controlJump() self.hold = 0.35 end
    if d[2] < -3 and math.abs(d[1]) < 6 then mcontroller.controlDown() end
  elseif (self.hold or 0) > 0 then
    self.hold = self.hold - script.updateDt()
    mcontroller.controlHoldJump()
  end
  return false
end

function update(dt)
  local pid = nearestPlayer(self.mode == "follow" and 200 or 14)
  local ppos = pid and world.entityPosition(pid)
  if self.mode == "follow" and ppos then
    if world.magnitude(ppos, mcontroller.position()) > 45 then
      mcontroller.setPosition(ppos)
      mcontroller.setVelocity({0, 0})
    end
    walkTo(ppos, 5, true)
  elseif self.mode == "goto" and self.goal then
    if walkTo(self.goal, 1.5, true) then self.mode = "stand" self.home = mcontroller.position() end
  elseif self.mode == "wander" then
    self.wander = self.wander - dt
    if self.wander <= 0 then
      self.wander = 3 + math.random() * 6
      self.goalX = self.home[1] + (math.random() * 2 - 1) * config.getParameter("wanderRange", 8)
      self.idle = math.random() < 0.5
    end
    if not self.idle and self.goalX and not ppos then walkTo({self.goalX, self.home[2]}, 1, false) end
  end
  self.look = math.max(0, self.look - dt)
  if ppos and mcontroller.onGround() and self.mode ~= "goto" then
    local d = world.distance(ppos, mcontroller.position())
    if math.abs(d[1]) < 14 and math.abs(d[1]) > 1 then mcontroller.controlFace(d[1] > 0 and 1 or -1) end
  end
end

function damage() end
function die() end
function uninit() end
