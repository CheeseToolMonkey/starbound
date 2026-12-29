# 《多出来的一份夜饭》样段：占位图清单

`claude/after-shift` 里的机关先用占位图。成品图按下面的路径放进 `docs/art/after-shift/`，名字和尺寸一样就会自动覆盖。`_full.png` 不用画。

| 文件 | 尺寸（像素） | 帧数 |
| --- | --- | --- |
| `objects/sfl/sflspbrake.png` | 96 × 56 | 2 |
| `objects/sfl/sflspbrake_lit.png` | 96 × 56 | 2 |
| `objects/sfl/sflspbumper.png` | 48 × 40 | 2 |
| `objects/sfl/sflspbumper_lit.png` | 48 × 40 | 2 |
| `objects/sfl/sflspcrate.png` | 128 × 144 | 2 |
| `objects/sfl/sflspcrate_lit.png` | 128 × 144 | 2 |
| `objects/sfl/sflspgrid.png` | 48 × 80 | 2 |
| `objects/sfl/sflspgrid_lit.png` | 48 × 80 | 2 |
| `objects/sfl/sflsphatch.png` | 128 × 8 | 2 |
| `objects/sfl/sflsphatch_lit.png` | 128 × 8 | 2 |
| `objects/sfl/sflspladder.png` | 48 × 64 | 2 |
| `objects/sfl/sflspladder_lit.png` | 48 × 64 | 2 |
| `objects/sfl/sflsplever.png` | 64 × 40 | 2 |
| `objects/sfl/sflsplever_lit.png` | 64 × 40 | 2 |
| `objects/sfl/sflsplock.png` | 64 × 48 | 2 |
| `objects/sfl/sflsplock_lit.png` | 64 × 48 | 2 |
| `objects/sfl/sflspmeal.png` | 80 × 40 | 2 |
| `objects/sfl/sflspmeal_lit.png` | 80 × 40 | 2 |
| `objects/sfl/sflspmemo.png` | 48 × 24 | 2 |
| `objects/sfl/sflspmemo_lit.png` | 48 × 24 | 2 |
| `objects/sfl/sflspmonitor.png` | 96 × 48 | 2 |
| `objects/sfl/sflspmonitor_lit.png` | 96 × 48 | 2 |
| `objects/sfl/sflspreader.png` | 96 × 64 | 2 |
| `objects/sfl/sflspreader_lit.png` | 96 × 64 | 2 |
| `objects/sfl/sflsprod.png` | 48 × 16 | 2 |
| `objects/sfl/sflsprod_lit.png` | 48 × 16 | 2 |
| `objects/sfl/sflspshelf.png` | 112 × 48 | 2 |
| `objects/sfl/sflspshelf_lit.png` | 112 × 48 | 2 |
| `objects/sfl/sflspslot.png` | 80 × 40 | 2 |
| `objects/sfl/sflspslot_lit.png` | 80 × 40 | 2 |
| `objects/sfl/sflsptray.png` | 80 × 40 | 2 |
| `objects/sfl/sflsptray_lit.png` | 80 × 40 | 2 |
| `objects/sfl/sflspwinch.png` | 96 × 48 | 2 |
| `objects/sfl/sflspwinch_lit.png` | 96 × 48 | 2 |
| `objects/sfl/sflspwindow.png` | 160 × 56 | 2 |
| `objects/sfl/sflspwindow_lit.png` | 160 × 56 | 2 |
| `objects/sfl/sflspwreck.png` | 96 × 40 | 2 |
| `objects/sfl/sflspwreck_lit.png` | 96 × 40 | 2 |
| `projectiles/sfl/sflspark_blue.png` | 7 × 7 | 1 |
| `projectiles/sfl/sflspark_cyan.png` | 7 × 7 | 1 |
| `projectiles/sfl/sflspark_fire.png` | 7 × 7 | 1 |
| `projectiles/sfl/sflspark_gold.png` | 7 × 7 | 1 |
| `projectiles/sfl/sflspark_green.png` | 7 × 7 | 1 |
| `projectiles/sfl/sflspark_pink.png` | 7 × 7 | 1 |
| `projectiles/sfl/sflspark_red.png` | 7 × 7 | 1 |
| `projectiles/sfl/sflspark_violet.png` | 7 × 7 | 1 |
| `projectiles/sfl/sflspark_white.png` | 7 × 7 | 1 |

## 背墙三件和捷径两件（`codex/supper-port`）

成品图已经接入（Codex，7f04387）。前三件都挂在背墙上，没有碰撞，也不能交互。每件两帧横排，另有同尺寸的 `_lit`，不用交 `_full`。坐标是左下角的格子，夜市地面 Y=120，旧隔舱地面 F=104。

| 文件（各有一张 `_lit`） | 每帧格数 | 整张尺寸（像素） | 左下角 | 第 0 帧 / 第 1 帧 |
| --- | --- | --- | --- | --- |
| `objects/sfl/sflspport.png` | 16 × 6 | 256 × 48 | (64, Y+10) | 两帧同图 |
| `objects/sfl/sflspdrum.png` | 12 × 6 | 192 × 48 | (132, Y+8) | 收起时暗 / `sp_short` 后亮 |
| `objects/sfl/sflspreturn.png` | 7 × 5 | 112 × 40 | (396, F+9) | 收起时暗 / `sp_short` 后亮 |
| `objects/sfl/sflspladder.png` | 3 × 8 | 48 × 64 | 沿用 | 收起 / 放下，船底、夜市、旧隔舱共用 |
| `objects/sfl/sflspshelf.png` | 7 × 6 | 112 × 48 | 沿用 | 留空 / 工具架 |
