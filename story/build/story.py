"""Quests and dialogue for batch 1."""
import json
def quest(out,dump,id,title,text,done,who,stages,money,rewards=(),nxt=None,mission=None,**k):
    por=lambda w:{"portrait":[{"image":"/interface/sfl/portraits/%s.png"%w[0]}],"title":w[1]}
    dump({"id":id,"mainQuest":True,"title":title,"prerequisites":[],"text":text,"completionText":done,"moneyRange":[money,money],"rewards":[list(map(list,rewards))] if rewards else [],"canBeAbandoned":False,"updateDelta":10,"showInLog":True,
      "script":"/quests/sfl/quest.lua","scriptConfig":{"portraits":{"questStarted":por(who),"questComplete":por(who),"objective":por(who)},"stages":stages,**({"mission":mission} if mission else {}),**({"next":nxt} if nxt else {}),**k}},out,"/quests/sfl/%s.questtemplate"%id)
def st(text,flag,uid=None,radio=None,**k): return {"text":text,"flag":flag,**({"uid":uid} if uid else {}),**({"radio":radio} if radio else {}),**k}
def quests(out,dump):
    q=lambda *a,**k:quest(out,dump,*a,**k)
    # ids of version 0.1: they close themselves, the new quests pick the progress up from the story flags
    for i in("p1","p2","p3","c1","c2","c3","c4","c5"): dump({"id":"sfl_"+i,"title":"旧版剧情（已并入新版）","prerequisites":[],"text":"这一段已经重做，请看新的任务。","completionText":"","moneyRange":[0,0],"rewards":[],"canBeAbandoned":True,"showInLog":False,"showAcceptDialog":False,"showCompleteDialog":False,"showFailDialog":False,"updateDelta":30,"script":"/quests/sfl/old.lua"},out,"/quests/sfl/sfl_%s.questtemplate"%i)
    W=("wrench","扳手"); H=("hawk","雷恩·霍克"); U=("static","无法识别的信号"); C=("colonel","罗莎·简"); X=("sande","涸泉"); Y=("yiluo","伊洛")
    q("sfl2_p1","来自明天的信号","飞船收到一段求救信号，发自一片没有登记的残骸带。^orange;说话的声音是你自己的。^reset;\n\n信号上的日期，是三年以后。","电子人坐了起来，灯一盏一盏亮回去。它看着你，像看着一个迟到了很久的熟人。",U,
      [st("使用飞船上的 ^orange;S.A.I.L.^reset;，传送到 ^orange;残骸 K-17^reset;","p_enter",computer=True),st("穿过断裂的船体，找到 ^orange;反应堆大厅^reset;","p_engine","k17_socket"),st("在大厅上层走廊找到 ^orange;备用电池^reset;","p_cell","k17_cell"),st("把电池装进 ^orange;修理架^reset;","p_wrench","k17_socket")],300,nxt="sfl2_p2",mission="sfl_k17",opening=True)
    q("sfl2_p2","黑匣子","扳手说，这艘船是三年后沉的，沉船的原因记在^orange;舰桥的黑匣子^reset;里。它还说，来找黑匣子的不会只有我们。","赤环的突击队长倒下了。黑匣子还在你手里，它轻轻响着，像一颗不肯停的心。",W,
      [st("去舰桥取出 ^orange;黑匣子^reset;","p_box","k17_box"),st("杀出重围，前往 ^orange;机库^reset;，击败赤环突击队长","p_boss","k17_launch")],500,nxt="sfl2_p3")
    q("sfl2_p3","破船也能飞","机库里停着一艘报废的护卫舰。扳手认为它可以飞，也认为“可以飞”和“飞得起来”是两件事。\n\n点火要分三段。每一段都会把赤环引过来。","晨星号的船坞比你见过的大多数城市都大。你的破船停在角落里，冒着烟，像一只得意的老狗。",W,
      [st("守住 ^orange;机库^reset;，等扳手完成三段点火","p_hold","k17_launch"),st("启动 ^orange;护卫舰^reset;","p_launch","k17_launch"),st("驾驶护卫舰，冲出残骸带","p_belt",via=["k17_launch"]),st("乘传送门到晨星号的 ^orange;舰桥^reset;，与舰长 ^orange;雷恩·霍克^reset; 交谈","p_done","sfl_hawk",via=["k17_launch"])],800,rewards=[("sflcommunicator",1)],nxt="sfl2_c1",startFlag="p_repair")
