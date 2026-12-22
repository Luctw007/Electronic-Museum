# TASK-357-D 完成报告（许可台账滚动核查卡 v11）

> 任务：TASK-357-D（02 线）。执行日期：2026-12-07。

## 一、交付物

`docs/许可台账滚动核查卡_v11.md`（新增，实测 **2278 字节**）：待核实项滚动表（6 项）、已核实销账保持（hercules/openmsx/pc86box）、新包 amstrad-cpc464 许可口径、台账漂移核查、不臆造声明、红线自查。

## 二、验收证据（实测）

```
许可台账滚动核查卡_v11.md = 2278 字节
台账节选：
  Mini vMac / PCem / MAME / SIMH / Fuse / Snes9x·Mesen 均「待核实」，滚动保留
  hercules（QPL）、openmsx（GPLv2）、pc86box（GPLv2）保持「已核实」，不回退
  第四批首包 amstrad-cpc464 emulator=none，无需新增逐台待核实项
catalog_ref_check → REF-03 registry 1583 / 目录使用 1583（未使用 0），FAIL 0
id_registry --report → 台账 1583 条（A148/C505/E0/G421/M306/P203/X0）
```

## 三、遗留/未做

1. 6 项待核实许可仍未确证，未臆造「已核实」；
2. 未下载任何许可证文本（零联网零下载）；
3. BlackBerry 850 固件版权口径仅登记，未随附、未下载；
4. 模拟器清单与 registry 4 条口径差属其它信息侧，未代修。

## 四、漂移回写

任务书未预设包数，按实测登记「94 内容包/103 门禁」；352 后除 amstrad-cpc464 外无新包入闸，与原「无新包」预期一致，无其它漂移。
