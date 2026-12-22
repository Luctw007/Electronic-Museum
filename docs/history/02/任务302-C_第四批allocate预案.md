# 任务 302-C（02 线）：第四批 allocate 预案

> 编号：TASK-302-C · 所属：02 目录/规范线 · 本轮 02 线共 20 个子任务。
> 背景：第四批候选 10 台产包未定案；参照第三批 allocate 预案（267-A）为第四批 10 台先行产出 id 分配预案（device_id + 目录 id + 执行清单），BlackBerry 850 目录缺失如实标注。**纯文档预案，不 allocate、不改 jsonl。**

## 1. 适用账号
02 执行账号。只改 `D:\work\02\`。

## 2. 前置（逐一读）
1. `D:\work\02\repo\docs\第三批allocate预案_v1.md` —— allocate 预案母本（id 命名规则 + 分组 + 执行清单）。
2. `D:\work\02\repo\docs\第四批目录条目核对_v1.md` —— 10 台候选目录条目现状（BlackBerry 850 缺失）。
3. `D:\work\02\repo\tools\index\id_registry.py` —— id 分配规则（id = 大类码-中分类码-6 位序号）。

## 3. 交付物
- [ ] `D:\work\02\repo\docs\第四批allocate预案_v1.md`：①9 台在册台 device_id + 目录 id 续接预案表（各前缀最大号实算 +1，逐台对账不撞号）；②BlackBerry 850 缺失行（如实标「待 03 线补录或调整代表机」）；③目录归属预案（计算机大类 v2 / 通讯与移动 v3）；④allocate 执行清单（用户点头 + 01 登记后才执行，本任务不执行）；⑤依赖声明（点头前不 allocate）。
- [ ] 静态验收：id 命名 `^[a-z0-9]+(-[a-z0-9]+)*$` 全部合规 + 与 47 包 device_id 无冲突。
- [ ] `D:\work\02\repo\docs\TASK-302-C_完成报告.md`。

> 边界：纯文档预案；不 allocate、不改任何目录 jsonl、不改 01/03/05 线、不产包。

## 4. 验收（贴日志+退出码）
PowerShell 于 `D:\work\02\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 55/55 或更高全 PASS、rc=0。
2. `py -3.7 D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0、rc=0。
3. 交付物自证：贴 9 台续接序号表 + BlackBerry 850 缺失行 + 无冲突对账声明 + 字节数（>1500）。
4. 改动清单自证：只新增 2 份 md，未改他线。

## 5. 红线
零联网、零下载；不 allocate、不改目录 jsonl、不产包；id 命名以仓库规范 + 47 包实账为准，未臆造撞号结论；BlackBerry 850 缺失如实标注不补造；只改 02 目录；完成报告 500–600 字（不含日志块）；不含 git/代理/PAT/推送条款。

## 6. 积分预算上限
≤ 240 积分（实际按轻量 25–40 积分口径执行）。

## 7. 完成报告路径
`D:\work\02\repo\docs\TASK-302-C_完成报告.md`（含交付物清单、每条命令日志与退出码、「与任务书的漂移」）。

## 8. 自包含说明
本任务含全部执行上下文：账号、三份前置、交付物与边界、四条验收命令、红线、积分、报告路径齐备。接棒账号只读本文即可执行；不一致处以仓库实际为准并在漂移节回写。
