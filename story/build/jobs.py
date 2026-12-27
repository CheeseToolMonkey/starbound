"""Who lives and works in each district: five trades of its own with clothes, a habit, lines, and short talks between two trades."""
S7=["human","hylotl","avian","apex","novakid","floran","glitch"]
# district: [(key, tag, species, {slot:(item,colour)}, habit (dances, how often), lines)]
J=dict(
engine=[
 ("watch","反应堆值夜人",["human","apex","glitch"],{"head":("mininghathead",0),"chest":("foundrychest",0),"legs":("foundrylegs",0)},["flipswitch","pressbutton"],["第七座堆今天多跳了一下。我在日志里写的是“心情好”。","仪表上的灰是故意留的。擦得太干净，它会以为要换班了。","夜班第四十年。白班什么样，我是听别人说的。","你听，咚，咚，咚。停在哪一声中间，你就往哪边跑。"]),
 ("priest","堆前司祭",["glitch","avian"],{"head":("plainhoodhead",6),"chest":("monkchest",4),"legs":("monklegs",4)},["mourn","warmhands"],["愿你的压力稳定，愿你的温度适中。","引擎不需要祈祷。需要祈祷的是我们，它只是愿意听。","今天的经文是冷却阀操作手册，第十二页。","有人来问我，神在不在船上。我说，听，咚。"]),
 ("stoker","冷却工",["human","floran","hylotl"],{"head":("gasmaskhead",0),"chest":("jumpsuitchest",7),"legs":("jumpsuitlegs",7)},["steer","armswingdance"],["冷却液是蓝的，所以泄漏的时候特别好看。快跑。","面罩里全是薄荷味。我已经忘了别的味道了。","管子七百公里长。我负责最后那三米。","烫伤药在左边柜子，烫伤的人在右边。"]),
 ("apprentice","学徒",["human","novakid","apex"],{"head":("safetyhelmethead",2),"chest":("tshirtchest",4),"legs":("jeans2legs",0)},["wave","panic"],["师父让我去找一桶“蒸汽备件”。我找了三天了。","我今天只按错了一个按钮！比昨天少一个。","他们说我爬管道最快。因为别人都太胖了。","等我满师，就能有自己的扳手。现在这把是借猫的。"]),
 ("inspector","安全检查员",["apex","human"],{"head":("industrialcrewhead",0),"chest":("smartchest",1),"legs":("smartpants",1)},["typing","postmail"],["一共四百二十一处隐患。我给每一处都起了名字，方便沟通。","规定：反应堆十米内禁止使用“应该没事吧”。","这根管子上贴的是胶布。胶布上贴的是合格证。","我上报了三年，上个月终于批了：同意继续担心。"])],
dock=[
 ("crane","吊车司机",["human","apex"],{"head":("safetyhelmethead",0),"chest":("jumpsuitchest",3),"legs":("jumpsuitlegs",3)},["steer","flipswitch"],["三号吊车不听我的，它只听它自己的。","从上面看，你们都挺小的。看久了就觉得挺可爱。","我吊过最重的东西是一座教堂。最轻的，是一封没人收的信。","别站在钩子底下。钩子没有恶意，可它也没有眼睛。"]),
 ("pilot","待命飞行员",S7,{"head":("pilothead",0),"chest":("pilotchest",0),"legs":("pilotlegs",0),"back":("pilotback",0)},["posedance","drink"],["出去十二艘，回来十二艘。这种日子一年有两次，今天算一次。","我给船起名叫“差一点”。每次都差一点，每次都没事。","你飞得不错。就是降落的声音像有人在摔碗柜。","头盔里那张照片？那是我妈。她飞得比我好。"]),
 ("hull","补船工",["glitch","human","floran"],{"head":("weldershelmethead",0),"chest":("minerchest",0),"legs":("craftsmenlegs",3)},["punch","crouchcollect"],["你的船左边是我补的，右边是我徒弟补的。漏的那边是右边。","焊缝就像字迹，一看就知道是谁写的，写的时候有没有哭。","洞是圆的，补丁是方的。四个角叫作“余地”。","有的弹孔我不补，留着。船也要有一点故事。"]),
 ("quarter","补给官",["apex","hylotl"],{"head":("captainshead",1),"chest":("apexofficerjacket",2),"legs":("apexofficerpants",2)},["typing","sell"],["弹药四百箱，绷带两百箱，抱怨无数。","辣酱不在补给单上。别问我那三吨是怎么来的。","签这里，这里，还有这里。这张是我女儿的作业，也签一下吧。","你领走的每一样东西我都记着，包括上次那支笔。"]),
 ("deckhand","系缆工",["human","novakid"],{"head":("bandithat2",0),"chest":("shirtchest",2),"legs":("jeans1legs",0)},["wave","armswingdance"],["第十五号泊位空着。我每天给它系一次缆，系在空气上。","船进港的时候，先鼓掌，再接缆。顺序反了会夹手。","真空里没有风，可是旗子得动。所以我在旗子后面装了个风扇。","这根缆绳比我大二十岁，脾气也比我好。"])],
forge=[
 ("smith","掌锤师傅",["glitch","human"],{"head":("foundrygoggleshead",0),"chest":("foundryguardchest",0),"legs":("foundrylegs",0)},["punch"],["先敲三下，不为什么，打个招呼。","铁红了就要打，人红了就要歇。很多人弄反。","我这双手能摸出零点一毫米。摸不出盐放多了。","这一锤叫“谅解”。上一锤叫“不”。"]),
 ("pourer","浇铸工",["apex","floran"],{"head":("weldershelmethead",0),"chest":("minerchest",1),"legs":("apextier1pants",3)},["warmhands","steer"],["铁水往下掉的时候别说话。它会被吓得歪一下。","嘶……不是花，可是也会开。每天开十五次。","有一次浇出来一个人的形状。我们给它戴了顶帽子，放在门口。","温度一千五百三十八。今天有点凉。"]),
 ("scrapper","拆船人",["human","novakid"],{"head":("bandithat1",0),"chest":("toughchest",0),"legs":("toughlegs",0)},["crouchcollect","punch"],["拆开一艘敌舰，里面也有饭盒，也有全家福。我都放在那边的架子上。","从船里拆出来的钟，都停在同一分钟。","这块装甲挨过我们的炮。明天它就替我们挨别人的炮。","值钱的是铜。舍不得的是门牌。"]),
 ("bellmaker","造钟人",["hylotl","glitch"],{"head":("wighead",0),"chest":("craftsmenchest",1),"legs":("craftsmenlegs",1)},["mourn","punch"],["第四十一口。声音像锅。第四十二口也许会像碗，那就是进步。","钟是倒着长大的，先有声音，才有铁。","先驱者的钟我听过一次。回来以后，我把自己的全熔了。","你敲一下试试。……嗯。锅。"]),
 ("runner","送水娃",["human","apex","avian"],{"head":("phrygiancaphead",1),"chest":("peasantchest",2),"legs":("peasantlegs",2)},["wave","drink"],["水！水！谁要水！别倒在铁上！","我一天跑四十趟，跑得比铁水还快。","师傅们不说谢谢，他们把杯子放得很轻，就是谢谢。","长大了我要当掌锤的。或者当水。"])],
homes=[
 ("granny","楼长奶奶",["human","hylotl"],{"head":("floppyhathead",2),"chest":("dress1chest",3),"legs":("dress1legs",3)},["wave","comfort"],["鞋擦干净再上楼。真空都进不来，泥怎么进来的？","三楼吵架了，四楼在听，五楼在记。","孩子，吃了没有？没吃上去吃，吃了也上去吃。","这栋楼我管了三十年，一次都没有掉下去。"]),
 ("tailor","改衣裁缝",["human","hylotl"],{"head":("berethead",1),"chest":("smartchest",3),"legs":("smartpants",3)},["crouchcollect","sell"],["军服改婚纱，两天。婚纱改绷带，十分钟。","袖子短了不是衣服的错，是你长大了。","我会在每件衣服里面缝一个很小的结。回来的人，都有这个结。","这颗扣子是原装的，地球货。你轻一点。"]),
 ("kid","楼道飞贼",["human","apex","floran","avian"],{"head":("herocaphead",0),"chest":("tshirtchest",2),"legs":("jeans3legs",0)},["panic","armswingdance"],["我是星际海盗！把你的饼干交出来！","你见过真的天空吗？是不是跟天花板一样，但是忘了装灯？","我们在走廊尽头藏了一颗星星。其实是灯泡。别告诉他们。","长大以后我要当舰长，第一道命令是不许睡午觉。"]),
 ("poet","失眠的房客",["novakid","human"],{"head":("fedorahead",3),"chest":("hoodiechest",4),"legs":("jeans2legs",0)},["mourn","typing"],["楼上每晚十一点拖椅子。昨天他没有拖，我更睡不着了。","我在写一首关于窗户的诗。写到第三十年了。","全船三十万人，凌晨三点还亮着灯的有四百一十二扇。我数过。","安静不是没有声音，是所有的声音你都认识。"]),
 ("baker","早餐铺老板",["human","glitch"],{"head":("chefhead",0),"chest":("chefchest",0),"legs":("cheflegs",0)},["sell","drink"],["包子四点出笼，四点零一分卖完。那一分钟是给手慢的人留的。","面粉是农业舱的，馅是秘密，蒸汽是引擎圣堂的。","先付钱再闻，闻也要钱。骗你的，闻吧。","每天多做一笼，给没回来的人。晚上也没回来的话，就给猫。"])],
market=[
 ("barker","叫卖人",["novakid","floran","human"],{"head":("bandithat1",3),"chest":("merchantchest",0),"legs":("merchantlegs",0)},["sell","wave"],["买一送一！买的那个是真的！","走过路过，别把手放在口袋外面！","今天八折，明天九折，昨天是免费的，你怎么没来？","这位客人一看就识货！识货的人，要贵一点。"]),
 ("fortune","算命的",["hylotl","avian"],{"head":("fancyhead",1),"chest":("wizardchest",2),"legs":("wizardlegs",2)},["mourn","pressbutton"],["你今天会遇到一个戴帽子的人。……看，那边就有一个。","领航员看的是明天。我看的是你想听什么。","这张牌叫“沙”。它不说好坏，它只说“你已经知道了”。","算命十像素。改命的话，去隔壁武器店。"]),
 ("fence","穿风衣的人",["human","apex"],{"head":("fedorahead",0),"chest":("neochest",0),"legs":("smartpants",0)},["typing","drink"],["我什么都没有卖。你什么都没有看见。一共三百。","这枚零件来自一艘不存在的船。所以没有保修。","想下棋吗？你会赢的。你总会赢的。","你身后没有人。我只是喜欢看别人回头。"]),
 ("dancer","霓虹舞者",["novakid","human","floran"],{"head":("venetianmaskhead",0),"chest":("summerchest",3),"legs":("summerpants",3)},["wiggledance","hylotldance","posedance","armswingdance"],["音乐停了也别停，停了就会听见你在想什么。","这一步叫“小心台阶”。上一步也是。","想学？先忘记你有两条腿，再忘记你有人在看。","我跳的不是舞，是电费。"]),
 ("noodle","面摊伙计",["floran","human"],{"head":("reedhead",0),"chest":("chefchest",2),"legs":("cheflegs",2)},["sell","crouchcollect"],["大碗小碗一个价，区别是我盛的时候高不高兴。","老板说汤底的秘方是耐心。我看见他放的是另外的东西。","别问这是什么肉。问了，它也会想知道你是什么肉。","辣度一到九。九号上次把一个客人送回了家，字面意义上的。"])],
races=[
 ("teamaster","鲛人茶师",["hylotl"],{"head":("reedhead",2),"chest":("kimonochest",2),"legs":("kimonolegs",2)},["hylotldance","drink"],["茶凉了可以再热。话凉了，就要另外泡。","这条街很吵。可是把所有声音放在一起听，像海。","叶族邻居又把我的盆景吃了。他说很有礼貌的味道。"]),
 ("hunter","叶族猎手",["floran"],{"head":("ethnichead",0),"chest":("floranhunterchest",3),"legs":("floranhunterlegs",3)},["punch","crouchcollect"],["嘶！船上没有猎物。嘶牙说可以猎打折的菜。","弗洛拉跟鲛人学喝茶。弗洛拉把杯子也吃了。","夜里听见铁在呼吸。睡得很香。"]),
 ("knightg","电子人骑士",["glitch"],{"head":("knighthead",0),"chest":("glitchtier4chest",1),"legs":("glitchtier4pants",1)},["posedance","punch"],["自豪地：此桥由吾看守。困惑地：没有人要抢桥。","感激地：邻居送来了机油蛋糕。","担忧地：吾的城堡在电梯里卡住了三天。"]),
 ("scholar","翼族抄经人",["avian"],{"head":("aviantier1head",0),"chest":("aviancommonershirt",4),"legs":("aviancommonerlegs",4)},["mourn","postmail"],["我把经文抄了一百遍。第一百零一遍，我改了一个字，没有人发现。","在地面上走路的翼族叫断翼。在船上走路的翼族，叫邻居。","天空就在外面，只隔着一层玻璃，还有一点点勇气。"]),
 ("clerk","猿族前书记员",["apex"],{"head":("glasses1head",0),"chest":("scientistchest",1),"legs":("scientistlegs",1)},["typing","panic"],["我以前的工作，是把“不满”改成“建议”。","这里没有人检查我的日记。我还是写两本。","你要登记吗？不用？……你确定不用？太好了。"]),
 ("barkeep","星之子酒保",["novakid"],{"head":("cowboyhead",1),"chest":("cowboychest",1),"legs":("cowboylegs",1)},["drink","sell"],["来一杯？会发光的那种，不会发光的那种，还是你发光的那种？","昨天的事我不记得了。所以昨天的账，也算了吧。","星之子从来不说再见，只说“回头换一颗星见”。"]),
 ("teacher","人类小学老师",["human"],{"head":("glasses2head",0),"chest":("shirtchest",0),"legs":("smartpants",2)},["wave","typing"],["今天的课是“地球有几块大陆”。我带来了一个旧皮球。","班里七个种族，七种请假理由。都是假的，都很有创意。","有个孩子问，家是名词还是动词。我想了一晚上。"])],
garden=[
 ("gardener","老园丁",["human","floran"],{"head":("floppyhathead",0),"chest":("hikerchest",0),"legs":("hikerlegs",0)},["crouchcollect"],["树不知道自己在船上。你也别告诉它。","剪枝就像写信，删掉的比留下的重要。","这棵苹果树结过一颗苹果。舰长分成了三十万份。","慢慢来。树都不着急。"]),
 ("bird","数鸟的人",["avian","human"],{"head":("featherhead",1),"chest":("explorerchest",0),"legs":("explorerlegs",0)},["wave","mourn"],["今天二十三只。昨天二十二只。船上多了一只，没有人知道从哪里来的。","嘘，那只蓝的在学通风管叫。","它们每天绕着玻璃飞一圈，确认外面还是没有。"]),
 ("lover","等人的人",["hylotl","human","novakid"],{"head":("protectorateflowerhead",0),"chest":("summerchest",1),"legs":("summerpants",1)},["comfort","mourn"],["我们约在樱花谢的时候。这棵樱花，它不谢。","你看见一个拿着伞的人了吗？对，船上不下雨，他就是那样的人。","长椅的左边是我的，右边也留着。"]),
 ("painter","写生画家",["human","glitch"],{"head":("berethead",0),"chest":("hoodiechest2",1),"legs":("jeans1legs",0)},["postmail","typing"],["绿色有四十种。在船上，我只借得到六种。","别动！……好了，你现在在画里了。左下角，那个点。","我画天空的时候总是画得太大，纸不够。"]),
 ("diver","湖底清洁员",["hylotl"],{"head":("snorkelhead",0),"chest":("lagoonchest",0),"legs":("lagoonpants",0)},["armswingdance","crouchcollect"],["湖底有四百枚硬币、两枚戒指，和一把椅子。","鱼认识我，它们以为我是一条很慢的鱼。","最深的地方只有两米。可是倒影有一整片天那么深。"])],
cathedral=[
 ("scribe","抄名人",["avian","hylotl","human"],{"head":("plainhoodhead",1),"chest":("monkchest",1),"legs":("monklegs",1)},["postmail","mourn"],["今天写了三个名字。第二个有生僻字，我练了一上午，不想写错。","墨水里掺了一点金粉，这样暗的时候也找得到。","有人来问，能不能写一只狗的名字。我写了。","名字写完以后要吹一下，像吹凉一碗汤。"]),
 ("choir","唱诗班",["avian","glitch","human"],{"head":("ladyhathead",0),"chest":("caretakerchest",0),"legs":("caretakerlegs",0)},["hylotldance","mourn"],["我们缺一个男低音。你说句话我听听？……再低一点？","第三小节要停四秒。那四秒是留给他的。","这个大厅的回声有七秒长。你唱的，是在跟七秒以前的自己合唱。"]),
 ("widow","擦玻璃的人",["human","hylotl"],{"head":("ladyhathead",3),"chest":("dress1chest",1),"legs":("dress1legs",1)},["armswingdance","comfort"],["一天一块。快了就看不清了。","他是红色的那一片，靠左，跟着光走就看见了。","擦到第三千块的时候，我发现自己在哼歌。他大概会笑我。"]),
 ("guard","守门的老兵",["apex","glitch","human"],{"head":("valoroushead",0),"chest":("valorouschest",0),"legs":("valorouspants",0)},["posedance","mourn"],["武器放在门口。放不下的，也可以放在门口。","我认识墙上两百一十一个人。他们都比我年轻。","站岗的时候不许哭。所以我只在换岗的时候哭。"]),
 ("candle","卖蜡烛的孩子",["human","avian","floran"],{"head":("hobohead",0),"chest":("peasantchest",1),"legs":("peasantlegs",1)},["sell","wave"],["蜡烛一像素一支。没有像素的话，说个名字也行。","大的烧一晚上，小的烧一首歌。","我点了一支给我不认识的人。总得有人点。"])],
farm=[
 ("farmer","种麦人",["human","apex"],{"head":("reedhead",1),"chest":("sweatervestchest",2),"legs":("jeans3legs",1)},["crouchcollect","steer"],["麦子听得懂表扬。土豆听不懂，土豆只听得懂脚步声。","这一季收成好。好到有人开始写诗了，拦都拦不住。","灯比太阳准时，就是没有太阳会迟到的那种可爱。","三十万人今天吃的面包，早上从我手里过了一遍。"]),
 ("beek","养蜂人",["floran","human"],{"head":("beehivehead",0),"chest":("jumpsuitchest",5),"legs":("jumpsuitlegs",5)},["armswingdance","mourn"],["别挥手。蜜蜂以为你在跟它吵架。","蜂蜜有一点铁味。这是晨星号自己的味道。","蜂后今年六岁。她的军衔也比我高。"]),
 ("fisher","钓鱼的老头",["hylotl","human"],{"head":("floppyhathead",4),"chest":("hawaiianchest",0),"legs":("hawaiianlegs",0)},["drink","steer"],["今天没有鱼。昨天也没有。明天我还来。","塘里只有一条大的。我们互相认识三年了。","安静，鱼在听。它们喜欢听人抱怨。"]),
 ("miller","磨坊女工",["human","glitch"],{"head":("winterscarfhead",3),"chest":("peasantchest",4),"legs":("peasantlegs",4)},["steer","sell"],["面粉飞起来的时候千万别点灯。上次屋顶去了隔壁层。","石磨是从地球带来的，它磨过的麦子比历史书还长。","打喷嚏要转过去。一口气是三个面包。"]),
 ("vet","兽医",["avian","floran"],{"head":("glasses4head",0),"chest":("medicchest",1),"legs":("mediclegs",1)},["comfort","typing"],["那只鸡没有病，它在写回忆录。","给牛听音乐，奶会多两成。给鸡听，它们会要求加薪。","你脸色不好。吃两根胡萝卜，明天再来看我。"])],
academy=[
 ("prof","天文学教授",["human","hylotl","avian"],{"head":("glasses2head",0),"chest":("scientistchest",0),"legs":("scientistlegs",0)},["postmail","typing"],["那颗星已经死了四千年，光还在路上。交作业也可以用这个理由，一次。","宇宙在膨胀，经费在收缩，两者的速度差不多。","我教了三十年，只证明了一件事：最后一排永远坐满。"]),
 ("student","赶论文的学生",S7,{"head":("caphead",2),"chest":("hoodiechest",1),"legs":("jeans1legs",0)},["typing","panic"],["截止日期是昨天。领航员同学说，昨天我交了。那我现在写的是什么？","图书馆第九层的鬼帮我改了三个错别字。","我三天没睡，刚刚跟一把椅子道了歉。","答案是四十二。题目是什么来着？"]),
 ("nurse","护士长",["human","apex"],{"head":("medichead",0),"chest":("medicchest",0),"legs":("mediclegs",0)},["comfort","typing"],["走廊里不许跑。用担架跑的除外。","你哪里不舒服？“全部”不算一个位置。","昨晚八号床的兵醒了，第一句话问战争结束没有。我说快了。我们都知道是客气话。","药按时吃。苦的那种，是真的有用。"]),
 ("patient","复健中的士兵",["human","glitch","floran"],{"head":("m1helmetmedichead",0),"chest":("camochest",1),"legs":("camolegs",1)},["armswingdance","punch"],["今天走了四十步。昨天三十九。等到一万步，我就回前线。","这条腿是工坊做的。它比另一条更想家。","医生说我恢复得很好。医生对谁都这么说，可是我决定信他。"]),
 ("hazmat","样本室管理员",["apex","glitch"],{"head":("hazmathead",0),"chest":("hazmatchest",0),"legs":("hazmatlegs",0)},["pressbutton","panic"],["样本十一号今天早上说了“你好”。我们决定先不发表。","不要敲玻璃。它会敲回来，而且敲得比你有节奏。","手套要戴三层。第一层防它，第二层防你，第三层是冷。"])],
archive=[
 ("keeper","守架人",["hylotl","human"],{"head":("plainhoodhead",4),"chest":("cultistchest",2),"legs":("cultistlegs",2)},["postmail","mourn"],["第三排的书又换了位置。它们在按谁更孤单来排。","请不要对着书架说“随便找一本”。它会当真。","我数过，楼梯往上是八十级，往下是八十一级。"]),
 ("decoder","译字员",["avian","hylotl","apex"],{"head":("glasses3eyes",0),"chest":("smartchest",4),"legs":("smartpants",4)},["typing","crouchcollect"],["这个字有三个意思：“门”“等待”，和“别来”。上下文是一片空白。","先驱者的动词没有过去式。我花了十年才明白，这不是语法，是伤心。","伊洛小姐把我的译文改了一个标点。整句话都活了。"]),
 ("dreamer","忆砂研究员",["novakid","human"],{"head":("visorhead",2),"chest":("wizardchest",0),"legs":("wizardlegs",0)},["mourn","warmhands"],["我昨天梦见了你。你没有来过，对吧？……请坐，你习惯坐左边那把。","一粒沙，三秒钟。我见过一个老人用三年去看同一个三秒。","别把它撒了。那是某个人的星期二。"]),
 ("cataloger","编目员",["glitch"],{"head":("tophathead",0),"chest":("noblechest",1),"legs":("noblelegs",1)},["typing","postmail"],["骄傲地：吾已编目四万册。沮丧地：其中三万册昨天改了名字。","疑惑地：此书的作者写着您。出版日期是明年。","耳语地：请勿大笑。上次有人大笑，书全掉下来鼓掌了。"]),
 ("sleeper","打地铺的旅人",["human","floran","apex"],{"head":("bedouinhead",1),"chest":("bedouinchest",1),"legs":("bedouinlegs",1)},["comfort","drink"],["在这里睡觉不用付钱，只要第二天早上把梦交出来登记。","我来找我祖父写的一封信。他们说信也在找我。","这儿的灯从来不灭，可是你一闭眼，它就懂事地暗一点。"])],
bridge=[
 ("nav","领航员",["novakid","hylotl"],{"head":("visorhead",0),"chest":("startrackchest",2),"legs":("startracklegs",2)},["steer","pressbutton"],["航向零四七。前方什么都没有，这是好消息。","舰长问还有多久到。我说，到哪儿？他想了想，走了。","沙子说左边。仪器说右边。我们走了中间，所以现在还活着。"]),
 ("officer","值班军官",["human","apex"],{"head":("captainshead",0),"chest":("startrackchest",0),"legs":("startracklegs",0)},["posedance","typing"],["舰桥上请不要奔跑、喊叫，或者预言。","早上好，指挥官。您的船停得有点斜，不过我们都说那是风格。","霍克舰长的茶是我泡的。他从来不说难喝，只是杯子每次都剩一口。"]),
 ("signal","信号兵",["avian","human"],{"head":("industrialcrewhead",2),"chest":("soldierchest",1),"legs":("soldierpants",1)},["typing","flipswitch"],["今天收到四百条求救，一条笑话。笑话我转发给全船了。","有一个频道一直只有呼吸声。我每天晚上跟它说晚安。","赤环的密码换了。新的比旧的好听。"]),
 ("vetflag","升旗的老人",["human","glitch"],{"head":("captainnoblehead",0),"chest":("noblechest",0),"legs":("noblelegs",0)},["mourn","wave"],["六十一面旗，六十一根绳子。我的手记得每一根。","这一面是我老家的。那颗星球现在是一圈很漂亮的光环。","降旗要慢。快了，它们会以为再也不升了。"]),
 ("cook","军官厨师",["human","apex"],{"head":("chefhead",1),"chest":("chefchest",1),"legs":("cheflegs",1)},["sell","drink"],["我以前打炮，现在炖汤。都要算时间，都不能掀盖子看。","舰长只吃半份。另外半份，他说留给对面那把椅子。","勋章？挂在锅上了，正好压住盖子。"])])
