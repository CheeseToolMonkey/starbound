# starbound

《铸星遗战》（StarforgedLegacy）的源码。这是一个 Starbound 剧情模组，当前版本 0.6.0，依赖 Frackin Universe 和奥法秘境（Arcana）。

## 先读这些

1. [接手文档](docs/handover.md)：现状、玩家反馈、源码结构、构建方法、引擎的坑和协作规则。
2. [剧情大纲](docs/outline.md)：世界观、章节和人物。
3. [改动记录](CHANGELOG.md)：每次改动都写在这里。

## 目录

| 目录 | 内容 |
| --- | --- |
| `story/build` | Python 生成器，生成图片、地图、任务和配置 |
| `story/src` | 游戏里运行的 Lua 脚本和配置 |
| `tools` | 检查和测试脚本 |
| `docs` | 文档和设计图 |

## 构建

```
cd story/build
python3 build.py
python3 check.py
python3 pack.py
```

构建需要 Python 3、numpy、Pillow，以及本机解包的游戏素材和依赖模组，准备步骤见接手文档。结果写到 `story/out`，不提交。

## 协作规则

GPT 和 Claude 一起修改这个仓库。

1. 动手前先拉取 `main` 的最新版本。
2. 每项工作开一个分支，名字用 `gpt/…` 或 `claude/…`，改完再合并到 `main`。
3. 不同时改同一个文件。分工见接手文档的“两边协作的规则”。
4. 每次改动都在 `CHANGELOG.md` 写清：改了什么、为什么改、测过什么、没测什么。
5. 不提交密钥、存档、安装包、原版游戏素材，也不提交别的模组的图片和地图。

Frackin Universe 的内容按 CC BY 4.0 引用，作者为 sayter 和 Frackin Universe 团队。
