# TASK-386-R_完成报告（收口准备自查卡）

> 01 工程线 TASK-386-R 交付。完成日期：2026-12-10。正文字数（不含验收日志）：528。

## 一、任务与口径

收口前自查：零绝对路径残留、镜像双模式、缺陷与遗留清单齐备。本卡遵循 386 轮统一口径：交付物字节一律 stat 实测；门禁基线为 109/109 通过、rc=0（统筹实测、本轮唯一次），全轮只引此一次读数，本线不逐卡复跑 verify_all；局部自证改用本线只读脚本取真实输出，规避五线并行期的缓存竞争。

## 二、执行动作

① 本轮补缺新建交付物：按 381-R 母本结构滚动三项自查。② 用只读扫描统计 scripts、gw、godot 下 72 个 py 与 gd 文件的绝对路径字面量。③ 本线实跑 work_root 三探针、gen_defects_index --dry-run 取真实输出。④ 登记 7 条遗留交接与完工包时点漂移，stat 实测字节并生成完成报告。

## 三、结论与实测

交付物为本轮新建，实测 5280 字节。零绝对路径残留：72 个代码文件命中 0 处，JSON 仅 1 处为 keymap_apple2.json 第 5 行的 source 溯源标注、非可执行路径，与 381-R 一致。镜像双模式三探针（自动、DCM_WORK 显式、镜像回退）均 rc=0。gen_defects_index --dry-run 实测 8 条、closed 6 / open 2、rc=0。slot_consistency_check 与 release_check 读到完工包 101、ready 101，较 A 卡基线 100 包为时点漂移，按 A 卡口径不推算新门禁数、不改 109/109。

## 四、遗留/未做

镜像 sync_monorepo 与 WMIC 放开属统筹；三处二进制、四台点头、灯条真机对灯、RUN-08 元数据、R5 四前提分别挂 386-H、386-I、386-B、386-S、386-P。本卡只登记不代跑收口动作、未改任何代码。此外本卡未复跑全量门禁 verify_all（五线并行、缓存竞争，统筹已实测一次）；未下载 ROM、BIOS、二进制与贴图，仅作清单级引用；无来源的史实与硬件事实均标注需核实。

## 五、工程备注

本卡为补缺新建（此前确缺）。时点漂移两处已如实回写：完工包 100 至 101、绝对残留 JSON 1 处属既有设计；未回改 A 卡基线、未改母本 381-R。

---

## 验收日志

```text
$ stat -c%s docs/收口准备自查_386R.md
5280
$ stat -c%s docs/收口准备自查_386R.md
5280
$ python -c "扫描 scripts/gw/godot 下 .py/.gd 绝对路径字面量"
扫描代码文件(.py/.gd)数: 72 / 代码文件绝对路径命中: 0 / JSON 绝对路径命中: 1
$ python scripts/gen_defects_index.py --dry-run | tail -2
--dry-run：不写文件 / 计 8 条：closed 6 / open 2 / rc=0
$ python scripts/slot_consistency_check.py | tail -1
汇总：完工包 101，声明 slot 0，SC-01 违规 0
# 阈值比对：本卡卡内无字节门槛；实测 收口准备自查_386R.md 5280 字节 > 0，文件非空
# 基线（A 卡与全部报告引用此值，注明统筹实测、本轮唯一次）：
$ python 01/repo/01/scripts/verify_all.py --daily --cache   # 统筹实测、本轮唯一次；本线禁跑未执行
结果：109/109 通过    rc=0（100 内容包 + 9 非包步）
# 只读核验缓存 docs/verify_last.json：total 109 / passed 109 / failed 空 / 2026-12-10 03:01:33
```
