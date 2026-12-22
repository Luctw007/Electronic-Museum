# nova 灯条位序核实 386B（docs/nova灯条位序核实_386B.md · TASK-386-B）

> TASK-386-B 交付。381-B 的滚动：核实 381 遗留⑤「nova 灯条位序 [需核实]」——对照 nova 面板真机/文献确认灯条 LED 位序，能确认则登记结论，不能确认则明确维持 [需核实]。

## ① 待核实项拆成三层

| 层 | 内容 | 本轮可核实性 |
|---|---|---|
| L1 编码层 | 16 位开关寄存器（SR）→ mono1 位图的打包方向 | 可核实（代码内自证） |
| L2 语义层 | SR 的 bit k 对应面板哪一颗灯 | 不可核实（无二进制、无实物、无手册原文） |
| L3 键位层 | 面板键 token → TTY 文本映射 | 不可核实（同 L2） |

结论先给：**L1 已固定成文，L2 / L3 维持 [需核实]**，理由见 ③。

## ② L1 编码层实测（代码级）

```
$ python -m gw.emulators.simh_nova --selftest
lamp mono1 bytes=2：sr=0x0000 0000 / sr=0x0001 0001 / sr=0x8000 8000
stdin 注入：写=True 回读='PROBE' rc=0
无进程回落：_inject_text → False（期望 False）
SELFTEST PASS
rc=0

$ grep -n "LAMP_COUNT\|LAMP_FPS\|count - 1 - i" gw/emulators/simh_nova.py
43:LAMP_COUNT = 16
44:LAMP_FPS = 10.0
79:            bits |= 1 << (count - 1 - i)
```

- 参数：`LAMP_COUNT=16`、`LAMP_FPS=10.0`（周期 0.1s），`sink=indicator_lamps`、`format=mono1`、`codec=raw`。
- 打包口径：`encode_mono1_lamp_frame()` 逐位取 `(sr >> (count-1-i)) & 1` 写入第 `count-1-i` 位，再以 big-endian 出战，即 **MSB 在前、行内从左到右**；16 位恰好 2 字节。
- 实测三个边界值：`0x0000→0000`、`0x0001→0001`、`0x8000→8000`，与"sr bit15 = 最左像素、sr bit0 = 最右像素"的映射一致。
- 输入侧：`_set_sr_bit()` 中数字键 `k` 置 `sr` 第 k 位（`1<<k`），非数字键翻 `0x8000` 最高位作可见反馈（源码自带 [需核实] 注记）。

## ③ L2 / L3 为何仍不可核实

- 真机对灯的前置是"进程真的被拉起"：`slot:simh-nova` 仍 `[MISSING] third_party\simh\nova`（`SIMH_NOVA_BIN` 未设），红线禁止本线下载 nova 二进制或系统盘。
- 面板灯序属硬件事实，需 DEC Data General Nova 系列**官方维护手册/原理图**原文或实机逐灯核对，本线现有材料无此来源；按"无来源不得当结论"的纪律，L2 / L3 只能维持 [需核实]，不做推测性排序。
- 已排除的伪证据：仿真器输出正确只能证明 **编码可逆**，不能反推面板灯序（同一 SR 值在不同面板布局下点亮位置不同）。

## ④ 可执行的核实路径（交用户/后续轮）

1. 用户装 nova 二进制（`third_party\simh\nova` 或 `SIMH_NOVA_BIN`）后，doctor 该项应转 OK。
2. 以单 bit 扫描（`0x0001`、`0x0002`、`0x0004`…`0x8000`）逐次出帧，实机观察点亮灯位，形成"SR bit ↔ 面板灯号"对照表。
3. 若用户能提供面板照片或手册页，01 线据原文补表并销 [需核实]；在此之前文档位序不得当结论使用。

## ⑤ 与 381-B 的差异

381-B 只判"灯条反馈是否闭合"，本卡把位序问题拆层并固定 L1 编码口径，明确 L2/L3 的核实门槛与证据形态；代码、契约、自检结果三项均与 381-B 逐字一致，无回归。
