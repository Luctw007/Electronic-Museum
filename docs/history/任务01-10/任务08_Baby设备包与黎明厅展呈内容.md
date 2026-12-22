# 任务 08（续 03 线）：Manchester Baby 设备包正式生产 + ENIAC 展呈包 + CRT 电视厅展陈脚本全量

> 适用账号：继续 03 线的账号（本文件夹 03 的计算机黎明厅线）。前置任务 TASK-03 已完成（hall-dawn 八份调研全量产出）。
> 本任务为 **≥500 积分高强度任务**：产出的是"成品级全文内容"（百科卡/标注文案/动画分镜/旁白稿），不是大纲。**中文正文总量下限 12,000 字**。

## 一、背景

03 线调研已给出明确结论：Manchester Baby（SSEM）可用 davidpsharp/baby（GPL-3.0）内嵌运行，建议排期第一；ENIAC 走静态 + 板级组合体 + 动画；CRT 电视厅由原理动画承载。本任务把调研转成**可直接入库的设备内容包**与**成品展呈文案**。生产过程按 02 线《内容包规范 v0.1》（若 02 线已产出 v0.2 则按 v0.2，并在报告中说明采用版本）。

## 二、前置阅读（必须逐份读完）

1. `C:\Users\Luctw\Desktop\work001\03\repo\docs\research\hall-dawn\` 下 `00_调研总览.md`、`04_ManchesterBaby.md`、`01_ENIAC.md`、`05_CRT电视原理厅.md`、`06_模拟器与演示可行性汇总.md`、`07_证据包索引.md`、`08_完成报告.md`（其余两份也建议通读）
2. `C:\Users\Luctw\Desktop\work001\02\repo\docs\内容包规范_v0.1.md`（v0.2 若已产出则读之）+ `02\repo\content\test-device\`（合法包样板，含手工 glTF 写法）
3. `C:\Users\Luctw\Desktop\work001\02\repo\tools\validate\validate.py` 用法（本任务必须用它跑通自己的包）

## 三、交付物清单（落盘于 `03\repo\`）

| # | 位置 | 量级要求 |
|---|---|---|
| 1 | `content/manchester-baby/` 完整设备包 | 见 §四 Part A；含手工合法 glTF 占位；**validate 运行 0 FAIL（日志入报告）** |
| 2 | `content/eniac/` 完整展呈包（静态） | 见 §四 Part B；百科卡全文 ≥2500 字；validate 0 FAIL |
| 3 | `docs/research/hall-dawn/CRT展陈脚本_v1.md` | 旁白稿全文 ≥1800 字 + 逐镜头分镜表 + 演示流程脚本（见 §四 Part C） |
| 4 | `docs/TASK-08_完成报告.md` | 见 §七 |

## 四、详细任务分解

### Part A — Manchester Baby 设备包（`content/manchester-baby/`）
1. **meta.json**：按规范全字段；`category: early-computer`、`era: 1948`；`version: 1.0.0`；`spec_version` 随所用规范；`sources[]` 引用 03 线 07 章证据索引条目（逐条填入四档授权 + URL + accessed_at）。
2. **assemblies 装配层级 JSON**（≥4 层，参照 03 线 04 章 (d) 节）：整机（机架总成）→（CRT 存储管单元、控制单元、累加器单元、存储/面板等）→ 电路板/模块 → 关键器件（Williams 管、阴极射线管、开关面板）；每层 `transform` 用合理近真数值（单位米）；**每个装配体配一条 role 标注目标**。
3. **annotations.json 全量文案**（成品级，所有文案 20–200 字、非根装配体必含「在整机」、禁未定标记——不确定项进报告开放问题）：
   - 每装配体 1 条 role（原理：作用 + 关键点）；
   - 整机 2 条 flow（"程序如何进入存储"、"取指-执行-回写"数据流图文）；
   - 1 条 anim（L4 级：Williams 管存储读写动画——镜头/箭头/高亮/解说词逐键全量，见 03 线 04 章 (f) 节底稿）；
   - 关键器件（存储管、CRT 屏）各 1 条 role + 关联 component 定义。
4. **runtime.json**：`emulator: {name: "davidpsharp-baby", version: "[需核实在报告]", license: "GPL-3.0"}` 结构按规范；`input_map`：面板开关（32 位字拨键）命名集合 + 启停按钮；`sinks: ["internal_crt_display", "led", "speaker"]`；`bios_required: false`；`media_hint: []`。
5. **meshes/**：≥3 个手工编写的合法 glTF（占位盒即可，参照 test-device 的 mainboard.gltf 写法；每个 glTF 的节点命名 = node_id）+ 说明文件 `MESHES.md`（每个网格将来替换时的目标外观与尺寸依据，引用 03 线资料条目）。
6. **THIRD_PARTY.md**：资料来源逐行（davidpsharp/baby、billp.org、复刻机团队等，四档分档 + URL + 日期）。
7. **运行验证**：`python C:\Users\Luctw\Desktop\work001\02\repo\tools\validate\validate.py C:\Users\Luctw\Desktop\work001\03\repo\content\manchester-baby` → 必须 PASS 全绿 + 退出码 0，日志原文入报告；出现 FAIL 逐条修复并记录迭代。

### Part B — ENIAC 展呈包（`content/eniac/`，静态展示）
1. **百科卡全文**（≥2500 字成品文案，玩家视角）：1946 年、Moore 学院、1.8 万真空管量级、十进制累加器、函数表、主程序器、women programmers（Jean Jennings 等六位）、弹道计算；参数表逐项（来源编号引用 03 线 01 章）。
2. **装配树 JSON**：按 03 线建议的"板级组合体"策略落地——顶层 8–10 个组合体单元（累加器×N 用实例化思路、函数表、乘法器、除法/开方器、主程序器、IBM 打孔卡单元等）；**选 1 个"教学解剖单元"（建议：单个累加器）拆到器件级**（十进位环、脉冲电路、氖灯显示、管座）；每节点 role 文案成品级。
3. **annotations**：整机框图 flow（程序 vs 数据两条总线）、主程序器脉冲流 anim（分镜：脉冲从主程序器发出 → 依次点亮累加器 → 进位到下一环，逐镜头含时长/解说词）、教学解剖单元 role 全集。
4. **runtime.json**：`emulator: {available: false}` 结构 + `demo_mode: principle-animation`（演示模式标注，字段名按所用规范；如无此字段写进报告开放问题）。
5. **THIRD_PARTY.md + validate 0 FAIL**（同 Part A 要求）。

### Part C — CRT 电视厅展陈脚本（`docs/research/hall-dawn/CRT展陈脚本_v1.md`）
1. **旁白稿全文**（≥1800 字，从"声音如何变成电流 → 电流如何变成光"的广播链路讲起，逐展板成段，每段标注对应 03 线 05 章的关键机制）；
2. **扫描原理动画分镜全量**：水平扫描 / 垂直扫描（场）/ 回扫消隐 / 隔行扫描 四支动画，每支逐镜头表（编号/时长秒/画面内容/箭头/高亮/解说词全文）；
3. **信号注入演示流程脚本**：步骤级全文（操作者站在电视旁按步骤操作：接发生器 → 调出测试卡 → 玩家看到屏幕亮起灰阶/彩条 → 调整旋钮互动点列举，含每一步的 UI 反馈文案）；
4. **灯光与观展动线建议**（2–3 屏段落），并列举可与游戏机厅联动的接口（电视作为外接 Sink 的预留说明）。

### Part D — 完成报告（§七）

## 五、消耗保障与反偷懒条款

1. **全文成品级**：百科卡/文案/分镜/旁白稿都是可直接入库的全文，禁止大纲、要点式、省略号、占位。
2. **字数下限**：中文正文总量 ≥12,000 字；报告尾部必须附各文件字数统计表，不足则继续扩充（每个分镜镜头写满、每条 role 写满、旁白逐展板写满）。
3. **来源纪律**：正文引用的每个事实标注 [Sxx]，沿用 03 线 07 章的编号体系；新增来源在 THIRD_PARTY.md/07 章体系内登记；「需核实」内容只进报告开放问题，不得进文案。
4. **验证强制**：两个设备包都必须跑 02 线的 validate 并 0 FAIL；修复迭代记录 ≥2 轮。
5. glTF 只允许占位盒手写，禁止伪造复杂几何；每个 glTF 附目标说明。

## 六、红线

- 不下载任何模拟器源码/二进制/ROM（只写配置与接入说明）；不贴版权图片与文章原文。
- 生产顺序严格按 Part A → B → C；每部分完成先自检字数与 validate 再进入下一部分。
- 与 07 线的分工：07 只生成 manchester-baby 的**空骨架**（若存在同名骨架目录，在其基础上填内容而不是删除重建——先读 07 线目录说明，冲突时保留两线产出并写进报告）。

## 七、完成报告格式（`docs/TASK-08_完成报告.md`）

1. 交付物清单 + 字数统计表；
2. validate 运行日志原文（两个包）+ 修复迭代记录；
3. 与 03 线调研的差异与决策清单（哪条调研结论被修改/落实/搁置及理由）；
4. 采用规范版本说明 + 与规范的出入清单；
5. 开放问题与「需核实」清单（不得位于文案中）；
6. 给下一步（06 线接线、09 线交互）的输入说明。