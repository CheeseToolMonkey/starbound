# 协作说明

《铸星遗战》由 Codex 和 Claude 一起修改。开工前先读本文件和 [接手文档](docs/handover.md)。

玩家对 0.6.0 的评价是：体验一般，剧情枯燥，建筑高度重复。只换颜色、换贴图或再加内容，解决不了这个问题。

## 分工

Claude 承担约 80% 的工作。Codex 负责美术、绘画表现和剧情修正。

| Codex | Claude |
| --- | --- |
| 剧情重构：主线、人物、对话文字 | 把剧情做成任务、步骤和玩法 |
| 战舰、Boss、武器和特效的绘画与动画 | Boss AI、技能、伤害和数值平衡 |
| 建筑和场景的设计图、装饰素材 | 建筑、地图和装饰的搭建，通行性检查 |
| 光影、插画和界面的美术 | 界面功能、代码、构建、安装和游戏测试 |

## 文件归属

路径省略了 `story/`，写明 `docs/` 的除外。

| 工作 | Codex 改 | Claude 改 |
| --- | --- | --- |
| 剧情 | `docs/story/` 里的剧本和对话 | `build/story.py`、`dialogs.py`、`jobs.py`、`c02.py` 到 `c12.py`、`loaf.py`、`src/quests`、`src/stagehands` |
| 战舰 | `build/yard.py`、`fleet.py`、`art.py` | `src/monsters/sfl/ship.lua`、`src/vehicles`、`build/nav.py`、`battles.py` |
| Boss 和机械 | `build/bosses.py`、`machines.py`、`pix.py` 的绘制部分 | `src/monsters/sfl/*.lua` |
| 武器和特效 | `build/fx.py`、`arms_art.py` 的绘制部分 | `src/projectiles`、`src/scripts/sfl/arms.*` |
| 建筑和装饰 | `docs/art/` 里的设计图，`build/decor.py`、`props.py`、`landmarks.py`、`sig_ark.py`、`sig_war.py` | `build/town.py`、`ms.py`、`k17.py`、`chapter1.py`、`arch.py`、`rooms.py`、`rooms2.py`、`own.py`、`dress.py`、`kit.py`、`maplib.py`、`hub.py`、`chap.py`、`walk*.py` |
| 插画和界面 | `build/illus.py`、`portalmap.py`、界面图片 | `src/interface`、`build/vision.py` |
| 构建和测试 | | `build/build.py`、`check.py`、`pack.py`、`tools/` |

表里没有的文件由 Claude 负责。`bosses.py`、`arms_art.py`、`gen_ships.py`、`big.py` 里既有绘画也有数值：图片、部件、帧和灯光归 Codex，`power`、`speed`、`damagePoly`、`timeToLive` 和血量归 Claude。

## 剧情重构怎么交接

1. Codex 先在 `docs/story/` 写新的总纲，请玩家确认。现有剧情见 [outline.md](docs/outline.md)。
2. 总纲确认后，按章写剧本，每章一个文件，例如 `docs/story/05.md`。
3. 每章开头用一句话写清：玩家在这一章做什么别处做不到的事。
4. 剧本写明场景、人物、对话、玩家的选择和结果。不用写代码，也不用编任务编号。
5. Claude 把剧本做进游戏。做不出来或不好玩的地方，写在合并请求里商量。

## 不能随便改的接口

下面这些名字被脚本引用，改名会让游戏报错或让旧存档断掉。确实要改，先在合并请求里写明。

- 任务编号（`sfl2_…`）、剧情标记、地点名、传送点名。
- 怪物、弹体、物件和图片的文件名。
- Boss 部件的名字和转轴位置，动画状态名。帧数可以增加，但要在说明里写出来，由 Claude 改对应脚本。
- 界面控件的名字。位置、大小、图片可以改。

## 美术和建筑的要求

- 面朝左画的怪物，配置里要写 `"reversed": true`。大型敌人不能频繁左右掉头。
- 建筑不能只在 `house()` 上换参数。每个城区要有自己的结构和走法：Codex 出设计图，Claude 照图搭建。
- 玩家没有任何移动科技也要走得通：身体宽 2 格、高 4 格，能跳 5 格高。
- 不复制奥法秘境的图片和地图，只能按名字引用它的方块和物件。
- 单个安装包不能超过 25 MB。0.8.0 起拆成两个：主包 `StarforgedLegacy.pak` 现在 15.3 MB，美术包 `StarforgedLegacyArt.pak` 现在 10.1 MB。图片都进美术包，还有约 15 MB 余量。两个包必须一起装。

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
4. 成品贴图放进 `docs/art/<主题>/`，按模组里的相对路径放，构建时自动覆盖。见 [说明](docs/art/README.md)。
5. 开合并请求。Codex 的改动由 Claude 构建、跑检查、进游戏看过，再合并。
6. 合并后，由 Claude 打包并装到玩家电脑，请玩家试玩。

## 绝对不能提交

密钥、`llmchat.config`、存档、安装包、原版游戏素材、其他模组的图片和地图。
