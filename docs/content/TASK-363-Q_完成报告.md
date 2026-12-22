# TASK-363-Q 完成报告（内容包 README 模板 v6）

## 一、任务概述

执行 363-Q：把内容包 README 模板滚动到 v6。已读任务卡与母本 v5，另存新文件 v6，严格「只增不改」——v5 原文（一~六节全部正文、表格、示例）逐字保留，仅在 v5 之上新增 v6 增量。

## 二、交付物

- `docs/内容包README模板_v6.md`（新增，20173 字节），v5 母本未改动。
- 增量内容：①标题/抬头/§〇标题滚动为 v6；②§〇 新增「v5→v6 变更点」表 2 行；③§1.6.2 五件套占位盒阶段 README 要点（363-B Atari 400）；④§1.6.3 多件套占位盒转产真实网格 README 说明要点（363-F altair-8800）；⑤§六 自检清单新增 2 条（v6 标记）。

## 三、自证

字节数（Get-Item 实测）：**20173**。新增内容全部落地自本轮实产事实：Atari 400 五件套（case/keyboard/cartridge_slot/motherboard/ports，占位盒，validate 78 PASS/0 FAIL，同系共享研究卡 19_Atari800.md）；altair-8800 六件套转产真实网格（16 顶点/24 三角面，transform 重排、MESHES.md 四要素表、THIRD_PARTY 增 6 行「原创」，validate 84 PASS/0 FAIL、model_check MR-01~04 全过）。无来源史实/尺寸一律标「需核实」。

## 四、与任务书差异（漂移回写）

任务书表述「altair-8800 占位盒转产真实网格」未定件数；实际 altair-8800 为 6 装配（六件套），非五件套，模板中已按「六件套」如实表述，与 363-F 报告一致。另补入 `emulator=none` 时 `bios_guide_url` 写占位串的实产口径，属任务书「可补入」范围内的经验，非任务书要求项。

## 五、遗留/未做

- 未新建 `content/atari-400/README.md`、`content/altair-8800/README.md`（模板只作文档，不产包、不改任何现有包、不动 jsonl）。
- 未下载任何 ROM/BIOS/固件/二进制/贴图，仅清单级引用。
- 未做任何 git 操作（收口归统筹）。
- 未触碰 v5 母本原文件；input_map 七键枚举与 Atari 400 实产 meta 中 start/option/joy_* 键的对应关系未在模板中展开裁决，留待后续校验线核实。
