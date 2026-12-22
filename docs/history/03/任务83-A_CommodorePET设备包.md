# 任务 83-A（03 线）：Commodore PET 2001 设备包（个人机厅第十台 · 1977 三杰收官）

> 适用账号：03 线。前置：73-A（Atari ST）、78-A（TRS-80 Model I）。目标：1977 个人电脑
> 三杰的最后一台——Commodore PET 2001 入馆后，"Apple II / TRS-80 / PET"三元组齐整，
> 正是个人机厅"互不兼容年代"叙事的第一块奠基石。**本轮 03 单任务（积分控制轮）。**

## 一、交付物（`D:\work\03\repo\content\pet2001\`）

1. research 简报（挂 docs/research/）：PET 2001 史实（磁带机/小键盘/内置 BASIC）、
   尺寸依据标「需核实」、模拟器方案（VICE xpet 驱动或 MAME pet 驱动二选一注明许可需核实，
   槽位 dedicated 预留，**不下载二进制**）;
2. 内容包按 v0.6.2（含本轮 82-B 反链义务）：meta.json（category=personal-computer，
   era=1977）/ runtime.json（demo_mode 起步）/ assemblies 占位盒 6 件（一体机身壳、
   cassette 磁带机、键盘、主板 6502、CRT 监视器、电源）/ annotations ≥30 条
   （含"三杰同台 1977"叙事锚点）/ encyclopedia ≥2500 字 / THIRD_PARTY 三件套;
3. 目录联动：`计算机大类_目录_v2.jsonl` 追加条目（id 唯一、路径三级、
   status=done、device_id=pet2001）——**本轮新义务：反链回填随包交付**；
4. 02 线校验器自跑 0 FAIL + catalog_ref_check 对 pet2001 无 REF 违规。

## 二、验收

validate 输出贴报告（FAIL 0）；glTF 节点名与 node_id 一一对应；目录反链当天闭环。
目标 ≤350 积分（大件）。

## 三、完成报告（`docs/TASK-83A_完成报告.md`，≤700 字）