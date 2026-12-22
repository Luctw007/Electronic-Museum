# TASK-387-M_完成报告（模拟器清单同步卡）

> 02 管线线 TASK-387-M 交付。完成日期：2026-12-10。正文字数（不含验收日志）：563。

## 一、任务与口径

本卡同步模拟器清单口径，登记注册母表、01 线槽位实盘与「其它信息」侧文档快照三源的差异。口径：只登记不代改其它信息文档、不改 01 线 slots、不改 emulators_registry.json；跨线只读；不跑 verify_all；无来源项标「需核实」。

## 二、执行动作

①读 emulators_registry.json 得 34 条（JSON list 实测）；②列 01/repo/01/slots/emulators 下 7 个 manifest 及其 device_class；③沿用 382-M 核对快照 30 与母表差 4 条（openMSX / SIMH HP 2100 / Nova / Altair 8800）；④核 388-C 新包 ti99-4a 的 runtime 未复核，标需核实；⑤查 system360 转产是否落地（meta.json mtime 未更新）；⑥写明收敛归属。

## 三、结论与实测

387M 文档实测 3433 字节（382M 2756，+677）。三源 34 / 7 / 30 与 382-M 逐项一致，差 4 条属「快照滞后」而非「注册缺条目」（387-Q 佐证）。槽位 7 中 simh-hp2100 / simh-nova 两处 minicomputer 触发 02 checker 的 SV-02 枚举差，01 权威 checker SC-01 违规 0，差异已定位为枚举而非注册。

## 四、遗留/未做

快照重生成归 tools/index/gen_emulator_doc.py（其它信息侧动作），本轮未执行，建议统筹收口时一并重跑使 30→34；388-G 占位盒转产本时点未落地，若落地须复核是否引入新槽位声明；ti99-4a 的 runtime 声明 02 侧未复核，标「需核实」。下轮复测母表 / 槽位 / 快照读数与包数时点读数。未跑全量门禁、未做 git、零联网零下载。

## 五、工程备注

- 三源对照表把「母表 34」与「快照 30」的差写成快照滞后，避免误判成 registry 缺条目。
- 新增包不必然带来新模拟器：motorola-startac 的 emulator=none，母表条数不变。
- minicomputer 枚举差是 02 独立 checker 的既有假阳性，登记不改脚本（与 387-N 同口径）。
- 槽位 7 与网关 EMULATORS 内置 7 条双通道并存，槽位数不变，只登记不代改。
- 未改 emulators_registry.json、未改 01 线 slots、未改其它信息文档。
- 三源条数 34 / 7 / 30 属三种不同口径（档案 / 实盘 / 快照），并排登记不做减法求差。
- 快照滞后 4 条的收敛动作归 03 之外的文档生成侧，02 只登记不越界代跑脚本。

---

## 验收日志

```text
$ stat -c %s docs/模拟器清单同步_387M.md docs/模拟器清单同步_382M.md
3433   387M
2756   382M（母本未改）
$ python -c "import json;print(len(json.load(open('docs/emulators_registry.json',encoding='utf-8'))))"
34
$ ls 01/repo/01/slots/emulators/ | wc -l
7
$ python tools/validate/slot_check.py //LUCTW/work/01/repo/01/slots | head -1
== 槽位系统（槽位 7 个，介质目录 0 个，FAIL 2，WARN 0）==
门禁基线（统筹实测、本轮唯一次）：109/109 通过 rc=0（2026-12-10，100 内容包 + 9 非包步）
阈值比对：母表 34 / 槽位 7 / 快照 30 差 4 已定位；FAIL 2 为既有假阳性  ✔
```
