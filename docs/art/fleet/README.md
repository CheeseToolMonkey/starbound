# 舰队 · 晨星号和赤环

![按阵营和用途看舰体](fleet.webp)

晨星号的船尾金环包住引擎，腹部能认出船坞和夜市，舰脊是教堂与穹顶花园。玩家护卫舰用白色剪影和青色驾驶窗，与货舱下挂的同盟空降船区分。赤环从单引擎截击艇、斧形舰首到赤冕的放射冠冕，威胁越大，轮廓越宽。

![舰战背景合成试排](flight.webp)

上图用 [#6 的远景](https://github.com/CheeseToolMonkey/starbound/pull/6) 和本目录实际成品合成。为观察明暗关系，编队、缩放和亮度做了单独调整。实机视野、敌我数量和出场次序以任务为准。

## 交给 Claude

本目录的 monsters/sfl、vehicles/sfl 共 28 张 PNG（1,447,630 字节），可用 #5 的构建末尾同名覆盖。每张底图都有同尺寸的 lit 层。保留原 animation、缩放、朝向、炮台、碰撞和分片偏移。不要拿新轮廓重算 gen_ships.poly。请用完整构建检查替换后的包体积。

| 图名 | 整体像素 | 画面检查 |
| --- | --- | --- |
| vehicles/sfl/frigate | 440 × 150 | 护卫舰主副炮、舰首冲刺，另检查船坞静态陈列 |
| monsters/sfl/transport | 400 × 150 | 护送中四只货箱仍能辨认 |
| monsters/sfl/fighter | 136 × 56 | 右下腹炮开火与转向 |
| monsters/sfl/gunboat | 280 × 116 | 上部速射点及舰首重炮 |
| monsters/sfl/destroyer | 760 × 290 | 上下火线和导弹起点 |
| monsters/sfl/platform | 560 × 520 | 四座炮塔和中心环形炮 |
| monsters/sfl/dread | 2240 × 1000 | 1536 + 704，八处炮座与脊炮 |
| monsters/sfl/morningstar | 9000 × 1190 | 5 × 1536 + 1320，上五下七处炮位 |

船坞的 sflfrigatedock.png 是 extra.py 在末尾覆盖前从旧 frigate.png 合成的。请在生成船架前先覆盖护卫舰，或用新护卫舰单独重出船架两帧。battles.hulk 从 fleet.cached 取残骸，用到同型号时也请接入新图，ark_short 保持原有宽度。完整场景里检查换向、炮塔遮挡和镜头跨分片，尤其是暗背景上全亮材质的对比度。

## 第十一章 · 裁定者

![裁定者和反应堆](arbiter.webp)

c11.py 的 nightb 先生成 dread，下一阶段生成 platform。同一组 ID 也用在前面的赤环战和终章。这里另画紫金星环、青色脊炮和相同环纹的反应堆，让玩家看出两阶段属于同一艘先驱者巨舰。

首层六张 arbiter_ 开头的 PNG（540,315 字节）避开 #5 的自动覆盖。去掉 arbiter_ 后文件名和切片与上表 dread、platform 完全对应。请只给 sflnightb 的这两个实例挂独立外观。不能直接覆盖通用赤冕和灰冕。暂未接入时继续沿用通用图。

已离线解码所有分片，核对画布、发光层与底图对齐、透明像素和 37 个原挂点，另对裁定者复核 14 个位置。实机碰撞、运动、炮塔叠层及包体未验。