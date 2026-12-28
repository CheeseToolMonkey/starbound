"""把两段样板的对白当成状态机走一遍：每个入口、每个选项都走到底，查标记在哪一页亮。不开游戏。"""
import json,sys
D=json.load(open("/home/user/story/out/StarforgedLegacy/scripts/sfl/dialogs.config"))
def ok(e,f): return all(q in f for q in e.get("flags",[])) and not any(q in f for q in e.get("no",[]))
def entry(k,f): return next((e["node"] for e in D[k]["entries"] if ok(e,f)),None)
def text(k,n): t=D[k]["nodes"][n]["text"]; t=t if isinstance(t,list) else [t]; return "".join(q[1] if isinstance(q,list) else q for q in t)
def walk(k,f):
    """返回所有走法：[(选项文字…), 结束时的标记, 走过的节点]"""
    out=[]
    def go(n,f,path,seen):
        f=set(f)|set(D[k]["nodes"][n].get("set",[])); O=[o for o in D[k]["nodes"][n].get("options",[]) if ok(o,f)]
        if not O:
            t=D[k]["nodes"][n].get("to")
            if t and t not in seen: go(t,f,path,seen+[t])
            else: out.append((path,f,seen))
            return
        for o in O:
            g=set(f)|set(o.get("set",[])); s=o.get("send") or []
            if len(s)==3 and isinstance(s[2],dict): g-=set(s[2].get("unflag",[]))
            t=o.get("to")
            if t is None: out.append((path+[o["text"]],g,seen))
            elif t not in seen: go(t,g,path+[o["text"]],seen+[t])
    n=entry(k,f)
    if n: go(n,f,[],[n])
    return out
if __name__=="__main__":
    bad=0
    def want(name,c):
        global bad; bad+=not c; print("ok  " if c else "BAD ",name)
    base={"bt_sat","bt_dark"}
    for f,n in((base,"no"),(base|{"bt_s_kettle"},"no2"),(base|{"bt_s_kettle","bt_v_card"},"no2"),(base|{"bt_s_kettle","bt_v_card","bt_button","bt_two"},"a"),(base|{"bt_button","bt_s_kettle"},"no")): want("公放键入口 %s"%n,entry("bt_mic",f)==n)
    full=base|{"bt_s_kettle","bt_v_card","bt_button","bt_two"}
    for m in(set(),{"bt_match"}):
        W=walk("bt_mic",full|m); A=[w for w in W if "bt_accuse" in w[1]]; ends={tuple(sorted(q for q in w[1] if q.startswith("bt_lost") or q=="bt_right")) for w in A}
        want("核对过=%s 四人都能点名"%bool(m),ends=={("bt_right",),("bt_lost_red",),("bt_lost_guild",),("bt_lost_church",)})
        want("  bt_accuse 只在最后一页亮",all(w[2][-1] in("r2","v1","g1","p1") for w in A))
        want("  再次确认的出现方式",all(("bt_right" in w[1]) or any(n in("cv","cg","cp") for n in w[2])==bool(m) for w in A))
    for k,n in(("bt_say_r","r1"),("bt_say_v","v1"),("bt_say_g","g1"),("bt_say_p","p1")): want("点名后中途关掉，再开接着读 %s"%n,entry("bt_mic",full|{k})==n)
    want("壶里看见手以后能取半扣","bt_button" in walk("bt_lever",base|{"bt_s_kettle"})[0][1]); want("没看壶时取不到",all("bt_button" not in w[1] for w in walk("bt_lever",base)))
    want("徒弟第四天：女儿不在就留下",entry("loaf_boy",{"lo_four"})=="stay" and entry("loaf_boy",{"lo_four","lo_girl"})=="four")
    want("师父送面包的那晚，徒弟不说自己去过",entry("loaf_boy",{"lo_boss","lo_sub"})=="wonsub" and entry("loaf_boy",{"lo_boss"})=="won" and entry("loaf_boy",{"lo_four","lo_sub"})=="stay")
    want("凳板铆在梯子上时面包师换台词",entry("loaf_baker",{"lo_loop","lo_rl"})=="againrl" and entry("loaf_baker",{"lo_loop"})=="again")
    want("答应抬担架会记到第二天",any("lo_vow" in w[1] for w in walk("loaf_girl",{"lo_basket"})))
    t=json.dumps(D["bt_mic"],ensure_ascii=False)+json.dumps(D["bt_card"],ensure_ascii=False)+json.dumps(D["bt_key"],ensure_ascii=False)
    want("旧说法已去掉",not any(q in t for q in("靠它认人","断电四秒","昨晚")))
    print("problems",bad); sys.exit(bad>0)
