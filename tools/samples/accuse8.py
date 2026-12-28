"""用真鼠标点对白：进天平站，走到公放键，点名，看广播什么时候开始"""
import sys; sys.path.insert(0,"/home/user/tools"); mode=sys.argv[1]; sys.argv=["x","3"]
from scalestest import *
import dialogsim as ds
D=ds.D
def talk(k,uid,plan):
    """打开对白，按选项文字点；返回每一步之后 bt_accuse 和广播事件的状态"""
    f={a for a,v in flags().items() if v}; node=ds.entry(k,f); use(uid,1.2); i=0
    for step in range(12):
        n=D[k]["nodes"][node]; pages=n["text"] if isinstance(n["text"],list) else [n["text"]]
        for p in range(len(pages)): x("mousemove",640,400,"click",1); time.sleep(.35); (x("mousemove",640,400,"click",1),time.sleep(.35)) if p<len(pages)-1 else None
        f={a for a,v in flags().items() if v}; O=[o for o in n.get("options",[]) if ds.ok(o,f)]
        shot("ui_%s_%d"%(mode,step)); j=next(q for q,o in enumerate(O) if plan[i] in o["text"]); i+=1
        y=12+(len(O)-1-j)*13+5; print("   ",node,"->",O[j]["text"],"| bt_accuse",bool(flags().get("bt_accuse")),"voice","voice" in state()["fired"],flush=True)
        cx,cy=ORG; x("mousemove",cx+200*S,cy-y*S,"click",1); time.sleep(.6)
        node=O[j].get("to")
        if not node: break
    time.sleep(2.6); print("    end | bt_accuse",bool(flags().get("bt_accuse")),"voice","voice" in state()["fired"])
S=2; ORG=(220,636)
PL=dict(right=("罗莎","按下公放键","苹果","话筒"),vm=("维尔嘉","仍要指认","按下公放键","护航队"))
if mode=="vm": setf("bt_match"); time.sleep(.5)
go(236,42,1.5); talk("bt_mic","bt_mic",PL[mode]); shot("ui_%s_end"%mode); print(sorted(a for a,v in flags().items() if v and a.startswith(("bt_say","bt_lost","bt_right","bt_acc")))); time.sleep(4); shot("ui_%s_voice"%mode)
