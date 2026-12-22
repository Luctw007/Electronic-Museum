# 任务 168-B（03 线）：annotations 深度补强 —— 9 台老包 flow 讲解补齐到 ≥10

> 适用账号：03 线（内容线：黎明厅 / 大型机小型机 / 个人机 / 手机厅设备包与三级目录）。
> 本轮主题：**内容深度补强（可拆解 / 讲解标注层）**，不做新设备包。承接 163-B 后，把已入库 31 台内容包的 annotations 配齐到「可展示水平」。

---

## 一、适用账号

03 线执行账号。目标一句话：**对 9 台 flow 讲解数低于「done 标杆（flow ≥10）」的老包，只增不改地把 flow 讲解补到 ≥10 条，使严重短板清零、全馆讲解覆盖率对齐 163-B 对标口径。**

只增不改。不新增设备包、不删改任何既有注解条目、不碰目录 jsonl。

---

## 二、前置（必须先读，绝对路径）

1. `D:\work\03\repo\content\<id>\annotations\annotations.json`（9 台，见 §三清单）—— 增补基线，逐条看清既有 id/target/type 写法。
2. `D:\work\03\repo\content\next\annotations\annotations.json` —— **体例标杆**（role + flow 混排、flow 用 `type:"flow"` + `target` 复用已存在节点或 `whole`）。
3. 各厅研究卡（事实来源）：`D:\work\03\repo\docs\research\hall-dawn\`（ENIAC/EDSAC/EDVAC）、`hall-mainframe\`（PDP-8）、`hall-personal\`（BBC Micro）、`hall-personal-batch2\`（C64/IBM 5150/Amiga 500/Atari ST）。
4. `D:\work\03\repo\docs\镇馆之宝30台定案表_v1.md` —— 保证 flow 叙事不偏离定案"为何镇馆"口径。
5. `D:\work\03\repo\docs\TASK-163-B_完成报告.md` —— 确认「flow ≥10」为 done 标杆出处。
6. `D:\work\03\repo\docs\catalog\目录版本治理条款_v1.md` —— 本轮含「目录版本唯一性」复查条款（虽不碰目录，仍按条责复测）。
7. 校验规则：`D:\work\02\repo\docs\CONTRIBUTING.md`（annotations 六件齐口径）与 `D:\work\02\repo\docs\TASK-02_完成报告.md`（R-018 引用存在 / R-061 role 含「在整机」/ R-062 role 字数 20–200 / R-005 schema 校验）。

---

## 三、交付物（均在 `D:\work\03\repo\` 下，均「只增不改」）

对以下 **9 个** annotations.json 各追加 flow 条目，使该包 `type:"flow"` 条目总数 ≥10：

| 包（device_id） | 现状 flow 计数 | 需新增 | 目标 |
|---|---|---|---|
| eniac | 2 | +8 | 10 |
| edsac | 3 | +7 | 10 |
| edvac | 0 | +10 | 10 |
| bbcmicro | 2 | +8 | 10 |
| commodore64 | 2 | +8 | 10 |
| ibm5150 | 2 | +8 | 10 |
| pdp8 | 9 | +1 | 10 |
| amiga500 | 9 | +1 | 10 |
| atari-st | 9 | +1 | 10 |

文件路径（相对 `D:\work\03\repo\`）：
1. `content\eniac\annotations\annotations.json`
2. `content\edsac\annotations\annotations.json`
3. `content\edvac\annotations\annotations.json`
4. `content\bbcmicro\annotations\annotations.json`
5. `content\commodore64\annotations\annotations.json`
6. `content\ibm5150\annotations\annotations.json`
7. `content\pdp8\annotations\annotations.json`
8. `content\amiga500\annotations\annotations.json`
9. `content\atari-st\annotations\annotations.json`

**新增 flow 写作铁律（防门禁 FAIL）**：
- 每条 `type:"flow"`、id 全局唯一（包内不撞既有 id）；复用包内已有 target（优先 `whole`，或该包 role 注解已证存在的节点 id），**不要引入未经 glTF/depth_model 证实的新 target**（否则 R-018 引用存在会 FAIL）。
- 叙事优先覆盖定案「为何镇馆」锚点：eniac（首台通用电子计算机+女性程序员）、manchester-baby 除外、edsac（首台实用+首个计算机游戏）、edvac（冯·诺依曼报告）、pdp8（首台商用小型机）、bbcmicro（英国教育机+ARM 摇篮）、c64（史上最畅销+芯片音乐）、ibm5150（开放架构/兼容机）、amiga500（多媒体先锋）、atari-st（MIDI 音乐标配）。
- 字段体例对齐 `next` 包：`{"id": "...", "type": "flow", "target": "...", "text": "……"}`；无来源事实标「需核实」，禁止占位符文本。
- **除新增条目外，任何既有条目的 id 与 text 一字不动**；若某包 flow 实际已 ≥10，该包判「零动作」并在完成报告说明，不凑数。

> manchester-baby 为脚手架（无 encyclopedia、不计正式台数），本轮不纳入。

---

## 四、验收（必须贴日志）

1. **逐包门禁（9 台逐台，全部 0 FAIL）**：
   ```
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:eniac
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:edsac
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:edvac
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:bbcmicro
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:commodore64
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:ibm5150
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:pdp8
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:amiga500
   python D:\work\01\repo\01\scripts\verify_all.py --only pkg:atari-st
   ```
   每台贴输出：PASS 计数 / FAIL 0。

2. **只增不改举证**：每台贴 annotations diff，清楚显示「新增 +N 条、0 修改、0 删除」。

3. **flow 计数自查表**：列 9 台增补后 `type:"flow"` 条数（均 ≥10），并注明增补前后对比。

4. **目录版本唯一性复查（163-A 条款义务）**：
   ```
   python D:\work\01\repo\01\scripts\catalog_ingest.py --from-work --gate
   ```
   贴输出：无重复 id、FAIL 0、活跃版本仍「计算机 v2 + 通讯 v3」唯一。

---

## 五、约束 / 红线（永不可违反）

- 只修改 `D:\work\03\repo` 内上述 9 个 annotations.json，不碰其它包、不碰目录 jsonl、不碰 01/02/04/05 线。
- 只增不改：既有注解 id 与 text 一字不动，仅追加新 id。
- 不下载 ROM / 固件 / 二进制 / 版权文件。
- 史实有据：参数、年代、许可拿不准的一律标「需核实」，不编造。
- 新增 flow 的 target 必须是已证实存在节点（复用 role 已用 target 或 `whole`），禁止凭空造节点。
- 禁止低质产出：每条 flow 须是完整成句的讲解，非"已拆""待补"式占位。

---

## 六、积分预算上限

**300 积分**（约 52 条 flow 注解增量 + 9 次 pkg 门禁复验）。超支即停，向统筹报备；若某包已达标按零动作计，可相应下修实际消耗。

---

## 七、完成报告路径

`D:\work\03\repo\docs\TASK-168-B_完成报告.md`（≤600 字，含 9 台逐包门禁日志原文 + 9 台「只增不改」diff 摘要 + flow 计数自查表 + 目录版本唯一性结论）。

---

## 八、接棒自包含说明

接棒的新账号**只读本文件即可执行**：9 台清单、现状 flow 计数、需增条数、目标值已在 §三 表列全；写作铁律（target 复用 / 只增不改 / 体例对标 next 包）已固化；验收命令全部指向绝对路径；红线与预算已封口径；体例标杆文件路径（next 包）已给出，无需再翻其它任务文档。