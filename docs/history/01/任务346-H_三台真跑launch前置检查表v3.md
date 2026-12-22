# 任务346-H_三台真跑launch前置检查表v3（346-H · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 346-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

341-R v2 的滚动（v3）：复核三台真跑（MAME apple2 / SIMH pdp8 / Stella 2600）launch 链前置条件，更新「用户侧前置检查表」到 v3，并复证决策链口径（二进制就位 → 真实后端）。三台实测仍待用户装二进制，本卡只复核不代装。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\真跑launch前置检查表_v2.md` —— 本卡 v2 母本（三台×用户侧前置检查表 + 决策链口径）。
2. `D:\work\01\repo\01\docs\TASK-341-R_完成报告.md` —— 341-R 漂移与 WMIC 拦截遗留细节。
3. `D:\work\01\repo\01\scripts\launch_device.py`、`launch_lib.py`、`realrun_launch_check.py` —— 决策链与检查脚本（只读/复跑）。
4. `D:\work\01\repo\01\docs\emulator_doctor体检复核_341J.md` —— 三台二进制就位状态参照。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\真跑launch前置检查表_v3.md`（v3 滚动，母本 v2）：
  1. 三台 × 用户侧前置检查表（二进制就位 / ROM·介质就位 / 网络配置无关 / 判定）；
  2. 决策链口径（二进制就位 → 真实后端；未就位 → 直起拒绝 / EMULATOR_BINARY_MISSING + doctor 指引）；
  3. WMIC 拦截注记滚动——341-R 登记 realrun_launch_check.py 因 WMIC.exe 黑名单拦截未能复跑，本轮若仍拦截则如实登记，若已放开则补跑并转录；
  4. 声明（01 线不下载/代编译/代放置二进制与 ROM）。
- [ ] `D:\work\01\repo\01\docs\TASK-346-H_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. 三台决策链干跑：`python D:\work\01\repo\01\scripts\launch_device.py --device apple-ii --dry-run`、`--device pdp8 --dry-run`、`--device atari-2600 --dry-run` → 各输出「决策: 槽位 X 二进制就位 → 真实后端（管线待后端实现）」+ rc=0（贴原始输出）。
2. `python D:\work\01\repo\01\scripts\realrun_launch_check.py --help` → 若仍被 WMIC 黑名单拦截，如实登记（注明环境侧拦截非脚本失败）；若放开则补跑三台检查。
3. 自证：贴 `真跑launch前置检查表_v3.md` 检查表节选。

## 五、积分上限

≤ 240 积分（复核+决策链干跑卡，实际按 30-50 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；不下载、不代编译、不代放置二进制与 ROM（红线 FR-E3）。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-346-H_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段，含 WMIC 拦截滚动结论）。
