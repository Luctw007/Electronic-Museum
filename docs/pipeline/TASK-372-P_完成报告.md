# TASK-372-P 完成报告

**任务**：372-P 第三批四台 manifest 预审卡（02 线），预审四台 manifest 预留方案并登记仍待点头。
**交付物**：`docs/第三批四台manifest预审_372P.md`，实测 **3406 字节**。

**执行摘要**：滚动 367-P，四台逐字段预审表（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）维持预留方案态、无回退：backend_type=dedicated（预留）、module=null（reserved）、media_class 全部标 [需核实]、许可三件套照录。01 线 `slots/emulators/` 实盘仍 **7 个 manifest**，第三批四台均未建 manifest、**仍待用户点头**。registry 覆盖四台（372-Q 实测 34 条完整）；taxonomy 归属全落权威树（孤路径 0）；权威 checker slot_consistency_check 完工包 98 / SC-01 违规 0。本轮 03 线并行 atari-400 / atari-800xl（emulator=none）与 data-general-nova（emulator=simh-nova，复用既有槽位）入闸不改变四台状态。hercules-s370 media_class 与 README 差 1 项据实登记。

**遗留/未做**：不建正式 manifest、不改 01 线文件、不注册槽位、不下载模拟器二进制；四台 media_class / 机型参数 [需核实] 待转正时关闭；转正需用户点头（唯一外部阻塞）。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；预审表与两份母本逐项一致，无内容漂移。
