# 任务376-B_simh-hp2100 注册与 altair key 命名统一卡（376-B · 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 376-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

落地 373-T 新遗留：03 线转产 hp-2100 后 simh-hp2100 未注册进 EMULATORS；altair key 目前靠别名兜底、需 canonical 命名归一。补注册 simh-hp2100 并统一 altair key 命名。

## 二、前置（先读）

1. D:/work/03/repo/docs/373轮总览.md（新遗留原文）
2. D:/work/01/repo/01/gw/gateway.py（EMULATORS 字典）
3. D:/work/01/repo/01/gw/emulators/（simh_hp2100 模块，只读对照）

## 三、交付物

- [ ] D:/work/01/repo/01/gw/gateway.py（补注册 simh-hp2100 + altair key canonical 归一，最小改动）
- [ ] D:/work/01/repo/01/docs/simh_hp2100注册_376B.md（记录改动点 + 自检结果）
- [ ] 完成报告（见七）。

## 四、验收证据要求

自证：贴 gateway.py 改动 diff + EMULATORS 探针（simh-hp2100 与 altair canonical key 均 True）+ 贴 376B.md 字节数。

## 五、积分上限

≤ 240 积分。

## 六、红线

只改 D:/work/01/；不下载 ROM/BIOS/二进制/贴图；史实无来源标「需核实」；不擅自改 02 线 collect_index.py 与 registry（只读）；跨线改动写任务文档交归属线。

## 七、完成报告

路径 `D:/work/01/repo/01/docs/TASK-376-B_完成报告.md`（500-600 字；必须写「遗留/未做」段；交付物与任务书若有漂移在报告内回写）。
