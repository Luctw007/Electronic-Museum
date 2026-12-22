# TASK-372-N 完成报告

**任务**：372-N 槽位契约章维护卡（02 线），维护复核槽位契约章 v0.5 并登记 slot_check minicomputer 枚举差。
**交付物**：`docs/槽位契约章维护_372N.md`，实测 **3107 字节**。

**执行摘要**：只读复核槽位四态与 01 线实盘一致；01 线 `slots/emulators/` 仍 **7 个 manifest**，第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）仍预留方案态、无回退。权威 checker（verify_all 所用 `slot_consistency_check.py`）实测：**完工包 98 / 声明 slot 0 / SC-01 违规 0**。契约口径（backend_type/media_class 枚举、v0.6.2 单一真相源、media_classes 含 none）与 347-K 定稿一致、无漂移，v0.5 定稿文件（3465 字节）未改。按任务书要求登记 **slot_check minicomputer 枚举差**：02 线 `slot_check.py` 独立运行对 simh-hp2100 / simh-nova 的 device_class='minicomputer' 报 SV-02 不在 02 枚举，但 01 线权威 checker SC-01=0 通过——既有状态（367-N 已登记），非本轮引入，待统筹裁决是否纳入枚举。本轮 data-general-nova（emulator=simh-nova）复用既有槽位，不新增 manifest。

**遗留/未做**：不改契约定稿原文、不建 manifest、不改 01 线文件；第三批四台待用户点头（唯一外部阻塞）；minicomputer 枚举差待统筹裁决，本线不擅改。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；任务书要求登记 minicomputer 枚举差，已照办（沿用 367-N 既有观察），无内容漂移。
