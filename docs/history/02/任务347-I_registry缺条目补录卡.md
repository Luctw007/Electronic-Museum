# 任务347-I_registry缺条目补录卡（347-I · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 347-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
承接 342 轮遗留第 7 条与 342-N/342-J 已登记的缺口：为 emulators_registry 补录缺条目（openmsx + 第二批 SIMH 三台 simh-hp2100/simh-nova/simh-altair-8800）。只改 02 侧 emulators_registry 两份文件，不改 01 线、不注册槽位。

## 二、前置
- D:\work\02\repo\docs\emulators_registry.md（人类可读版，现 30 条）
- D:\work\02\repo\docs\emulators_registry.json（机器可读版）
- D:\work\02\repo\docs\模拟器清单同步_342N.md（342-N 差异清单：缺 openmsx、缺 simh-hp2100/nova/altair-8800 三条）
- D:\work\02\repo\docs\TASK-342-N_完成报告.md、TASK-342-J_完成报告.md
- D:\work\01\repo\01\slots\emulators\（只读实盘：7 个 manifest，含 simh-hp2100/simh-nova/simh-altair-8800 三台已转正 dry-run）
- D:\work\01\repo\01\slots\README.md（只读，第三批四台预留表）

## 三、交付物
修改 D:\work\02\repo\docs\emulators_registry.md + emulators_registry.json（两份同步，30 → 34 条）：
①补录 openmsx（GPLv2 已核实，MSX2 FS-A1，第三批 openmsx-msx2 槽位后端）；
②补录第二批 SIMH 三台——simh-hp2100（HP 2100）、simh-nova（Data General Nova）、simh-altair-8800（Altair 8800），三台已转正 dry-run、此前 registry 未同步；
③每条按既有 registry 字段形态登记（id/名称/许可/后端/槽位关联），不新造字段；
④在 md 内注明本次补录来源（342-N/342-J 差异清单）与同步日期。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0（佐证未动引用结构）；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → FAIL 0；
贴补录前后条数对比（30→34）与四条新条目字段摘录。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不改 01 线文件、不注册槽位、不建 manifest、不改 catalog registry.jsonl；openmsx 条目按 342-D「已核实 GPLv2」登记，不臆造未核实许可。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-347-I_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
