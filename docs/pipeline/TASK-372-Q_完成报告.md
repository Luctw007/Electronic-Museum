# TASK-372-Q 完成报告

**任务**：372-Q registry 缺条目复核卡（02 线），复核 registry 缺条目与 BlackBerry 850 是否已入 registry。
**交付物**：`docs/registry缺条目复核_372Q.md`，实测 **2050 字节**。

**执行摘要**：只读复核计数：目录 id 台账 registry.jsonl **1583 条**、模拟器 registry `docs/emulators_registry.json` **34 条**、目录条目（03+05 jsonl）1583 行、M-MP-000172（BlackBerry 850）**精确检索 0 命中**、仍未入册。模拟器 registry 缺条目复查：7 个 manifest 对应模拟器 + 第三批四台均在册；03 线并行 atari-400 / atari-800xl 的 runtime.emulator=none、第四批 9 台全 none → 均无模拟器登记义务；03 线并行 data-general-nova 的 runtime.emulator=simh-nova → 复用既有 simh-nova 条目、不新增计数。结论：模拟器 registry 34 条完整、无新增无回退；目录侧唯一未闭环为 BlackBerry 850 补录（343-B 裁决案 A 尚未被 01 线登记、03 线补录执行）。

**遗留/未做**：不改 registry.jsonl、不改 emulators_registry.md/json、不改 01 线文件；850 补录待 01/03 线（本线只登记不代补录）。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；计数与 367-Q 一致（1583 / 34 / 850 未入册），data-general-nova 复用 simh-nova 不新增条目已据实补记，无内容漂移。
