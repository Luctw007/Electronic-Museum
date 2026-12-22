# 任务346-M_emulator_doctor体检复核v2（346-M · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 346-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

341-J 的滚动复核（v2）：实跑 `emulator_doctor.py` 三态体检（OK/MISSING/HINT），复核三台真跑二进制与网关自检状态，登记 8 槽位与第三批四台预留态。只体检复核存证，不下载/代装二进制与 ROM。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\emulator_doctor体检复核_341J.md` —— 本卡 v1 母本（体检输出登记表 + 8 槽位 + 第三批四台预留态）。
2. `D:\work\01\repo\01\scripts\emulator_doctor.py` —— 体检脚本（只读/复跑）。
3. `D:\work\01\repo\01\docs\真跑launch前置检查表_v2.md` —— 三台二进制就位口径参照。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\emulator_doctor体检复核_346M.md`（v2 滚动，母本 emulator_doctor体检复核_341J.md）：
  1. 体检输出登记表（mame_binary / simh_binary / stella_binary / gateway_self_test / rom_location_hint / slot:* / slot_media_dirs 逐项状态与处置）；
  2. 8 槽位登记（fake、fake-slot、mame-apple2、simh-pdp8、stella、simh-hp2100、simh-nova、simh-altair-8800；三台真跑二进制就位、第二批三槽 MISSING）；
  3. 第三批四台预留态登记（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt 未建 manifest、不入 doctor slot 列表，注明「待用户点头后登记」）；
  4. 部署就绪判定行转录（「汇总：N 项，M 项阻断（MISSING/FAIL）」「部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个」+ RC=0）。
- [ ] `D:\work\01\repo\01\docs\TASK-346-M_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\emulator_doctor.py` → 贴体检输出登记表 + 部署就绪判定行 + `RC=0`（原始输出）。
2. 自证：贴 `emulator_doctor体检复核_346M.md` 的体检输出登记表节选。

## 五、积分上限

≤ 240 积分（实跑体检复核卡，实际按 25-40 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；不下载、不代装、不代编译二进制与 ROM（红线 FR-E3）。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-346-M_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段）。
