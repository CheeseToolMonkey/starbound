# 晨星号的店铺

0.16.5 起，每处对外营业的店和摊都有固定柜台。把指针放在柜台上按 E，打开游戏自带的交易窗口。大一点的店另有一位不走动的店员，和柜台卖一样的东西。货单写在 `story/build/shops.py`，价格就是物品自己的标价，卖出按两成收。货单里没有任务物品，也没有这个模组自己的东西。

不对外卖东西的地方：夜市的后厨、住户自己的作坊（修表、陶艺、画室、养猫的角落）、铸造坊和船坞的库房、学院实验室、医疗舱。自动售货机和奥法秘境的咖啡机用它们自己的货单，不在下表里。原来在街上走动的商人都还在。

下表由 `tools/shopcheck.py <标签> --md` 从成品地图生成：柜台在图上、货单能买、玩家走得到、店员站在地上、不盖住任务物件，五条都满足才算通过。

| 编号 | 店名 | 位置 | 柜台 | 店员 | 货品数 | 结果 |
|---|---|---|---|---|---|---|
| homes01 | 陶器铺 | homes 854,46 | sfld_homes_cabl | 有 | 8 | 通过 |
| homes02 | 早餐铺 | homes 1124,46 | sfld_homes_cabl | 有 | 10 | 通过 |
| homes03 | 旧书铺 | homes 33,112 | sfld_homes_cabl | 有 | 9 | 通过 |
| homes04 | 玩具铺 | homes 1368,178 | sfld_homes_cabl | 有 | 9 | 通过 |
| homes05 | 社区裁缝铺 | homes 703,46 | sflstreet04 | 有 | 12 | 通过 |
| market01 | 面馆 | market 35,46 | sflx_market_ramen | 有 | 10 | 通过 |
| market02 | 映前小卖部 | market 105,46 | sfld_market_desk2 | 有 | 10 | 通过 |
| market03 | 当铺 | market 202,46 | sfld_market_desk2 | 有 | 10 | 通过 |
| market04 | 热锅摊 | market 234,46 | arcana_lunar_deco_9 | 有 | 8 | 通过 |
| market05 | 蔬菜摊 | market 293,46 | marketstall1 | 自助 | 10 | 通过 |
| market06 | 鲜榨摊 | market 234,60 | marketcart1 | 自助 | 8 | 通过 |
| market07 | 药水摊 | market 279,60 | arcana_nether_stall_1 | 自助 | 8 | 通过 |
| market08 | 粮食摊 | market 235,73 | marketstall3 | 自助 | 7 | 通过 |
| market09 | 甜品摊 | market 277,73 | sfld_market_shelf | 自助 | 9 | 通过 |
| market10 | 歌厅吧台 | market 351,46 | sfld_market_desk | 有 | 10 | 通过 |
| market11 | 药铺 | market 376,46 | arcana_nether_stall_2 | 有 | 10 | 通过 |
| market12 | 奖品柜台 | market 415,46 | sfld_market_cabl2 | 有 | 10 | 通过 |
| market13 | 义肢铺 | market 484,46 | sfld_market_desk | 有 | 10 | 通过 |
| market14 | 列车餐厅 | market 1097,46 | sfld_market_cabl1 | 有 | 10 | 通过 |
| market15 | 澡堂柜台 | market 1122,46 | sfld_market_desk | 有 | 10 | 通过 |
| market16 | 改装车行 | market 1237,46 | sfld_market_cabl | 有 | 11 | 通过 |
| market17 | 茶铺 | market 1270,60 | arcana_lunar_deco_9 | 有 | 8 | 通过 |
| market18 | 拳台装备柜 | market 1375,50 | sfld_market_desk | 有 | 10 | 通过 |
| market19 | 水族铺 | market 1401,46 | sfld_market_desk1 | 有 | 10 | 通过 |
| market20 | 高脚酒台 | market 1463,71 | penguinbartop | 有 | 9 | 通过 |
| market21 | 染坊 | market 1560,46 | sfld_market_desk2 | 有 | 12 | 通过 |
| market22 | 蔬菜摊 | market 26,104 | marketstall1 | 自助 | 10 | 通过 |
| market23 | 锅具摊 | market 64,104 | arcana_astral_deco_3 | 自助 | 8 | 通过 |
| market24 | 陶器铺 | market 102,104 | arcana_runic_deco_12 | 自助 | 8 | 通过 |
| market25 | 药水摊 | market 134,104 | arcana_nether_stall_1 | 自助 | 8 | 通过 |
| market26 | 粮食摊 | market 167,104 | marketstall3 | 自助 | 7 | 通过 |
| market27 | 布料摊 | market 229,104 | arcana_astral_deco_4 | 自助 | 9 | 通过 |
| market28 | 茶铺 | market 265,104 | arcana_lunar_deco_9 | 自助 | 8 | 通过 |
| market29 | 杂货摊 | market 303,104 | arcana_runic_deco_11 | 自助 | 11 | 通过 |
| market30 | 药铺 | market 330,104 | arcana_nether_stall_2 | 自助 | 10 | 通过 |
| market31 | 水果摊 | market 364,104 | marketstall2 | 自助 | 10 | 通过 |
| market32 | 观赏鱼摊 | market 465,104 | sflx_market_tank | 自助 | 7 | 通过 |
| market33 | 蔬菜摊 | market 495,104 | marketstall1 | 自助 | 10 | 通过 |
| market34 | 锅具摊 | market 1066,104 | arcana_astral_deco_3 | 自助 | 8 | 通过 |
| market35 | 陶器铺 | market 1104,104 | arcana_runic_deco_12 | 自助 | 8 | 通过 |
| market36 | 药水摊 | market 1141,104 | arcana_nether_stall_1 | 自助 | 8 | 通过 |
| market37 | 粮食摊 | market 1174,104 | marketstall3 | 自助 | 7 | 通过 |
| market38 | 布料摊 | market 1243,104 | arcana_astral_deco_4 | 自助 | 9 | 通过 |
| market39 | 茶铺 | market 1271,104 | arcana_lunar_deco_9 | 自助 | 8 | 通过 |
| market40 | 杂货摊 | market 1310,104 | arcana_runic_deco_11 | 自助 | 11 | 通过 |
| market41 | 药铺 | market 1347,104 | arcana_nether_stall_2 | 自助 | 10 | 通过 |
| market42 | 水果摊 | market 1378,104 | marketstall2 | 自助 | 10 | 通过 |
| market43 | 观赏鱼摊 | market 1472,104 | sflx_market_tank | 自助 | 7 | 通过 |
| market44 | 蔬菜摊 | market 1508,104 | marketstall1 | 自助 | 10 | 通过 |
| market45 | 锅具摊 | market 1542,104 | arcana_astral_deco_3 | 自助 | 8 | 通过 |
| market46 | 种子车 | market 1080,158 | sflshop_cart | 自助 | 13 | 通过 |
| market47 | 手推车 | market 1106,158 | marketcart1 | 自助 | 11 | 通过 |
| market48 | 药铺 | market 482,29 | arcana_nether_stall_2 | 自助 | 10 | 通过 |
| market49 | 药铺 | market 692,29 | arcana_nether_stall_2 | 自助 | 10 | 通过 |
| market50 | 药铺 | market 1459,29 | arcana_nether_stall_2 | 自助 | 10 | 通过 |
| market51 | 章鱼烧摊 | market 941,46 | sflstreet05 | 有 | 9 | 通过 |
| market52 | 手推车 | market 92,46 | marketcart1 | 自助 | 11 | 通过 |
| market53 | 手推车 | market 369,46 | marketcart1 | 自助 | 11 | 通过 |
| market54 | 手推车 | market 74,104 | marketcart1 | 自助 | 11 | 通过 |
| market55 | 手推车 | market 382,104 | marketcart1 | 自助 | 11 | 通过 |
| market56 | 手推车 | market 1189,104 | marketcart1 | 自助 | 11 | 通过 |
| market57 | 手推车 | market 1455,104 | marketcart1 | 自助 | 11 | 通过 |
| market58 | 手推车 | market 849,158 | marketcart1 | 自助 | 11 | 通过 |
| market59 | 手推车 | market 1172,158 | marketcart1 | 自助 | 11 | 通过 |
| market60 | 手推车 | market 196,72 | marketcart1 | 自助 | 11 | 通过 |
| market61 | 手推车 | market 1336,214 | marketcart1 | 自助 | 11 | 通过 |
| market62 | 手推车 | market 1306,60 | marketcart1 | 自助 | 11 | 通过 |
| races01 | 鲛人茶社 | races 110,139 | arcana_lunar_deco_4 | 有 | 8 | 通过 |
| races02 | 星之子酒馆 | races 1243,126 | sflshop_kegs | 有 | 11 | 通过 |
| farm01 | 种子车 | farm 1278,178 | sflshop_cart | 自助 | 13 | 通过 |
