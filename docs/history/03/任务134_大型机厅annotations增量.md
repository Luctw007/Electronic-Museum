# 任务 134（03 线）：大型机厅老包 annotations 增量（每包 +8 条）

> 适用账号：03 线（设备内容包）。只增不改，补强大型机与小型机厅四台老包的注释覆盖。

## 一、适用

03 账号。目标：PDP-8、System/360、PDP-11、VAX 四台已完工老包的 annotations 各增量 +8 条（共 32 条），补上厅导语叙事锚点与部件级注释的空白，不回滚既有内容。

## 二、前置引用

- 研究卡（主锚点来源）：`D:\work\03\repo\docs\research\hall-mainframe\01_System360.md`、`02_PDP8.md`、`03_PDP11.md`、`04_VAX11.md`。
- 厅导语：`D:\work\03\repo\docs\research\hall-mainframe\08_展厅导语_v1.md`。
- 现有注释（只增不减的基线）：`content/pdp8/annotations/annotations.json`、`content/system360/annotations/annotations.json`、`content/pdp11/annotations/annotations.json`、`content/vax11/annotations/annotations.json`。
- 参照体例：`D:\work\03\repo\content\pdp8\annotations\annotations.json`（type=role / flow 等既有写法）。

## 三、交付物（均在 `D:\work\03\repo\` 下）

对以下四个文件各 +8 条（新增 id 唯一，不得改动/删除任何既有条目 id 与 text）：

1. `content\pdp8\annotations\annotations.json`
2. `content\system360\annotations\annotations.json`
3. `content\pdp11\annotations\annotations.json`
4. `content\vax11\annotations\annotations.json`

新增内容要求：优先覆盖「兼容机家族 / 小型机品类 / Unix 与 C 孵化 / 32 位虚拟寻址」等厅叙事节点的部件级注释，文风、字段对齐既有条目，无来源处标「需核实」。

## 四、验收（贴日志/证据）

- 逐包门禁：`python D:\work\01\repo\01\scripts\verify_all.py --only pkg:pdp8`、`--only pkg:system360`、`--only pkg:pdp11`、`--only pkg:vax11` 各全 PASS、FAIL 0。
- 每包贴 annotations diff：清楚显示「+8 新增」且「0 修改、0 删除」既有条目。

## 五、约束/红线

- 只修改 `D:\work\03\repo`；不下载 ROM/固件/二进制。
- 只增不改：既有注释条目一字不动，仅追加新 id。
- 新增文本史实有据；拿不准的标「需核实」。

## 六、预算

200 积分（中等量）。

## 七、完成报告

`docs/TASK-134_完成报告.md`（≤600 字）。