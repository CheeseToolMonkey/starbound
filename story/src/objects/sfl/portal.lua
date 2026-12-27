-- 晨星号城区传送门：打开选站界面。
function init()
  local uid = config.getParameter("uniqueId")
  if uid and not object.uniqueId() then object.setUniqueId(uid) end
  object.setInteractive(true)
end

function onInteraction(args)
  if animator.hasSound("use") then animator.playSound("use") end
  local cfg = root.assetJson("/interface/sfl/portal.config")
  cfg.here = (config.getParameter("sfl") or {}).portal
  return {"ScriptPane", cfg}
end

function update(dt) end
