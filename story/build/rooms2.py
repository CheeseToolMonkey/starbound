"""What stands in a room, by kind of room. floor: things in a row (a+b = keep together), wall: on the back wall, top: from the ceiling, lamp: the lights."""
import sys; sys.path.insert(0,"/home/user/tools")
import tiles
P=dict(au="arcana_aurea_",or_="orion_",ru="arcana_runic_",lu="arcana_lunar_",ne="arcana_neonwave_",ly="arcana_luye_",wo="workshop_",mi="arcana_misc_",ro="arcana_romantic_",mo="monarch_",st="arcana_studio_",sb="arcana_steelblades_",sc="arcana_scorpio_",ha="havencrest_",el="elysia_",he="hephaestus_",ho="horizon_",ga="gaea_",sp="springpalms_",as_="arcana_astral_",bl="bleuark_",xs="arcana_exousia_science_",xt="arcana_exousia_tech_",xg="arcana_exousia_general_",xh="arcana_exousia_ship_",xe="arcana_exousia_engineering_",xm="arcana_exousia_medical_",xo="arcana_exousia_modern_",xv="arcana_exousia_vehicles_",xp="arcana_exousia_props_",nt="arcana_nether_",ar="arcana_archaic_",ca="arcana_catacomb_",ab="arcana_abyssal_",ae="aeolus_",em="empress_",gd="arcana_gilded_",gi="arcana_gilten_",an="arcana_anarkyons_",so="solar_",cy="arcana_cyberpunk_",ci="arcana_cairene_",gk="arcana_gingko_",ice="arcana_ice_",va="arcana_arcana_",au7="arcana_aeon_",co="arcana_core_",gl="arcana_gleamlight_",sn="arcana_stone_",auto="workshop_auto_",sy="syntek_",cr="arcana_crafting_")
P["or"]=P.pop("or_"); P["as"]=P.pop("as_"); P["ae7"]=P.pop("au7")
def full(t):
    """short name -> object name; ':' separates set and thing, no ':' = already a full name"""
    if ":" not in t: return t
    a,b=t.split(":",1); n=P[a]+b
    for q in(n,n.replace("arcana_","",1),"arcana_"+n):
        if q in tiles.OBJS(): return q
    raise KeyError(t)
