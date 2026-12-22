# TASK-381-B_完成报告（nova 灯条真机核实卡）

> 01 工程线 TASK-381-B 交付。完成日期：2026-12-10。正文字数（不含验收日志）：545。

## 一、任务与口径

本卡复核 376-C 补齐的 simh-nova 后端注入与灯条数据，判定"真机/仿真下灯条反馈是否闭合"，不闭合则归因到 01 线代码或用户待装二进制。口径：只做探针与自检，不下载 nova 二进制、不放置系统盘；语义层面（SR 位序、面板键位）无实物对照一律标 [需核实]。

## 二、执行动作

1. 读 376-C 补齐记录 `docs/simh_nova注入灯条补齐_376C.md` 与后端源码，确认灯条参数：LAMP_COUNT=16、LAMP_FPS=10.0、sink=indicator_lamps、format=mono1、codec=raw。
2. 以模块方式跑自检（`python -m gw.emulators.simh_nova --selftest`；脚本直跑会因相对导入失败，需 -m）。
3. 探针 EMULATORS 注册表，确认 simh-nova 在列且共 7 条。
4. 跑 emulator_doctor 看槽位可启动性，取其 nova 行。
5. 对照 03 线 runtime.json 的两条 output_sinks，核对 sink / format / 尺寸三个字段是否与后端实现一一对应。
6. 复核灯条线程的启停：`on_stop` 是否停线程、有无残留帧继续外发。

## 三、结论与实测

自检三项全 PASS：编码 0x0000/0x0001/0x8000 各得 2 字节、注入回读 PROBE rc=0、无进程回落 False。EMULATORS 7 条含 simh-nova。doctor 对 slot:simh-nova 判 MISSING（`third_party\simh\nova` 缺二进制，`SIMH_NOVA_BIN` 未设）。结论：**灯条反馈未闭合**，归因为待用户装二进制，非 01 线代码缺口；代码侧编码、注入、注册三项已自证可用，二进制就位即可直连。SR 位序与面板键位语义仍 [需核实]。

## 四、遗留/未做

① 真机对灯未做（无二进制，红线不代装）；② terminal_0 主画面不产帧，属骨架设计，非本卡范围；③ 灯条是否需按键位图重排（16 位 SR 显示顺序）待实机确认；④ 前端按 sink 订阅的实现属 04 线，未动；⑤ 灯条 10 fps 是否满足 04 线渲染节奏，需联调时确认。

## 五、工程备注

自检不依赖模拟器进程（用 python 子进程替代），因此可在无 nova 二进制环境复现，也不触碰 ROM/BIOS。文档 2673 字节。母本编号说明：任务卡引用 `simh_nova注入灯条补齐_376C.md`，该文件实际存在，编号无误。

---

## 验收日志

```text
$ stat -c%s docs/nova灯条真机核实_381B.md
2673

$ python -m gw.emulators.simh_nova --selftest
lamp mono1 bytes=2：sr=0x0000 0000 / sr=0x0001 0001 / sr=0x8000 8000
stdin 注入：写=True 回读='PROBE' rc=0
无进程回落：_inject_text → False（期望 False）
SELFTEST PASS
rc=0

$ python -c "import gw.gateway as g; print(sorted(g.EMULATORS))"
['fake', 'mame-apple2', 'simh-altair-8800', 'simh-hp2100', 'simh-nova', 'simh-pdp8', 'stella']   # 7 条

$ python scripts/emulator_doctor.py | grep -E "nova|汇总"
[MISSING] slot:simh-nova     third_party\simh\nova
汇总：14 项，3 项阻断（MISSING/FAIL）

# 阈值比对：自检 3/3 PASS（期望 3）→ 代码侧通过；真机对灯 0/1（二进制缺）→ 未闭合
```
