-- 店员：守在柜台边，不走开。有人走近就招呼一声，按 E 打开自己店的货单。
local shop, hello, greeted

function update(dt)
  if not shop then
    shop = config.getParameter("shop")
    hello = config.getParameter("hello")
    greeted = {}
    npc.setDisplayNametag(true)
    npc.setInteractive(true)
  end
  mcontroller.controlModifiers({movementSuppressed = true})
  local here = mcontroller.position()
  local near = world.entityQuery(here, 14, {includedTypes = {"player"}, order = "nearest"})
  local id = near[1]
  if not id then greeted = {} return end
  local at = world.entityPosition(id)
  mcontroller.controlFace(world.distance(at, here)[1] >= 0 and 1 or -1)
  if not greeted[id] and world.magnitude(at, here) < 9 then
    greeted[id] = true
    npc.say(hello)
  end
end

function interact(args)
  return {"OpenMerchantInterface", root.assetJson(config.getParameter("shop"))}
end
