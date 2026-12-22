# TASK-368-B 完成报告（第四批产包续卡 · Atari 800XL）

## 一、任务概述

执行 368-B 第四批产包续卡：按「优先 Atari 8-bit 家族余款」选型，续产 Atari 800XL（目录 C-PC-000029）一台，五件套过闸并回填目录 done。

## 二、交付物

- `content/atari-800xl/` 完整内容包：meta.json、runtime.json、annotations/annotations.json、encyclopedia.md、THIRD_PARTY.md 五件套 + 5 个原创占位 glTF（case/keyboard/cartridge_slot/motherboard/ports，8 顶点/12 三角面）与 MESHES.md。
- 派生方式：从 atari-800 包复制后逐文件改写机型差异，共享研究卡 `hall-personal-batch2/19_Atari800.md`，不新建研究卡。
- 目录回填：`计算机大类_目录_v2.jsonl` 的 C-PC-000029 由 planned→done、device_id null→atari-800xl、research_doc null→hall-personal-batch2/19_Atari800.md，其余字段未动（1 条）。
- 完成报告即本文。

## 三、验收证据

- `validate.py content/atari-800xl` → **78 PASS / 0 FAIL**，退出码 0。
- 百科汉字数 **2676**（≥2500 参考线）；annotations 29 条（role 16 / flow 13），孤儿 0；证据号沿用家族 S139/S140，避免与第七批 S 段冲突。
- 机型差异已落 description/role/encyclopedia：1983 年、6502C、64KB、全行程键盘、两个手柄口、PBI 并行总线；THIRD_PARTY 采用「不下载、不随附、不内置 + 使用者自备」标准严格句（口径 A）。

## 四、与任务书差异（漂移回写）

- 任务书建议「按 02 线 allocate 前置清单选型，优先 Atari 8-bit 家族余款」。02 线 362-O 前置清单未列 800XL；本卡按优先级从句内目录 planned 的 Atari 8-bit 余款中选 800XL（C-PC-000029，家族最畅销型号），并在本报告回写。
- 五件套中的网格仍为原创占位盒，未做真实网格转产；任务书未要求，故如实登记。

## 五、遗留/未做

- 第四批其余 6 台（Nokia 5110、StarTAC、Manchester Mark 1、IBM 701、Osborne 1、TI-99/4A、Palm III 中未产者）仍待续；BlackBerry 850 仍待 01 线登记 + 用户点头。
- PBI 针脚、ROM 容量、首发价、销量、精确尺寸等标「需核实」；真实网格转产、01 侧 AABB 复验未做。
- 不下载 ROM/BIOS/二进制；不 allocate；不做 git，收口由统筹负责。

## 六、机型要点

Atari 800XL 与 400/800 同属 8 位家族：ANTIC 负责显示列表、GTIA 负责 256 色与精灵、POKEY 负责四声道与 I/O；800XL 以 64KB、全行程键盘、PBI 与双手柄口完成「游戏机→家用电脑」的均衡化。上述差异均写入 meta 的装配/组件 role、annotations 与百科正文，卡带介质、外接 CRT 与扬声器 sink 沿用家族口径。本包为第四批第 4 台过闸产物。目录回填后，planned 由 773 降至 772、done 由 38 升至 39，已由 368-G v6 实扫复核，计数与回填完全吻合。
