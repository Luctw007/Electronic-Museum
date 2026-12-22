# 任务 101-B（01 线新账号 2/2）：手机厅首台 DynaTAC demo 帧存证

> 适用账号：01 线。前置：101-A。目标：验证 03 线刚入闸的 DynaTAC 8000X（定案表 #25、
> 演示向无模拟器）能从 demo 通道出帧——手机线第一台的引擎侧首证。

## 一、交付物（`D:\work\01\repo\`）

1. `python 01/scripts/launch_device.py --device dynatac-8000x --frames 3 --out 01/demo_out_cell`：
   预期 demo_mode → fake 演示直起 + 3 张 PNG；贴决策链与"帧存证"原文输出；
2. 若 device 未在注册表（包未 ready 或 id 不符）：贴 `launch_device` 的错误输出并
   改跑 `--device amiga500` 对照确认链路正常，然后在报告"待协清单"注明反馈 03 线；
3. 交付物含 `01/demo_out_cell/*.png` 与命令日志（demo_out 不入库，仅本地证据）。

## 二、验收

3 张 PNG 落盘（贴文件大小）；detection 链路输出原文。目标 ≤150 积分。

## 三、完成报告（`01/docs/TASK-101B_完成报告.md`，≤400 字，可与 101-A 合并）