def chapter1(out,dump,nxt=None):
    q=lambda *a,**k:quest(out,dump,*a,**k); H=("hawk","雷恩·霍克"); C=("colonel","罗莎·简"); X=("sande","涸泉"); Y=("yiluo","伊洛")
    q("sfl2_c1","白沙之战 · 轨道","《群星志》：“灰垩没有海，所以那里的人用沙子来想象海。”\n\n赤环在沙漠星球^orange;灰垩^reset;挖出了第三口钟。同盟第三团明早空降，他们需要有人在前面开路。","四艘空降船拖着火光落进白色的海里。通讯频道里有人在数数，数到四的时候停了一下，然后笑了。",H,
      [st("到晨星号的 ^orange;档案馆^reset; 找伊洛，查看星图","c1_brief","ms_table"),st("在晨星号的 ^orange;船坞^reset; 控制台选择副驾驶，出发","c1_orbit","ms_launch"),st("在 ^orange;灰垩^reset; 着陆","c1_land",via=["ms_launch"])],900,nxt="sfl2_c2")
    q("sfl2_c2","白沙之战 · 没有云的地方","六百人出发，四百一十二人落地。沙海中间住着^orange;砂民^reset;，他们知道通往地底的路。","涸泉把三根手指按在沙子上，又把沙子按在你的手心。她说，这样井就认识你了。",C,
      [st("向团长 ^orange;罗莎·简^reset; 报到","c1_report","sfl_colonel",via=["ms_launch"]),st("向东穿过 ^orange;沙海^reset;","c1_cross","huie_stele",via=["ms_launch"]),st("找到 ^orange;砂民营地^reset;","c1_camp","sfl_sande",via=["ms_launch"]),st("与记井人 ^orange;涸泉^reset; 交谈","c1_sande","sfl_sande",via=["ms_launch"])],700,nxt="sfl2_c3")
    q("sfl2_c3","白沙之战 · 犁","石门前是赤环的炮兵阵地。大炮打不坏，但是有一样东西比大炮更重，而且它朝有动静的地方走。","大炮不响了。沙海安静下来，安静得有点不好意思。",X,
      [st("敲响西边的 ^orange;敲沙桩^reset;","c1_thump1","huie_thump1",via=["ms_launch"]),st("敲响中间的 ^orange;敲沙桩^reset;","c1_thump2","huie_thump2",via=["ms_launch"]),st("敲响东边的 ^orange;敲沙桩^reset;","c1_thump3","huie_thump3",via=["ms_launch"]),st("躲开^orange;“犁”^reset;，看着它碾过炮兵阵地","c1_lure",via=["ms_launch"])],800,nxt="sfl2_c4")
    q("sfl2_c4","白沙之战 · 井底的钟","《群星志》：“他们走的时候没有锁门，只在门上写了一个请字。”\n\n潜入先驱者的井，抢在赤环之前找到第三口钟。","你跑出升降井的时候天正在黑。身后的地底传来很轻的一声，不是钟响，更像是钟在清嗓子。",Y,
      [st("从石门进入 ^orange;先驱者的井^reset;","c1_dig","huie_dig",via=["ms_launch"]),st("读出三块 ^orange;石碑^reset;","c1_steles",uids=[["c1_stele1","dig_stele1"],["c1_stele2","dig_stele2"],["c1_stele3","dig_stele3"]],via=["huie_dig"]),st("在钟室里活下来","c1_guard","dig_urn",via=["dig_gate","huie_dig","ms_launch"]),st("取走 ^orange;忆砂^reset;","c1_urn","dig_urn",via=["dig_gate","huie_dig","ms_launch"]),st("乘升降井撤到 ^orange;前线^reset;","c1_front","dig_exit",via=["huie_dig","ms_launch"],hidden=True)],1000,nxt="sfl2_c5")
    q("sfl2_c5","白沙之战 · 一夜","天黑以后，赤环会全线压上来，还有一台叫“破门者”的步行机。战壕只挖了一半。\n\n^orange;挖深一点。^reset;","你站在晨星号的舷窗前，袖口里还有一粒白沙。你没有把它拍掉。",C,
      [st("到前线指挥所见 ^orange;罗莎·简^reset;","c1_brief2","sfl_colonel",via=["dig_exit","huie_dig","ms_launch"]),st("加固战壕，准备好后拉下 ^orange;战备板^reset;","c1_ready","front_ready",via=["dig_exit","huie_dig","ms_launch"]),st("守住一夜，击毁 ^orange;“破门者”^reset;","c1_walker",via=["ms_launch"]),st("……","c1_vision"),st("回到 ^orange;晨星号^reset;，把看见的告诉 ^orange;霍克^reset;","c1_done","sfl_hawk")],2000,rewards=[("sflurnkeepsake",1)],nxt=nxt)
