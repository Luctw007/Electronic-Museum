# 任务347-R_第三批四台manifest预审卡v2（347-R · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 347-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
接 342-J 滚动：在 347-E media:none 语义定稿、347-K 槽位契约 v0.5 定稿后，滚动第三批四台 manifest 字段预审清单（关闭/复核 media_class 待核实项口径）。预审不建正式 manifest。

## 二、前置
- D:\work\02\repo\docs\第三批四台manifest预审_342J.md（342-J 产物）
- D:\work\02\repo\docs\TASK-342-J_完成报告.md
- D:\work\02\repo\docs\规范v0.5_槽位契约章定稿.md（347-K 产物，若已出）
- D:\work\02\repo\docs\规范增补_v0.6.4.md（347-F 产物，掌机固化 ROM 红线联动，若已出）
- D:\work\01\repo\01\slots\README.md（只读：第三批真跑候选槽位预留表、manifest 字段当前实现版）
- D:\work\02\repo\docs\emulators_registry.md（347-I 补录后含 openmsx 条目，若已出）
- D:\work\02\repo\tools\validate\slot_check.py（先 --help 确认入口）

## 三、交付物
D:\work\02\repo\docs\第三批四台manifest预审_347R.md（新增，滚动 v2，预审不建 manifest），四台逐字段预审表（slot_id / device_class / backend_type / module / binary_env / binary_hint / media_class / 入口与参数 / 许可三件套）：
- hercules-s370——device_class computer、backend_type dedicated（预留）、module null、HERCULES_BIN、third_party/hercules、media_class tape（[需核实]）、QPL 已核实（S/370 支持需核实）；
- openmsx-msx2——console、dedicated（预留）、OPENMSX_BIN、third_party/openmsx、cartridge（[需核实]）、GPLv2 已核实；registry 已补 openmsx 条目（347-I）；
- mini-vmac-macplus——computer、dedicated（预留）、MINIVMAC_BIN、third_party/minivmac、disk（[需核实]）、GPL 需核实、ROM 路径需核实；
- 86box-pcxt——computer、dedicated（预留）、EIGHTYSIXBOX_BIN、third_party/86box、disk（[需核实]）、GPLv2 已核实、BIOS ROM 路径需核实；
滚动更新：media_class [需核实] 项按 347-E/347-F media:none 语义与 ROM 红线口径复核（四台均为有介质模拟器，不适用 media:none 断言，维持 [需核实] 待转正关闭）；openmsx registry 缺口已勾销。

## 四、验收证据要求
预审表四台字段逐项与两份母本（预留方案卡 + slots README）一致，贴对照；
`python D:\work\02\repo\tools\validate\slot_check.py --help` → 记录入口与参数；若支持对样例 manifest 校验，跑仓库内既有样例并贴结论（不改 01 线任何文件）。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不建正式 manifest、不改 01 线文件、不注册槽位、不下载任何模拟器二进制。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-347-R_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
