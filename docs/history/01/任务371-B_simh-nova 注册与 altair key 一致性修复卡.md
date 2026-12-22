# 任务371-B_simh-nova 注册与 altair key 一致性修复卡（371-B · 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 371-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

落地 368-T 新遗留：03 线转产 data-general-nova 后 simh-nova 未注册进 EMULATORS，且 altair key 不一致（引用名 vs 注册名）。补注册 simh-nova 并统一 altair key，解锁 nova 真跑链路。

## 二、前置（先读）

1. D:/work/03/repo/docs/368轮总览.md（新遗留原文）
2. D:/work/01/repo/01/gw/gateway.py（EMULATORS 字典）
3. D:/work/01/repo/01/gw/emulators/（simh_nova 模块，只读对照）

## 三、交付物

- [ ] D:/work/01/repo/01/gw/gateway.py（补注册 simh-nova + 统一 altair key，最小改动）
- [ ] D:/work/01/repo/01/docs/simh_nova注册_371B.md（记录改动点 + 自检结果）
- [ ] 完成报告（见七）。

## 四、验收证据要求

自证：贴 gateway.py 改动 diff + EMULATORS 探针（simh-nova 与 altair key 均 True）+ 贴 371B.md 字节数。

## 五、积分上限

≤ 240 积分。

## 六、红线

只改 D:/work/01/；不下载 ROM/BIOS/二进制/贴图；史实无来源标「需核实」；不擅自改 02 线 collect_index.py 与 registry（只读）；跨线改动写任务文档交归属线。

## 七、完成报告

路径 `D:/work/01/repo/01/docs/TASK-371-B_完成报告.md`（500-600 字；必须写「遗留/未做」段；交付物与任务书若有漂移在报告内回写）。