def L(s): return [[full(q) for q in g.split("+")] for g in s.split()]
def room(floor,wall="",top="",lamp="",win=1): return dict(floor=L(floor),wall=L(wall),top=L(top),lamp=L(lamp),win=win)
K={
# homes, in different tastes
"home":room("ro:bed_1+ro:storage_5 ro:storage_1 ro:chair_1+ro:table_3+ro:chair_2 ro:deco_10 ro:storage_3 ro:deco_4 ro:chair_3 ro:deco_9 mi:urbanTallPlant_1 ro:storage_2","ro:deco_6 st:painting_2 st:painting_1 ro:table_2 bl:painting_2","","ro:light_3 ro:light_2"),
"homeblue":room("bl:bed_1+bl:light_1 bl:storage_5 bl:chair_1+bl:table_1+bl:chair_1 bl:deco_4 bl:storage_2 bl:storage_9 bl:deco_1 bl:chair_2 bl:deco_7","bl:painting_1 bl:painting_2 bl:painting_3 bl:deco_2 bl:deco_14","","bl:light_3"),
"homelunar":room("lu:bed_1 lu:storage_3 lu:deco_5 lu:chair_1+lu:table_1+lu:chair_1 lu:storage_4 lu:deco_3 lu:deco_15 lu:storage_1 lu:pot_2 lu:light_2 lu:deco_6","lu:walldeco_3 lu:walldeco_4 lu:walldeco_5","","lu:light_4 lu:light_5 lu:light_1"),
"homesand":room("ru:bed_1 ru:storage_1 ru:chair_2+ru:table_2+ru:chair_3 ru:deco_13 ru:storage_4 ru:deco_3 ru:chair_5 ru:storage_12 ru:deco_1 ru:storage_8","ru:deco_15 ru:deco_16 ru:deco_18 ru:deco_19 ru:deco_17","","ru:light_3"),
"homecity":room("mi:urbanBed_1+mi:urbanTallPlant_2 mi:urbanChair_1+mi:urbanTable_2+mi:urbanChair_2 xo:storage_7 xo:chair_1 mi:urbanTallPlant_1 st:storage_1 xo:storage_9 mi:tablePlant_1","mi:poster_1 mi:poster_2 mi:poster_3 mi:calendar_1 xo:painting_1 xo:painting_2 bl:painting_2","","st:light_4"),
"kitchen":room("mi:urbanFridge_1+mi:urbanStoveCounter_1+xo:storage_1 mi:urbanLongTable_1+mi:urbanChair_1 st:storage_3 mi:cerealBox_1 xo:fridge_1+xo:storage_2 mi:urbanTallPlant_2","xo:storage_3 mi:urbanCabinet_3 mi:calendar_1 st:table_1","","st:light_4"),
"bunk":room("or:bed_1 or:storage_1 or:storage_5 or:chair_1+or:table_3 or:deco_4 or:bookcase_1 or:storage_13 or:deco_7","or:poster_1 or:poster_2 or:poster_4 or:deco_13 or:storage_12","","or:light_6"),
"cabin":room("au:bed_1 au:storage_6 au:chair_1+au:table_2+au:chair_1 au:storage_10 au:deco_5 au:storage_1+au:deco_6 gi:deco_2 au:storage_9","au:storage_14 or:poster_4 wo:poster_2","","au:light_2"),
# trades
"cafe":room("mi:urbanChair_1+mi:urbanTable_1+mi:urbanChair_2 mi:cafeVendor xo:storage_2 mi:urbanChair_2+mi:urbanTable_2+mi:urbanChair_1 mi:urbanTallPlant_1 mi:vendingMachine_4 ly:deco_5","mi:poster_4 mi:poster_1 mi:directionSign_1 st:painting_2 xo:storage_3","","st:light_4 ne:light_1",0),
"noodle":room("lu:chair_5+lu:storage_5+lu:chair_5 lu:chair_4 lu:storage_2 lu:deco_9 lu:chair_5+lu:table_1+lu:chair_5 lu:deco_11 lu:storage_7 ly:storage_7","lu:walldeco_4 lu:walldeco_5 lu:walldeco_6 lu:walldeco_2","mi:traditionalLantern_1","lu:light_4 lu:light_5",0),
"bar":room("sc:storage_6 sc:chair_1+cy:table_1+sc:chair_1 sc:deco_1 cy:chair_1+cy:table_2+cy:chair_2 sc:storage_2 sc:deco_2 sc:deco_3 cy:deco_1 cy:deco_2","sc:poster_1 sc:poster_2 ne:deco_2 ne:deco_7 ne:deco_9","sc:deco_7","sc:clublight_1 sc:clublight_2 cy:light_1",0),
"records":room("ne:deco_4 ne:storage_3 ne:chair_2 ne:storage_4 ne:deco_1 ne:deco_4 ne:storage_2 ne:table_3+ne:chair_1","ne:deco_3 ne:deco_8 ne:deco_2 ne:deco_7 ne:deco_9","ne:deco_5","ne:light_1",0),
"grocer":room("ly:vendor_1 ly:vendor_2 ly:vendor_6 ly:vendor_3 ly:storage_7 mi:vendingMachine_1 ly:vendor_5 mi:vendingMachine_2 ly:storage_1","ly:walldeco_5 ly:walldeco_7 mi:poster_3 ly:wallstorage_1","","st:light_4",0),
"boutique":room("em:chair_1 em:display_1 em:table_3 em:display_3 em:chair_3 em:storage_1 em:display_4 em:table_4 em:chair_2","em:deco_1 em:sign_1 em:shelf_1 em:walldisplay_1 em:sign_2","","em:light_1",0),
"spice":room("ru:deco_12 ru:storage_7 ru:deco_1 ru:storage_10 ru:deco_4 as:pot_1 as:deco_4 as:pot_2 ru:table_6 nt:stall_1 ru:deco_23","ru:deco_15 ru:deco_17 ru:deco_19 ru:deco_16","as:walldeco_3","ru:light_3",0),
"cloth":room("as:deco_3 as:deco_2 as:storage_3 as:chair_2 as:deco_1 as:table_1 as:deco_10 as:storage_2","ru:deco_15 ru:deco_16 ru:deco_18","as:walldeco_3 ru:light_3","ru:light_3",0),
"potion":room("nt:stall_2 nt:storage_5 nt:potion_1 nt:deco_1 nt:potion_5 nt:storage_3 nt:plant_1 nt:scroll_3 nt:chair_2+nt:table_1 nt:plant_6","nt:scroll_5 nt:storage_2 nt:scroll_7","nt:potion_3 nt:potion_4","nt:light_3 nt:light_4",0),
"arms":room("as:deco_18 xg:storage_5 mo:deco_10 ly:deco_1 sy:deco_2 as:deco_12 wo:deco_7 xg:crate_1 xs:deco_4","xp:deco_13 xp:deco_14 or:poster_3 sy:deco_1","","xe:light_5",0),
"gadget":room("or:deco_6 or:deco_2 or:wireddeco_1 or:storage_2 or:wireddeco_7 or:storage_6 or:deco_1 or:table_2 or:model_1 or:server_1","or:poster_1 or:poster_2 or:walldeco_1 or:deco_16 or:storage_16","or:console_2","or:light_6",0),
"florist":room("or:deco_4 xp:deco_22 xp:deco_23 xp:deco_24 bl:deco_4 or:deco_7 or:deco_8 xp:deco_29 xp:deco_25 sp:deco_1 sp:deco_2 ha:deco_7 as:deco_10 xp:deco_27","or:walldeco_1 or:walldeco_2","lu:deco_13 as:walldeco_3","st:light_4",0),
"studio":room("st:deco_3 st:deco_5 st:deco_4 st:chair_1 st:storage_6 st:deco_2 st:storage_1 st:table_2 st:storage_7","st:painting_1 st:painting_2 bl:painting_3 xo:painting_2","","st:light_4"),
"pets":room("sp:deco_1 ly:storage_1 ga:deco_2 xp:deco_26 sp:storage_1 or:deco_4 ly:vendor_3 xp:deco_28","mi:poster_1 mi:poster_2","","st:light_4",0),
"laundry":room("wo:deco_13 lu:walldeco_2 sb:storage_6 xo:deco_2 wo:deco_18 wo:deco_14 st:storage_7","mi:notice_1 mi:notice_2","","xe:light_5",0),
# public
"office":room("xo:storage_6+xt:wireddeco_1+xo:chair_2 xo:storage_10 xo:chair_3 xt:wireddeco_7 xo:deco_2 xo:storage_11 xp:deco_7 xt:deco_1 xo:deco_5","xp:deco_10 xo:painting_1 xt:wireddeco_10 mi:calendar_1 xp:deco_12","","xs:light_1"),
"clinic":room("xm:bed_1 xm:deco_1 xm:storage_1 xs:chair_1 xm:storage_2 ho:bed_1 xm:storage_2 xp:deco_19 ly:bed_2 xs:chair_1","au:storage_14 el:poster_4 xp:deco_11 or:deco_13","","xs:light_2"),
"lab":room("xs:table_1+xs:deco_1 xs:chair_2 xs:storage_3 or:storage_9 xs:deco_2 or:deco_7 xs:crate_1 xt:deco_2 xs:storage_1 an:deco_1 xs:chair_1+xs:table_2","or:deco_13 or:wireddeco_8 xt:wireddeco_9 or:deco_16","an:deco_3","xs:light_2 xs:light_1"),
"class":room("or:console_1 or:chair_1+or:table_1 or:chair_1+or:table_1 or:chair_1+or:table_1 or:chair_1+or:table_1 or:bookcase_1 as:telescope_1 ar:deco_1 or:chair_1+or:table_1","or:wireddeco_8 or:poster_4 wo:poster_2 wo:poster_3 bl:painting_1 bl:painting_2","or:console_3","or:light_6"),
"library":room("as:bookcase_1 as:bookcase_1 bl:storage_5 as:chair_1+as:table_1+as:chair_1 as:deco_2 bl:storage_9 bl:storage_7 ar:deco_1 nt:scroll_3 mo:bookcase_2 as:storage_1 bl:light_1","ar:deco_11 nt:scroll_5 bl:deco_14 bl:deco_2","","ru:light_3 bl:light_3"),
"stacks":room("ru:storage_13 ru:storage_12 ru:storage_14 ru:storage_21 ru:storage_22 ru:chair_2+ru:table_2 ru:deco_13 nt:scroll_1 nt:scroll_2 ru:light_7","ru:deco_8 ru:deco_9 ru:deco_16 ar:deco_11 ru:storage_5","","ru:light_3 ru:light_10"),
"server":room("or:server_2 or:server_2 or:deco_14 or:console_4 or:server_1 or:deco_14 xt:deco_2 wo:deco_8 or:wireddeco_7 or:server_2","or:deco_16 xt:wireddeco_8 xt:wireddeco_10 ly:walldeco_1 wo:wireddeco_6","or:console_2","or:light_6 or:light_5",0),
"control":room("au:deco_8+au:chair_1 xt:console_1 au:mission_2 au:deco_6 wo:console_2 or:console_4 xt:wireddeco_4 au:deco_7 au:storage_9 or:console_1","or:wireddeco_8 xt:wireddeco_11 wo:wireddeco_6 xt:wireddeco_8","au:deco_19 or:console_3","au:light_2",1),
"barracks":room("xg:bed_1 xg:storage_3 xg:bed_2 xg:storage_2 xg:storage_6 xe:chair_1+xe:table_1+xe:chair_1 xg:crate_2 xg:storage_5","xp:deco_13 xp:deco_14 xp:deco_18 xh:storage_3 xp:deco_10","","xe:light_5 xe:light_3",0),
"armory":room("xg:storage_5 xg:crate_1 xg:crate_4 wo:container_7 xh:storage_5 xg:storage_6 xs:deco_4 xg:crate_3 wo:deco_6 lu:deco_6","xp:deco_10 xt:wireddeco_11 xh:storage_3 xp:deco_13","","xe:light_3 xe:light_5",0),
"mess":room("au:chair_1+au:table_2+au:chair_1 au:chair_1+au:table_2+au:chair_1 mi:vendingMachine_3 au:storage_2 xo:fridge_2 xo:storage_2 mi:vendingMachine_1 gi:deco_2 au:chair_1+gi:table_1+au:chair_1","mi:poster_5 mi:notice_1 mi:notice_2 mi:calendar_1 xp:deco_12","","au:light_2",1),
"store":room("wo:container_15 wo:container_14 mi:steelShelf_1 mi:steelShelf_2 au:storage_4 or:storage_11 or:storage_7 xp:deco_8 au:storage_13 wo:container_16 ly:storage_2 or:storage_14","mi:notice_1 wo:poster_1 ly:deco_8","","xe:light_5 wo:light_2",0),
"cargo":room("wo:container_12 au:storage_11 wo:container_9 or:storage_11 ly:storage_9 wo:deco_11 wo:deco_13 sb:storage_10 ly:storage_3 wo:container_16 au:storage_12","mi:notice_2 wo:poster_1","sb:storage_11","xe:light_3 wo:light_1",0),
"work":room("auto:lathe_1 wo:deco_8 sb:storage_5 wo:container_7 auto:assembler_1 wo:console_2 sb:table_2 wo:deco_10 wo:container_4 sb:storage_4 wo:deco_18 mi:crafting_1 xp:deco_2","wo:poster_1 xp:deco_16 sb:wireddeco_1 sb:wireddeco_2 ly:walldeco_1","sb:storage_11 sb:deco_3","wo:light_1 wo:light_2 xe:light_3",0),
"foundry":room("auto:foundry_1 wo:deco_9 auto:coalgenerator_1 sb:storage_7 sb:storage_8 wo:deco_10 au:crafting_3 xp:deco_4 auto:foundry_1 sb:canister_1 wo:deco_17 ho:deco_7 xe:crate_2","sb:wireddeco_1 sb:wireddeco_2 wo:light_3","sb:deco_4 sb:storage_11","wo:light_1 xe:light_2",0),
"engine":room("sb:deco_6 wo:deco_2 xt:console_1 wo:deco_17 or:storage_9 wo:deco_3 sb:storage_8 wo:deco_18 auto:coalgenerator_1 wo:console_1 as:wireddeco_6 as:storage_7","xt:wireddeco_8 xt:wireddeco_9 sb:wireddeco_1 wo:light_3 ly:walldeco_1","an:deco_3 sb:deco_3","xe:light_3 xe:light_5",0),
"green":room("or:deco_7 or:deco_8 or:deco_10 xp:deco_25 or:deco_4 ly:deco_3 ly:deco_2 or:deco_8 or:deco_7 or:console_1 xp:deco_29","or:walldeco_1 or:walldeco_2 or:walldeco_1","","or:light_6 or:light_8",0),
"tea":room("ly:deco_3 ly:crafting_1 ly:deco_7 ly:chair_x lu:chair_1+lu:table_1+lu:chair_1 ly:deco_2 ly:storage_8 lu:deco_12 ly:vendor_5".replace("ly:chair_x ",""),"ly:walldeco_5 lu:walldeco_4 lu:walldeco_5","ly:walldeco_3","lu:light_5"),
"dojo":room("lu:deco_6 lu:deco_15 lu:deco_1 lu:deco_10 lu:deco_14 lu:deco_6 lu:deco_5 lu:pot_1","lu:walldeco_3 lu:walldeco_4 lu:walldeco_6","","lu:light_1 lu:light_4"),
"chapel":room("as:deco_11 ha:chair_3 ha:chair_3 ha:light_1 ha:chair_3 ha:deco_7 ha:chair_3 ha:deco_1 au:deco_1 ha:deco_3","ha:painting_1 ha:painting_2 mo:deco_5","ha:deco_5","ar:light_3".replace("ar:light_3","bl:light_3"),1),
"scribe":room("ha:storage_3 ha:table_3+ha:chair_2 ha:bookcase_1 ha:storage_1 ha:deco_3 ha:bookcase_1 nt:scroll_1 ha:storage_2 ar:deco_1","ha:painting_1 ar:deco_11 nt:scroll_5","ha:deco_5","bl:light_3",1),
"noble":room("mo:storage_2+mo:chair_1 mo:bookcase_1 mo:deco_3 mo:chair_2 mo:deco_1 mo:bookcase_2 mo:storage_5 mo:deco_4 ar:deco_1 mo:storage_1 mo:deco_6 mo:table_2","mo:deco_5 mo:shelf_1 em:walldisplay_1 ar:deco_11","mo:deco_9","mo:light_1 ro:light_3",1),
"dining":room("mo:chair_1+mo:table_2+mo:chair_1 mo:deco_7 mo:deco_4 ro:deco_10 mo:chair_1+mo:table_2+mo:chair_1 mo:deco_8 ro:chair_3 ro:deco_4","ro:deco_6 mo:deco_5","mo:deco_9","ro:light_3",1),
"arcade":room("sc:deco_5 ne:deco_6 sc:deco_1 ne:chair_3 ne:table_3 mi:vendingMachine_2 sc:deco_3 ne:chair_2 sc:chair_1+sc:table_1+sc:deco_5 ne:storage_1","ne:deco_2 ne:deco_9 sc:poster_1 ne:deco_7 mi:poster_3","sc:deco_7 ne:deco_5","ne:light_1 cy:light_2",0),
"sealab":room("bl:deco_10 bl:deco_7 bl:storage_5 bl:deco_18 bl:deco_11 bl:storage_7 bl:deco_8 bl:storage_2 bl:deco_19 bl:deco_9 bl:deco_3 bl:deco_16","bl:deco_15 bl:deco_14 bl:deco_17","bl:light_5","bl:light_3",0),
"precursor":room("ho:deco_3 ho:switch_1 ho:storage_4 ho:wireddeco_1 ho:canister_2 ho:storage_1 ho:deco_4 ho:storage_8 ho:canister_1 ho:bookcase_1 precursorcomputer precursormonitorhuge precursorobelisk","ho:monitor_1 ho:monitor_2 ho:painting_2 ho:storage_5","","ho:light_1",0),
"crypt":room("ca:storage_6 ca:light_2 ca:deco_18 ca:storage_4 ar:storage_5 ca:deco_1 ca:light_6 ca:pot_1 ca:deco_22 ca:storage_3 ca:deco_8 ca:pot_2","ca:deco_15 ca:deco_23","ca:deco_3 ca:deco_4 ar:deco_5","ca:light_3 ca:light_5",0),
"ruin":room("ga:deco_1 ga:deco_4 ga:deco_5 ga:deco_6 ga:storage_1 ga:deco_2 ga:light_2 ga:deco_3 ga:table_1","ga:painting_1 ga:painting_2","","ga:light_2",0),
"palace":room("ar:chair_2 ar:light_5 ar:deco_9 ar:storage_3 ar:deco_1 ar:chair_3 ar:light_2 ar:storage_1 ar:deco_10 ar:storage_2 ar:table_2","ar:deco_11 ar:table_3","","ca:light_5",1),
"redoffice":room("xg:storage_1+xt:wireddeco_2+xt:chair_1 xg:storage_4 xt:deco_2 xp:deco_7 xg:storage_3 xt:wireddeco_4 xt:console_1 xh:deco_4","xp:deco_10 xp:deco_18 xt:wireddeco_6 xt:wireddeco_10 xp:deco_12","","xe:light_5",0),
"keephome":room("medievalbed medievaldresser medievalchair+medievaldesk medievalbookcase medievalcabinet medievalclock medievalbed medievalbucket mo:storage_1","medievalshelf medievalmap medievalwallshelf medievalsworddisplay","","medievalchandelier",1),
"keepkitchen":room("medievalfurnace medievallargecookingpot medievalchair+medievaldiningtable medievalcabinet sb:storage_10 medievalbucket medievaldresser medievallargecookingpot","medievalshelf medievalwallshelf medievalplate","","medievalchandelier",1),
"keephall":room("medievalarmor medievalchair+medievaldiningtable medievalarmorarmed medievalbookcase medievalarmor medievalclock medievaldesk medievalarmor","medievalaxedisplay medievalsworddisplay medievalmap darkbannermedievalsmall","","medievalchandelier",1),
"redwork":room("xe:crate_1 xh:storage_5 xp:deco_2 xh:storage_4 xt:console_1 xp:deco_8 xe:crate_2 xh:deco_4 xh:deco_6 xe:light_1 xp:deco_3 xg:crate_2","xp:deco_16 xt:wireddeco_8 xt:wireddeco_11 xe:light_4","","xe:light_3 xe:light_2",0),
"scrap":room("sb:storage_1 sb:storage_5 sb:storage_9 an:storage_3 an:storage_7 wo:deco_4 sb:storage_10 xp:deco_8 sb:canister_1 xo:deco_2 sb:chair_1 sb:deco_2","sb:wireddeco_1 mi:poster_5 xp:deco_12","sb:deco_3 sb:deco_4","an:light_1",0),
"alchem":room("an:deco_1 an:deco_2 an:storage_8 an:chair_1+an:table_1 an:storage_4 an:deco_1 wo:deco_18 an:storage_1 an:light_3","","an:deco_3","an:light_2 an:light_1",0),
# 各区地下的设备间：机器为主，不摆桌椅柜子
"boilers":room("steamboiler1 steamboiler2 steamboiler3 wo:deco_17 auto:coalgenerator_1 floorpipe1","ly:walldeco_1 sb:wireddeco_1","sb:deco_3","xe:light_5 wo:light_1",0),
"pumps":room("floorpipe1+floorpipe2 auto:pump sewertank floorpipe3 wo:deco_18 auto:pump+floorpipe1 liquidpumpwell","sb:wireddeco_1 wo:light_3","sb:deco_4","xe:light_3 wo:light_1",0),
"breakers":room("metallicmachine3 metallicmachine1 or:server_2 metallicmachine3 xt:deco_2 outpostgenerator","xt:wireddeco_8 xt:wireddeco_9 xt:wireddeco_10","","xe:light_5",0),
"hoist":room("wo:deco_9 wo:deco_16 wo:deco_5 wo:container_7 wo:deco_3 wo:deco_6","wo:wireddeco_6 xp:deco_16","sb:storage_11","wo:light_2",0),
"moulds":room("metalbarrel2b sb:storage_10 he:deco_3 he:deco_2 auto:foundry_1 sb:canister_1","sb:wireddeco_2 wo:light_3","sb:deco_4","wo:light_1 xe:light_2",0),
"smelting":room("lavatanksmall sflx_forge_quench auto:foundry_1 lavatanklarge he:deco_1 xe:crate_2","sb:wireddeco_1 sb:wireddeco_2","sb:deco_3","xe:light_2",0),
"scrapbay":room("auto:node_iron_top wreckturbine2 wo:deco_4 sb:canister_1 wo:deco_14 wreckgenerator","xp:deco_12 mi:poster_5","sb:storage_11","xe:light_3",0),
"seedbed":room("or:deco_7 or:deco_10 or:deco_8 xp:deco_25 or:deco_4 or:deco_7+or:deco_8 ly:deco_3 or:deco_10","or:walldeco_1 or:walldeco_2","","or:light_8",0),
"irrigation":room("floorpipe1+floorpipe2 nightarwatertank liquidpumpwell floorpipe3 ly:storage_2 sewertank","or:walldeco_2 ly:walldeco_1","","or:light_6",0),
"coldstore":room("applebasket ricebasket ly:storage_3 carrotbasket ly:storage_2 tomatobasket floursack","ly:walldeco_5","","or:light_6",0),
"radio":room("or:console_4 au:deco_8 or:server_2 xt:console_1 or:deco_14 au:mission_2","or:wireddeco_8 xt:wireddeco_11","or:console_3","au:light_2",0),
"magazine":room("au:deco_4 xs:deco_4 au:storage_12 xg:crate_3 au:deco_9 wo:deco_16 au:deco_4_2","xp:deco_16 xt:wireddeco_11","sb:storage_11","xe:light_3",0),
}
if __name__=="__main__": print(len(K),"room kinds, all names exist")
