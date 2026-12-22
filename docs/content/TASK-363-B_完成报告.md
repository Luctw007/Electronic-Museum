# TASK-363-B 完成报告（第四批产包续卡 · Atari 400 试产）

## 一、任务概述

执行 363-B：按 Atari 800 样板继续第四批试产，Atari 400 五件套过闸，本轮产包仅此 1 台（第四批第 3 台）。

## 二、交付物

- `content/atari-400/` 五件套（新增）：`meta.json`、`runtime.json`、`encyclopedia.md`、`THIRD_PARTY.md`、`annotations/annotations.json`、`assemblies/`（case/keyboard/cartridge_slot/motherboard/ports 5 个 glTF + MESHES.md）。
- 目录回填：`计算机大类_目录_v2.jsonl` 中 `C-PC-000026`（Atari 400）→ `status=done`、`device_id=atari-400`、`research_doc=hall-personal-batch2/19_Atari800.md`。

## 三、验收证据

- `validate.py atari-400`：**78 PASS / 0 FAIL**（R-042 三角面 12、R-090 网格节点名对应、R-060 标注无未定标记等全过）。
- 口径对齐：完全按 29_Atari800产包口径卡执行，`emulator=none`、`media_hint=cartridge`、6 装配（whole + 5 gltf 占位盒）。
- 与 Atari 800 的差异已落实：Atari 400 为入门版，`keyboard` 改薄膜式键盘（membrane_keyboard 注解）、`ram` 改 4KB 起步、description 定位入门版、encyclopedia 主打「同芯片高低搭配」叙事，2563 汉字（≥2500 参考线，经 363-L 质检复跑补足）。

## 四、与任务书差异（漂移回写）

- 任务书交付物为「五件套 + 回填 1 条」，实际为完整六件结构（meta/runtime/encyclopedia/THIRD_PARTY/annotations + 5 gltf assemblies + MESHES），与 Atari 800 样板体例一致；回填 1 条（C-PC-000026）符合任务书。
- `research_doc` 指向 `hall-personal-batch2/19_Atari800.md`（Atari 400 与 800 同系、共用研究卡），未新建 Atari 400 独立研究卡。

## 五、遗留/未做

- 网格为原创占位盒（8 顶点/12 三角面），真实楔形机身 + 薄膜键盘网格未建模，待产图/建模线执行。
- 未下载任何 Atari OS ROM / 卡带镜像 / 模拟器二进制；候选 Atari800/Altirra 记 THIRD_PARTY 标「需核实」。
- 第四批剩余 6 台（Nokia 5110、StarTAC、Manchester Mark 1、IBM 701、Osborne 1、TI-99/4A、Palm III 中尚未产者）仍 planned，待续。
- git 收口由统筹负责，本线未做 git 操作。
