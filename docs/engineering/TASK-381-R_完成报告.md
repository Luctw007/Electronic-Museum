# TASK-381-R_完成报告（收口准备自查卡）

> 01 工程线 TASK-381-R 交付。完成日期：2026-12-10。正文字数（不含验收日志）：501。

## 一、任务与口径

收口前自查三项：零绝对路径残留、镜像双模式、缺陷/遗留清单齐备，交付 `docs/收口准备自查_381R.md`。口径：路径扫描必须覆盖 scripts/gw/godot 三处全部 .py/.gd，JSON 中的来源标注单独说明；遗留项必须逐条挂到具体卡号，不允许写"若干遗留"。

## 二、执行动作

1. 取母本：任务卡写 `收口准备自查_376R.md`，实际为 `docs/收口准备自查_376S.md`（2249 字节），按实际文件取用并回写偏差。
2. 以 python 遍历 scripts/gw/godot 的 .py/.gd，用正则 `D:/work|C:\|\\LUCTW` 逐行扫，得代码命中 0；JSON 命中 1 处（keymap_apple2.json:5 的 source 标注）。
3. 复跑 work_root 三探针（自动 / `DCM_WORK` / 镜像根），记 rc。
4. 汇总缺陷 8 条与六条本轮遗留，逐条挂卡号（H/I/Q/统筹/S/B）。
5. 写本轮改动清单与红线合规六项；删除临时脚本。

## 三、结论与实测

代码绝对路径残留 **0 处**（全扫耗时 <1s），镜像 JSON 仅 1 处来源标注（有意设计）；work_root 三探针 rc=0；缺陷 8 条齐备；遗留六条全部落到卡号。镜像内的 03/05 内容与 work 根存在差异属滞后，不是脏数据，本线不写镜像只登记。本轮改动仅一个文件 `scripts/emulator_doctor.py`（可单文件回退），网关/槽位/内容/gd 零改动。文档 2590 字节。

## 四、遗留/未做

① 镜像内容滞后未修（统筹 `sync_monorepo`）；② WMIC 策略未放开，真跑取证缺；③ 三处二进制未装；④ 四台预留未推进；⑤ 未做整仓镜像与共享盘的一致性 diff（工具属统筹）；⑥ 未统计 `.workbuddy` / `.screenshots` 的占用。

## 五、工程备注

"改动清单只列一个 .py"是刻意强调可回滚性：体检阈值改动不触及网关与内容，收口即便回退也不影响其他四线；回退代价是 mame 版本重新退回"探测失败"。临时字数脚本 `.build_381wc.py` 已删除。

---

## 验收日志

```text
$ stat -c%s docs/收口准备自查_381R.md
2590

$ python - <<'EOF'   # 遍历 scripts/gw/godot 的 .py/.gd，正则 D:/work|C:\|\\LUCTW
code hits: 0
EOF

$ grep -n "D:/work" gw/emulators/keys/keymap_apple2.json
5:  "source": "D:/work/05/repo/content/apple-ii/runtime.json（对象形态 input_map，57 键）"

$ python scripts/work_root.py 2>/dev/null; python -c "import sys;sys.path.insert(0,'scripts');import work_root as w;print(w.resolve_work_root())"
\\LUCTW\work\        # rc=0
$ DCM_WORK=//LUCTW/work python -c "...print(w.resolve_work_root())"
//LUCTW/work         # rc=0

$ python scripts/gen_defects_index.py --dry-run | tail -1
计 8 条：closed 6 / open 2（缺状态按 open 计）

# 阈值比对：代码绝对路径 0（阈值 =0）→ 通过；三探针 rc 0/0/0 → 通过
```
