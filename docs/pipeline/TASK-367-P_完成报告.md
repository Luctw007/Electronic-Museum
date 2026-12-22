# TASK-367-P 完成报告

**任务**：367-P 第三批四台 manifest 预审卡（02 线），预审第三批四台 manifest 预留方案。
**交付物**：`docs/第三批四台manifest预审_367P.md`，实测 **3319 字节**。

**执行摘要**：滚动 362-P，四台逐字段预审表（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）维持预留方案态、无回退：backend_type=dedicated（预留）、module=null（reserved）、media_class 全部标 [需核实]、许可三件套照录。01 线 `slots/emulators/` 实盘仍 **7 个 manifest**，第三批四台均未建 manifest、**仍待用户点头**。registry 覆盖四台（367-Q 实测 34 条完整）；taxonomy 归属全落权威树（孤路径 0）；权威 checker slot_consistency_check 完工包 97 / SC-01 违规 0。03 线并行 atari-400 / atari-800xl（emulator=none）入闸不改变四台状态。

**遗留/未做**：不建正式 manifest、不改 01 线文件、不注册槽位、不下载模拟器二进制；四台 media_class / 机型参数 [需核实] 待转正时关闭；转正需用户点头（唯一外部阻塞）。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；预审表与两份母本逐项一致（hercules-s370 media_class 差 1 项据实登记，与 362-P 一致），无内容漂移。
