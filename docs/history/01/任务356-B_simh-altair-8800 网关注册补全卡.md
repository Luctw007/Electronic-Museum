# 任务356-B_simh-altair-8800 网关注册补全卡（356-B · 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 356-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

落地 353-P 新遗留：gw/emulators/simh_altair_8800.py 模块已存在但未注册进 EMULATORS 字典，导致 altair-8800 引用 simh-altair8800 但网关不识别。补注册并自检，解锁 altair-8800 真跑链路。

## 二、前置（先读）

1. D:/work/03/repo/docs/353轮总览.md（遗留第 1 条原文）
2. D:/work/01/repo/01/gw/emulators/simh_altair_8800.py（已存在模块，只读对照）
3. D:/work/01/repo/01/gw/gateway.py（EMULATORS 字典所在）

## 三、交付物

- [ ] D:/work/01/repo/01/gw/gateway.py（补注册 simh-altair8800 到 EMULATORS，最小改动）
- [ ] D:/work/01/repo/01/docs/simh_altair8800注册_356B.md（记录改动点 + 自检命令结果）
- [ ] 完成报告（见七）。

## 四、验收证据要求

自证：贴 gateway.py 改动 diff 节选 + EMULATORS 探针（simh-altair8800 in EMULATORS → True）+ 贴 356B.md 字节数。

## 五、积分上限

≤ 240 积分。

## 六、红线

只改 D:/work/01/；不下载 ROM/BIOS/二进制/贴图；史实无来源标「需核实」；不擅自改 02 线 collect_index.py 与 registry（只读）；跨线改动写任务文档交归属线。

## 七、完成报告

路径 `D:/work/01/repo/01/docs/TASK-356-B_完成报告.md`（500-600 字；必须写「遗留/未做」段；交付物与任务书若有漂移在报告内回写）。
