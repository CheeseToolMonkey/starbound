"""Full-window story pictures with a caption: the ash vision, one opening per chapter, the four endings."""
import illus
from pix import *
W,H,CAP=480,270,58
CH={   # chapter: world it opens in, title, captions
 "c1":("sflhuie","第一章　灰垩",["一颗被挖空了一半的星球，白沙底下埋着一口井。","赤环的挖掘机从地平线那边开过来，比你见过的任何一栋房子都高。"]),
 "c2":("sfldeck","第二章　沉睡的方舟",["晨星号最深的一层。四十年没有人下来过。","冷冻舱里的人还在睡，水晶已经长进了墙。有个东西一直在替他们守夜。"]),
 "c3":("sflsea","第三章　潮下档案馆",["三座玻璃穹顶扣在海底，灯火从来不灭。","在鲛人的传说里，最下面那一层，是用来放“不能写下来的书”的。"]),
 "c4":("sfljungle","第四章　千年狩猎",["树冠遮住了整片天空。这里的规矩只有一条：不要成为晚餐。","可是最近，丛林里来了一位很讲究的客人。"]),
 "c5":("sflking","第五章　第一千零一个王国",["每天早上，国王都会醒来，敲钟，出征，战死。","然后是第二天早上。没有人问过，是谁在天上牵着线。"]),
 "c6":("sflmount","第六章　断翼圣山",["神殿建在云的上面，一级台阶一个誓言。","他们把信寄给神，寄了几百年。直到有一天，神回信了。"]),
 "c7":("sflape","第七章　大猿的影子",["每一块屏幕上都是同一张微笑的脸。","他从来不眨眼。街上的人也学会了不眨眼。"]),
 "c8":("sflbalance","第八章　四王之会",["四位国王，一架天平。谁坐哪一边，吵了整整三天。","你们的船从托盘底下飞过去，小得像一粒砝码。"]),
 "c9":("sflfoundry","第九章　铸星工坊",["一座会心跳的工厂。每跳一下，就有一艘战舰下水。","扳手说，它听得出来：这颗心跳得很累。"]),
 "c10":("sfltomb","第十章　环墓",["六座墓碑，碑文写的都是还没有发生的事。","表盘在黑暗里转动。站在表盘前面的人，影子比你先到。"]),
 "c11":("sflanchor","第十一章　万舰之夜",["一万艘船挡住了星星。天喉星门像一只慢慢睁开的眼睛。","三座锚塔，三次机会。这一次没有以后再说。"]),
 "c12":("sflcity","终章　终律",["一艘月亮那么大的船，里面有一座城市。","灯全亮着，一个人也没有。它在等你，已经等了很久很久。"])}
END={"end_dark":("熄灭",["星门塌下去的时候，所有的忆砂同时变成了普通的沙子。","没有人知道明天会发生什么了。大家站在那里，看了很久。"]),
 "end_home":("归乡",["一万艘船排成五列，从门里穿过去，整整齐齐，像放学。","最后一艘船在门口停了一下，闪了三次灯。"]),
 "end_crown":("接管",["战争停了。你说停，就停了。","椅子很合适，合适得好像从一开始就是为你做的。"]),
 "end_name":("昭雪",["它一盏一盏地关灯，每关一盏，就念一个名字。念了三天三夜，全宇宙都在听。","最后它念了自己的名字。然后说，晚安。"])}
AFTER="名单上的人一个不少，都回来了。晨星号换了一条新的航线。\n往前看，天正在亮。"
def opening(world):
    """scene events that show the chapter picture on the first arrival, before anybody speaks"""
    k=next((k for k,v in CH.items() if v[0]==world),None)
    return (k and "v_"+k,[{"id":"pic","when":{"no":["v_"+k,"see_"+world]},"act":[{"delay":.8,"fade":k}]}] if k else [])
def run(out,dump):
    P=illus.save(out); f=Pix(W,H+CAP); f.box(0,0,W,H+CAP,"night",c=0,bevel=2); im=f.im().crop((0,0,W,H+CAP)); f=Pix(W,CAP); f.box(1,0,W-3,CAP-2,"night",c=5,bevel=2,base=2); f.line([(8,3),(W-9,3)],"gold",4); [f.gem([(x-4,CAP/2),(x,CAP/2-6),(x+4,CAP/2),(x,CAP/2+6)],"gold",rim="gold") for x in(12,W-13)]; im.paste(f.im().crop((0,0,W,CAP)),(0,H)); im.save(out+P+"frame.png")
    def pane(flag,pages): return {"gui":{"panefeature":{"type":"panefeature","anchor":"center","offset":[0,0],"positionLocked":True},"background":{"type":"background","fileHeader":"","fileBody":P+"frame.png","fileFooter":""},"canvas":{"type":"canvas","rect":[0,0,W,H+CAP],"zlevel":2,"captureMouseEvents":True,"captureKeyboardEvents":True}},"canvasClickCallbacks":{"canvas":"click"},"canvasKeyCallbacks":{"canvas":"key"},"dismissable":True,"scripts":["/interface/sfl/vision.lua"],"scriptDelta":1,"scriptWidgetCallbacks":[],"vision":{"flag":flag,"caption":CAP,"pages":pages}}
    pg=lambda img,text,title=None: {"image":P+img+".png","text":text,**({"title":title} if title else {})}
    V={"ash":pane("c1_vision",[pg("ark","沙子尝起来像旧书页。然后，你不在灰垩了。"),pg("ark","晨星号在燃烧。火是蓝色的，从船头烧到船尾，安静得像一场雪。"),pg("bridge","你站在舰桥上。有人倒在那扇窗前面。你知道那是谁，但是沙子把名字漏掉了。"),pg("hand","十二口钟围成一圈，亮着十一口。一个女人背对着你，抬起了手。"),pg("hand","你听见自己在喊：“别按下去！”\n她回过头。她在哭。"),{"text":"然后第三声钟响了，而你第一次想起来：\n这不是预言。这是回忆。"}])}
    for k,(w,t,L) in CH.items(): V[k]=pane("v_"+k,[pg(k,x,t) for x in L])
    for k,(t,L) in END.items(): V[k]=pane("v_"+k,[pg(k,x,t) for x in L]+[pg("dawn",AFTER,"《铸星遗战》")])
    import scales; V.update(scales.panes(out))
    dump(V,out,"/interface/sfl/vision.config")
