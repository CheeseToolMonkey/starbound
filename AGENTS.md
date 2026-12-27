# 协作说明

《铸星遗战》由 Codex 和 Claude 一起修改。开工前先读本文件和 [接手文档](docs/handover.md)。

玩家对 0.6.0 的评价是：体验一般，剧情枯燥，建筑高度重复。只换颜色、换贴图或再加内容，解决不了这个问题。

## 分工

| Codex | Claude |
| --- | --- |
| 战舰重绘与机械细节 | 游戏逻辑与任务系统 |
| Boss 美术与动画 | Boss AI 与技能机制 |
| 武器、爆炸、粒子特效 | 伤害计算与数值平衡 |
| 建筑重构与装饰布局 | 地图生成与通行性检查 |
| 场景光影与 UI 美化 | 构建、安装与游戏测试 |

## 文件归属

路径省略了 `story/`。

| 工作 | Codex 改 | Claude 改 |
| --- | --- | --- |
| 战舰 | `build/yard.py`、`fleet.py`、`art.py` | `src/monsters/sfl/ship.lua`、`src/vehicles/sfl/frigate.lua`、`build/nav.py`、`battles.py` |
| Boss 和机械 | `build/bosses.py`、`machines.py`、`pix.py` 的绘制部分 | `src/monsters/sfl/*.lua` |
| 武器和特效 | `build/fx.py`、`arms_art.py` 的绘制部分 | `src/projectiles/sfl/*.lua`、`src/scripts/sfl/arms.*` |
| 建筑和装饰 | `build/town.py`、`arch.py`、`rooms.py`、`rooms2.py`、`decor.py`、`own.py`、`props.py`、`landmarks.py`、`sig_ark.py`、`sig_war.py`、`dress.py` | `build/maplib.py`、`hub.py`、`chap.py`、`anchors.py`、`walk*.py` |
| 界面和插画 | `src/interface/sfl/*.config`、`build/illus.py`、`portalmap.py` | `src/interface/sfl/*.lua`、`build/vision.py` |
| 任务和剧情 | | `build/story.py`、`dialogs.py`、`jobs.py`、`src/quests`、`src/stagehands` |
| 构建和测试 | | `build/build.py`、`check.py`、`pack.py`、`tools/` |

表里没有的文件由 Claude 负责，要改先在合并请求里说明。

### 两边都会碰的文件

| 文件 | Codex | Claude |
| --- | --- | --- |
| `build/ms.py`、`k17.py`、`chapter1.py` | 建筑外形、内部布局、装饰 | 出入口、任务地点、刷怪点、传送点 |
| `build/c02.py` 到 `c12.py` | `maps()` 里的建筑和装饰 | `texts()`，以及 `maps()` 里的任务地点和触发点 |
| `build/bosses.py`、`arms_art.py`、`gen_ships.py`、`big.py` | 图片、部件、帧、灯光 | `power`、`speed`、`damagePoly`、`timeToLive`、血量 |

## 不能随便改的接口

下面这些名字被脚本引用，改名会让游戏报错或让旧存档断掉。确实要改，先在合并请求里写明。

- 任务编号（`sfl2_…`）、剧情标记、地点名、传送点名。
- 怪物、弹体、物件和图片的文件名。
- Boss 部件的名字和转轴位置，动画状态名。帧数可以增加，但要在说明里写出来，由 Claude 改对应脚本。
- 界面控件的名字。位置、大小、图片可以改。

## 美术和建筑的要求

- 面朝左画的怪物，配置里要写 `"reversed": true`。大型敌人不能频繁左右掉头。
- 建筑不要只在 `house()` 上换参数。每个城区要有自己的结构和走法，优先手工设计。
- 玩家没有任何移动科技也要走得通：身体宽 2 格、高 4 格，能跳 5 格高。
- 不复制奥法秘境的图片和地图，只能按名字引用它的方块和物件。
- 单个安装包不能超过 25 MB，现在是 24.3 MB。新增大图前先告诉 Claude，由它拆成两个包。

## 没有游戏素材时怎么看效果

下面的命令不需要游戏素材，图片输出到 `/tmp`。需要 Python 3、numpy 和 Pillow。

```
cd story/build
python3 bosses.py
python3 machines.py
python3 illus.py
python3 props.py
python3 fx.py
python3 decor.py
```

完整构建需要原版素材和依赖模组，由 Claude 执行。

## 交接流程

1. 从最新的 `main` 开分支，名字用 `codex/…` 或 `claude/…`。
2. 一个分支只做一件事，例如一艘船、一个 Boss 或一个城区。
3. 在 `CHANGELOG.md` 最上面写一条：改了什么、为什么改、测过什么、没测什么。
4. 开合并请求。Codex 的改动由 Claude 构建、跑检查、进游戏看过，再合并。
5. 合并后，由 Claude 打包并装到玩家电脑，请玩家试玩。

## 绝对不能提交

密钥、`llmchat.config`、存档、安装包、原版游戏素材、其他模组的图片和地图。
