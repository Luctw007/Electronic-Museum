# 任务 151（05 线）：famicom 包 annotations 增量 10 条（只增不改）

## 适用
- 账号：05（游戏机线）。轻量任务，单人账号闭环执行。

## 前置引用
- `D:\work\05\repo\content\famicom\annotations\annotations.json`（现存 annotations，当前约 10.5 KB——本任务"只增不改"的唯一改动对象）。
- `D:\work\05\repo\content\famicom\meta.json`（部件 / target 命名来源，新增条目 `target` 必须命中 meta 中真实存在的部件 id）。
- `D:\work\05\repo\content\famicom\encyclopedia.md`（史实依据，新增 `text` 不超出其表述，敏感数值标「需核实」）。
- `D:\work\05\repo\content\famicom\assemblies\MESHES.md`（网格清单，用于确认 target 部件是否存在）。

## 交付物
- `D:\work\05\repo\content\famicom\annotations\annotations.json`（在 `annotations` 数组**末尾新增 10 条**，每条为 `{"id","type","target","text","sources"}`，`sources` 一律留空数组 `[]`）。

## 验收
1. 新增 diff：报告贴 10 条新增 `id` / `target` / `text` 首句，证明为新增而非改动。
2. 只增不改：现存 annotations 条目一字未动，diff 只有 `+` 行、无 `-` / 修改行。
3. JSON 合法：`Get-Content ... | ConvertFrom-Json` 通过，`annotations` 数组条目 +10（如 60 → 70）。
4. id 唯一：10 条新 `id` 以 `famicom_` 为前缀、与现存 id 无冲突（幂等自测）。
5. 字数统计：报告贴 `text` 字段新增中文字符总数（≥ 600 字，兑现 report 字数统计）。
6. 文件大小：报告贴改动前后字节数（原 10548 B → 增后大小）。

## 约束 / 红线
- 只修改 `D:\work\05\repo` 内文件，不触碰仓库外任何文件。
- 永不下载 ROM / 二进制；本任务为纯 JSON 文本编辑。
- **只增不改**：不重写、不删改现存 annotations 条目与 `meta.json`。
- `sources` 一律留 `[]`，不编造出处；`target` 不存在时放弃该条并换 target。

## 预算
- 120 积分（轻量，10 条纯文本增量 + 幂等自测）。

## 完成报告
- 路径：`D:\work\05\repo\docs\TASK-151_完成报告.md`（300–500 字，附 diff、id 清单、字数、前后文件大小）。