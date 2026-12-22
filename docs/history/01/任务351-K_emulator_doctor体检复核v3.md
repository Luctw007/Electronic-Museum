# 任务351-K_emulator_doctor体检复核v3（351-K · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 351-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

346-M v2 的滚动（v3）：复跑 `emulator_doctor.py` 三态体检，复核 8 槽位模拟器状态与部署就绪判定，滚动三台真跑二进制就位状态。产出「emulator_doctor 体检复核 v3」存证卡。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\emulator_doctor体检复核_346M.md` —— 346-M v2 母本（三态 + 8 槽位 + 部署就绪判定）。
2. `D:\work\01\repo\01\scripts\emulator_doctor.py` —— 体检脚本（复跑）。
3. `D:\work\01\repo\01\docs\真跑launch前置检查表_v3.md` —— 三台二进制就位状态参照。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\emulator_doctor体检复核_351K.md`（v3 滚动，母本 346M）：
  1. 三态体检结果表（8 槽位 × 就位/缺失/降级三态 + 部署就绪判定）；
  2. 三台真跑（MAME apple2 / SIMH pdp8 / Stella 2600）二进制就位状态滚动；
  3. 若有新槽位或状态变化，如实登记。
- [ ] `D:\work\01\repo\01\docs\TASK-351-K_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\emulator_doctor.py` → 贴三态体检输出尾部与退出码（若 doctor 有 --help 则先贴 --help 确认入口）。
2. 自证：贴 `emulator_doctor体检复核_351K.md` 三态体检结果表节选。

## 五、积分上限

≤ 240 积分（体检复核卡，实际按 25-40 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责，本线不做任何 git 操作；不改 emulator_doctor.py，不代装二进制。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-351-K_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段）。