# district: [((key a, key b), [(0 or 1, line, emote)...])]
T=dict(
engine=[(("apprentice","watch"),[(0,"师父，蒸汽备件找不到！",""),(1,"去第九座堆后面找。","neutral"),(0,"那里没有第九座堆啊？","oh"),(1,"所以才找不到。","laugh")]),(("inspector","stoker"),[(0,"这个阀门应该是红色的。","annoyed"),(1,"它害羞的时候是红色的。","wink"),(0,"……我写“颜色正常”。","")]),(("priest","apprentice"),[(0,"今天鞠躬了吗？",""),(1,"鞠了！还看见地上有枚硬币。","happy"),(0,"引擎保佑有礼貌的人。","happy")]),(("watch","priest"),[(0,"第七座堆昨晚停了一拍。","oh"),(1,"那是它太太的忌日。",""),(0,"……堆没有太太。",""),(1,"舰长有。","sad")])],
dock=[(("pilot","hull"),[(0,"能修好吗？","oh"),(1,"能。你先告诉我，另一半在哪里？",""),(0,"在敌人身上。","wink")]),(("quarter","deckhand"),[(0,"缆绳申请五十米，你领了五十一米。","annoyed"),(1,"有一米是我的感情。","laugh"),(0,"感情走另外一张表。","")]),(("crane","deckhand"),[(0,"昨晚三号吊车又自己动了！","oh"),(1,"它动去哪儿了？",""),(0,"动到第十五号泊位，停了一会儿，又回来了。","sad")]),(("pilot","crane"),[(0,"从上面看，我降落得漂亮吗？","happy"),(1,"漂亮。我闭着眼看的。","neutral")])],
forge=[(("runner","smith"),[(0,"师傅，喝水！","happy"),(1,"嗯。（把杯子放得很轻）",""),(0,"不客气！","laugh")]),(("bellmaker","smith"),[(0,"你听这一口怎么样？",""),(1,"像锅。","neutral"),(0,"上次你说像盆。","happy"),(1,"对，进步了。","wink")]),(("scrapper","pourer"),[(0,"这块装甲里嵌着一只婚戒。","sad"),(1,"先别熔。",""),(0,"我知道，我只是告诉你一声。","")])],
homes=[(("kid","granny"),[(0,"把饼干交出来！",""),(1,"先洗手。","annoyed"),(0,"海盗也要洗手吗？","oh"),(1,"海盗洗两遍。","laugh")]),(("poet","baker"),[(0,"一个包子。我一夜没睡。","sad"),(1,"我也一夜没睡。",""),(0,"你也在写诗？","happy"),(1,"我在和面。","neutral")]),(("tailor","granny"),[(0,"您孙子的军服改好了。",""),(1,"袖子放长一点，他还会长高的。","happy"),(0,"……好。我放长一点。","sad")]),(("kid","poet"),[(0,"叔叔，你为什么总看窗户？",""),(1,"我在等一行字。",""),(0,"我帮你等！你去睡觉！","happy")])],
market=[(("barker","fence"),[(0,"这位先生要不要看看雨伞？","happy"),(1,"船上不下雨。",""),(0,"所以全新！","wink")]),(("fortune","noodle"),[(0,"你今天会有好运。",""),(1,"上回你也这么说，然后锅炸了。","annoyed"),(0,"你不是站得很远吗？","wink")]),(("dancer","barker"),[(0,"音乐怎么停了？","oh"),(1,"电费没交。","sad"),(0,"那我慢慢跳。","happy")]),(("noodle","fence"),[(0,"九号辣度，您确定？","oh"),(1,"我的舌头也在被通缉。","neutral")])],
races=[(("hunter","teamaster"),[(0,"嘶，这个绿的水好喝。","happy"),(1,"那是洗杯子的水。",""),(0,"弗洛拉再要一杯。","happy")]),(("knightg","barkeep"),[(0,"郑重地：吾要一杯不发光的。",""),(1,"伙计，发光的是我。","laugh")]),(("clerk","teacher"),[(0,"今天有孩子问了不该问的问题吗？","oh"),(1,"问了四十个。",""),(0,"都记下来了？","oh"),(1,"都回答了。","happy")]),(("scholar","hunter"),[(0,"你又站在我家屋顶上。",""),(1,"嘶。高的地方，风好听。",""),(0,"……坐吧，别掉下去。","happy")])],
garden=[(("bird","gardener"),[(0,"二十四只了！","happy"),(1,"那一只是我的帽子。",""),(0,"……二十三只。","sad")]),(("painter","lover"),[(0,"你坐了一下午，我画好了。","happy"),(1,"旁边怎么还有一个人？","oh"),(0,"你一直在往那边看。","")]),(("diver","gardener"),[(0,"湖里又捞上来一枚戒指。",""),(1,"放回去吧。人家扔的时候想好了的。","neutral")])],
cathedral=[(("candle","guard"),[(0,"叔叔买蜡烛吗？",""),(1,"来两百一十一支。",""),(0,"我只有九支……","oh"),(1,"那就九支。明天再来九支。","happy")]),(("scribe","widow"),[(0,"今天擦到第几块了？",""),(1,"三千零六。你呢？",""),(0,"今天没有新名字。","happy"),(1,"那就是好日子。","happy")]),(("choir","guard"),[(0,"您的声音很低！要不要来唱歌？","happy"),(1,"我只会喊立正。",""),(0,"那也在调上！","laugh")])],
farm=[(("fisher","vet"),[(0,"大夫，鱼为什么不咬钩？",""),(1,"因为它吃过午饭了。",""),(0,"我也该吃了。","happy")]),(("farmer","miller"),[(0,"今天又有人问，为什么一直是上午。",""),(1,"你怎么说？",""),(0,"我说，因为面包是上午烤的。","laugh")]),(("beek","farmer"),[(0,"蜜蜂昨天开会了。",""),(1,"讨论什么？","oh"),(0,"你的帽子。","wink")]),(("vet","farmer"),[(0,"稻草人的脉搏很稳。","neutral"),(1,"……稻草人有脉搏？","oh")])],
academy=[(("student","prof"),[(0,"教授，能不能宽限一天？","sad"),(1,"一颗星等了四千年才被你看见。",""),(0,"所以可以？","happy"),(1,"所以它没有迟到。","neutral")]),(("patient","nurse"),[(0,"报告，今天四十一步！","happy"),(1,"最后一步是摔的。","annoyed"),(0,"也算往前！","laugh")]),(("hazmat","student"),[(0,"别靠近那个罐子。",""),(1,"它在朝我招手。","oh"),(0,"所以别靠近。","annoyed")]),(("nurse","prof"),[(0,"您该睡了。","annoyed"),(1,"再看一眼，那边好像亮了一下。","oh"),(0,"……真的亮了一下。","oh")])],
archive=[(("cataloger","keeper"),[(0,"恼怒地：第三排又乱了。","annoyed"),(1,"它们没有乱，它们在聊天。",""),(0,"无奈地：请转告它们小声一点。","")]),(("sleeper","dreamer"),[(0,"我昨晚梦见一片海。",""),(1,"有没有红色的船？","oh"),(0,"你怎么知道？","oh"),(1,"那是第四架第二格的梦。还回去的时候轻一点。","")]),(("decoder","keeper"),[(0,"这个字我查了四本字典。",""),(1,"怎么说？",""),(0,"四本字典都写着“见另外三本”。","annoyed")])],
bridge=[(("nav","officer"),[(0,"前方出现一片空白。",""),(1,"严重吗？","oh"),(0,"很安静。",""),(1,"那就保持航向，小声一点。","happy")]),(("cook","officer"),[(0,"舰长今天吃完了整份。","happy"),(1,"……整份？","oh"),(0,"嗯。还说了句“咸了”。","laugh")]),(("signal","vetflag"),[(0,"收到一段广播，说他们是第六十二颗星球的人。","oh"),(1,"那我得去再缝一面旗。","happy")]),(("vetflag","nav"),[(0,"孩子，我老家在哪个方向？",""),(1,"左后方，四十光年。它的光今天刚好到。","happy"),(0,"……哪一扇窗？","sad")])])
def types(key): return [("sflr%s%d"%(key,i),sp) for i,(k,tag,sp,*_) in enumerate(J[key])]
def run(out,dump,key,common):
    """one npctype per trade: the vanilla villager with own clothes and lines, plus /npcs/sfl/job.lua for habits and talks"""
    import chars
    known=chars.items()
    for i,(k,tag,sp,wear,acts,lines) in enumerate(J[key]):
        for q,(n,c) in wear.items(): assert n in known,(key,k,n)
        talks=[dict(partner=b,lines=[[w,t,e] for w,t,e in L]) for (a,b),L in T[key] if a==k]; mix=lines*2+common
        dump({"type":"sflr%s%d"%(key,i),"baseType":"villager","persistent":True,"levelVariance":[0,0],"npcname":tag,"nametagColor":[196,220,236],"scripts":["/npcs/bmain.lua","/npcs/sfl/job.lua"],"dropPools":[],
          "items":{"override":[[0,[{q:[{"name":n,"parameters":{"colorIndex":c}}] for q,(n,c) in wear.items()}]]]},
          "scriptConfig":{"questGenerator":{"pools":[],"enableParticipation":False},"job":{"key":k,"lines":lines,"acts":acts,"talks":talks},
            "dialog":{d:{q:{"default":mix} for q in ["default"]+S7+["arcanian","gilten","gelsemis","spectwing"]} for d in("converse","greeting")}}},out,"/npcs/sfl/ark/sflr%s%d.npctype"%(key,i))
if __name__=="__main__":
    import chars; I=chars.items(); bad={(k,j[0],n) for k,L in J.items() for j in L for n,_ in j[3].values() if n not in I}; print("missing",bad)
    for k,L in T.items():
        for (a,b),_ in L: assert a in [j[0] for j in J[k]] and b in [j[0] for j in J[k]],(k,a,b)
    print(sum(len(L) for L in J.values()),"trades",sum(len(j[5]) for L in J.values() for j in L),"lines",sum(len(L) for L in T.values()),"talks")
