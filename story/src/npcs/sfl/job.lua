-- 船民的日常：自言自语、手上的活计，还有邻居之间的几句闲聊。只在附近有玩家的时候才演。
local vanillaUpdate = update
local job

function sflRole() return job and job.key end

-- 轮到自己说话：面向对方，说一句，配一个表情。
function sflSpeak(text, emote, x)
  if not job then return false end
  self.sflBusy = 4
  if x then mcontroller.controlFace(x >= mcontroller.position()[1] and 1 or -1) end
  npc.say((text:gsub("<player>", "")))
  if emote and emote ~= "" then npc.emote(emote) end
  return true
end

function sflFree() return job ~= nil and (self.sflBusy or 0) <= 0 and self.sflTalk == nil end

local function startTalk()
  local talks = {}
  for _, id in ipairs(world.npcQuery(mcontroller.position(), 18, {withoutEntityId = entity.id()})) do
    local role = world.callScriptedEntity(id, "sflRole")
    if role and world.callScriptedEntity(id, "sflFree") then
      for _, t in ipairs(job.talks) do if t.partner == role then table.insert(talks, {id = id, lines = t.lines}) end end
    end
  end
  if #talks == 0 then return false end
  local t = talks[math.random(#talks)]
  self.sflTalk = {id = t.id, lines = t.lines, at = 1, wait = 0}
  return true
end

local function runTalk(dt)
  local t = self.sflTalk
  t.wait = t.wait - dt
  if t.wait > 0 then return end
  local line = t.lines[t.at]
  if not line or not world.entityExists(t.id) then self.sflTalk = nil return end
  local other = world.entityPosition(t.id)
  if world.magnitude(other, mcontroller.position()) > 24 then self.sflTalk = nil return end
  if line[1] == 0 then
    sflSpeak(line[2], line[3], other[1])
  else
    world.callScriptedEntity(t.id, "sflSpeak", line[2], line[3], mcontroller.position()[1])
  end
  self.sflBusy = 4
  t.at = t.at + 1
  t.wait = 2.2 + utf8.len(line[2]) * 0.09
end

function update(dt)
  vanillaUpdate(dt)
  if not job then
    job = config.getParameter("job")
    if not job then return end
    npc.setDisplayNametag(true)
    self.sflNext = 1.5 + math.random() * 7
  end
  self.sflBusy = math.max(0, (self.sflBusy or 0) - dt)
  if self.sflTalk then runTalk(dt) return end
  self.sflNext = self.sflNext - dt
  if self.sflNext > 0 or self.sflBusy > 0 then return end
  self.sflNext = 8 + math.random() * 12
  if #world.playerQuery(mcontroller.position(), 30) == 0 then return end
  local r = math.random()
  if r < 0.7 and startTalk() then return end
  if math.random() < 0.45 then
    npc.dance(job.acts[math.random(#job.acts)])
  else
    sflSpeak(job.lines[math.random(#job.lines)])
  end
end
