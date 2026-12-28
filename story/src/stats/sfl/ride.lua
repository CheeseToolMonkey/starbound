require "/scripts/vec2.lua"

-- 乘吊篮的人：篮子走的时候抓住绳子，跟着一起走。引擎自带的“站在移动平台上”对载具不可靠，走几帧就把人漏下去。
function init()
  self.basket = effect.sourceEntity()
end

function update(dt)
  if not (self.basket and world.entityExists(self.basket)) then return effect.expire() end
  local at = world.entityPosition(self.basket)
  if not self.side then
    self.side = math.max(-2.4, math.min(2.4, world.distance(mcontroller.position(), at)[1]))
  end
  mcontroller.setPosition(vec2.add(at, {self.side, 2.5}))
  mcontroller.setVelocity({0, 0})
end
