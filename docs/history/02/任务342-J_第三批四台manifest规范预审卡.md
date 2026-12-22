# 任务342-J_第三批四台manifest规范预审卡（342-J · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 342-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
为第三批四台槽位（openmsx-msx2 / mini-vmac-macplus / 86box-pcxt / hercules）起草 manifest.json 字段预审清单（media_class / 入口 / 参数等），供点头后按第二批 SIMH 先例一步转正。预审不建正式 manifest。

## 二、前置
- D:\work\02\repo\docs\规范v0.5_槽位契约章草案.md（§二 manifest schema 全量、§2.4 device_class、§2.5 backend_type、§2.8 media_classes、§2.9 license 三件套）
- D:\work\01\repo\01\slots\README.md（只读：第三批真跑候选槽位预留表、manifest 字段当前实现版）
- D:\work\01\repo\01\docs\第三批真跑候选槽位预留_v1.md（只读，逐台字段与许可隔离口径）
- D:\work\02\repo\docs\emulators_registry.md（hercules/86box/mini-vmac 现状；注意现无 openmsx 条目）
- D:\work\02\repo\tools\validate\slot_check.py（先 --help 确认入口）

## 三、交付物
D:\work\02\repo\docs\第三批四台manifest预审_342J.md（新增，预审不建 manifest），四台逐字段预审表（slot_id / device_class / backend_type / module / binary_env / binary_hint / media_class / 入口与参数 / 许可三件套）：
- hercules-s370（IBM System/370）——device_class computer、backend_type dedicated（预留）、module null、HERCULES_BIN、third_party/hercules、media_class tape（[需核实]）、QPL 已核实（S/370 支持需核实）；
- openmsx-msx2（MSX2 FS-A1）——console、dedicated（预留）、OPENMSX_BIN、third_party/openmsx、cartridge（[需核实]）、GPLv2 已核实；
- mini-vmac-macplus（Macintosh Plus）——computer、dedicated（预留）、MINIVMAC_BIN、third_party/minivmac、disk（[需核实]）、GPL 需核实、ROM 路径需核实；
- 86box-pcxt（IBM PC XT）——computer、dedicated（预留）、EIGHTYSIXBOX_BIN、third_party/86box、disk（[需核实]）、GPLv2 已核实、BIOS ROM 路径需核实；
全部 media_class 标 [需核实]（转正时以 342-E/342-S 评审口径关闭）；另登记：emulators_registry 现无 openmsx 条目，转正时须补 registry 条目。

## 四、验收证据要求
预审表四台字段逐项与两份母本（预留方案卡 + slots README）一致，贴对照；
`python D:\work\02\repo\tools\validate\slot_check.py --help` → 记录入口与参数；若支持对样例 manifest 校验，跑仓库内既有样例并贴结论（不改 01 线任何文件）。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不建正式 manifest、不改 01 线文件、不注册槽位、不下载任何模拟器二进制。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-342-J_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
