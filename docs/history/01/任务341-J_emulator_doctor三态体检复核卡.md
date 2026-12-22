# 任务341-J_emulator_doctor三态体检复核卡（341-J · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 341-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

实跑 emulator_doctor.py 三态体检（OK / MISSING / HINT），复核三台真跑二进制与网关自检状态，登记 8 槽位与第三批四台预留态，产出体检复核存证，为开馆预检与真跑判定提供机器证据。

## 二、前置（先读）

1. `D:\work\01\repo\01\scripts\emulator_doctor.py` —— 先跑 `--help`（体检项：mame/simh/stella 二进制、网关自检 17338 端口、ROM 提示、slot:* 行；`--json/--fix-check/--deploy-report` 参数）。
2. `D:\work\01\repo\01\docs\doctor_guide.md` —— 体检指南。
3. `D:\work\01\repo\01\docs\SLOT_DEPLOY-Guide-v0.1.md` —— 槽位部署口径。
4. `D:\work\01\repo\01\scripts\slot_loader.py` —— 8 槽位合并视图（内置 EMULATORS 4 + manifest 4 的合并口径，只读）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\emulator_doctor体检复核_341J.md`（新增 ≥1200 字节）：
  1. 体检输出登记表（mame_binary / simh_binary / stella_binary / gateway_self_test / rom_location_hint / slot:* 各项；各列：体检项/状态(OK|MISSING|HINT)/详情/处置）；
  2. 8 槽位登记（fake、fake-slot、mame-apple2、simh-pdp8、stella、simh-hp2100、simh-nova、simh-altair-8800——以 doctor 的 slot:* 行实际输出为准）；
  3. 第三批四台预留态登记（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt：未建 manifest、不入 doctor slot 列表，注明「待用户点头后登记」）；
  4. 部署就绪判定行转录（`部署就绪判定：三台真跑二进制 齐/缺 x · 介质目录已建 N 个`）；
  5. 贴输出尾部。
- [ ] `D:\work\01\repo\01\docs\TASK-341-J_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\emulator_doctor.py --help` → 贴用法段。
2. `python D:\work\01\repo\01\scripts\emulator_doctor.py` → 贴输出尾部（含部署就绪判定行）+ rc=0。
3. 自证：贴 8 槽位 + 预留态登记表节选 + 存证 md 字节数（>1200）。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；01 线任务书不含任何 git 条款。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-341-J_完成报告.md`（500-600 字；必须贴第 四 节每条命令原始日志与退出码；必须写「遗留/未做」段）。
