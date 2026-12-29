"""夜饭支线的两种结局：真的点对话框领东西，Esc 重开、重进、从头再来后再领，捷径来回走。python3 supper_ends.py path|line（path 拆爪，line 留线）"""
import sys
W=sys.argv[1]; sys.argv=["x","in"]; src=open("/home/user/tools/samples/supper.py",encoding="utf-8").read()
exec(src.split("for n in A:")[0])
P=lambda *a: print(*a,flush=True)
def quiet():
    x("key","Escape"); time.sleep(.4)
    if "TIMEOUT" in lua("return 1"): x("key","Escape"); time.sleep(.4)     # 没有窗口可关时会弹出暂停菜单
cnt=lambda i: int(lua("return tostring(player.hasCountOfItem('%s'))"%i).strip('"') or 0)
have=lambda: "饭盒 %d 热饭 %d 钱 %s"%(cnt("sflspmemo"),cnt("meatstew"),lua("return tostring(player.currency('money'))").strip('"'))
def pick(k,n,pages=1,pic=None):
    """翻完台词，点第 k 个选项（一共 n 个）"""
    for _ in range(pages*2-1): x("mousemove",760,480,"click",1); time.sleep(.45)
    time.sleep(.4); shot(pic) if pic else None
    y=12+(n-k)*13+4; x("mousemove",620,720-84-2*y,"click",1); time.sleep(.9)
def into():
    lua("player.warp('InstanceWorld:%s','beam') return 1"%"sflsupper")
    for _ in range(40):
        time.sleep(.5)
        if ":sflsupper:" in lua("return player.worldId()"): break
    time.sleep(3.5); lua("status.setPersistentEffects('t',{{stat='invulnerable',amount=1}}) return 1")
def leave():
    lua("player.warp('OwnShip','beam') return 1")
    for _ in range(40):
        time.sleep(.5)
        if "ShipWorld" in lua("return player.worldId()"): break
    time.sleep(2)
base=["sp_stick","sp_sent","sp_hatch","sp_read","sp_open"]
into(); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_supper') return 1"); time.sleep(1.5); quiet(); lua("camera.setPixelRatio(2) return 1")
fresh(*base); send("{unflag={'sp_memo'}}"); time.sleep(.6); P("start",have(),sp())
if W=="path":
    use("sp_up"); P("捷径未开时按夜市梯子 ->",where_()); go(284,106,1.5); go(310,106,2)
    for c in("spclawl","spclawr"):
        for k in range(10):
            if c not in mon(): break
            go(322 if c[-1]=="l" else 358,106,.2)
            if wait(c,"sfl_claw","down"): hurt(c,400); time.sleep(1.2)
else:
    go(284,106,1.5); go(310,106,2); use("sp_slot"); time.sleep(.6); pick(1,2,1,"e_slot"); time.sleep(1.6); P("挂上工牌",ask("spclawl","sfl_claw"),"sp_busy" in sp(),mon()); shot("e_hook"); go(345,106,.3)
    for _ in range(9):
        if "sp_free" in sp(): break
        hurt("sppin",400); time.sleep(.5)
    P(mon())
time.sleep(3); P("结局",sp()); go(388,106,1.5); use("sp_tong"); shot("e_tong0_"+W); pick(1,1,4 if W=="path" else 3,"e_tong_"+W); P("谈过",[f for f in sp() if f in("sp_met","sp_short")])
if W=="path":
    go(394,106,1); shot("e_down"); use("sp_down",1.6); P("旧隔舱→夜市",where_()); shot("e_up"); use("sp_up",1.6); P("夜市→旧隔舱",where_())
# 回夜市
if W=="path": quiet()
go(388,106,1); use("sp_tong"); pick(1,2,1); time.sleep(3); P("回夜市",where_(),where("sp_tong"),"sp_next" in sp())
lua("local r=0 return 1")
if W=="line": go(60,122,1.2); shot("m_before_line")
for k in range(2):
    for d_ in("sp_alu","sp_window"): lua("world.sendEntityMessage(player.id(),'sfl_dialog','%s') return 1"%d_); time.sleep(.9); quiet()
P("只打开就按 Esc 两轮",have())
if W=="line": use("sp_window"); pick(1,2,1,"e_win1"); time.sleep(1.2); shot("m_after_line"); P("取饭",have(),"sp_meal" in sp()); use("sp_window"); time.sleep(1.5); shot("e_win2"); quiet(); P("再取",have())
else: use("sp_window"); time.sleep(1.5); shot("e_win_path"); quiet(); P("拆爪窗口",have())
go(96,122,.8); use("sp_alu"); pick(1,1,2,"e_sign"); time.sleep(1); P("签收",have(),[f for f in sp() if f in("sp_end","sp_memo")]); use("sp_alu"); time.sleep(1.5); quiet(); P("再找阿鹭",have())
go(110,122,.8); use("sp_tong"); time.sleep(2); shot("e_tongend_"+W); quiet(); go(100,122,.6); lua("camera.setPixelRatio(2) return 1"); time.sleep(.5); shot("m_back_"+W)
leave(); into(); P("重进",where_(),where("sp_tong"),sp()); [ (use(d_),time.sleep(1.2),pick(1,1,1)) for d_ in("sp_alu","sp_window")]; quiet(); P("重进后再领",have())
lua("camera.setPixelRatio(3) return 1"); go(60,122,1); shot("m_window_re_"+W)
if W=="path": go(141,122,1); shot("m_ladder_market"); use("sp_up",1.8); P("重进后走捷径",where_()); shot("m_ladder_bay"); use("sp_down",1.6); P("回来",where_())
P("任务",lua("return tostring(player.hasCompletedQuest('sfl2_supper'))")); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_supper') return 1"); time.sleep(3); quiet(); P("再接一次任务",have())
fresh(*base,"sp_free","sp_"+W,"sp_met","sp_next"); go(96,122,.8); use("sp_alu"); pick(1,1,2,"e_sign2"); time.sleep(.8); P("从头再来后签收",have())
