# TASK-367-A 完成报告

**任务**：367-A 开门登记卡（02 线），为本轮 20 卡建立开卡→终检基线。
**交付物**：`docs/367批次登记卡.md`，实测 **6129 字节**。

**执行摘要**：开卡即复跑 verify_all / catalog_ref / taxonomy_check / id_registry 四件套锁基线：verify_all **106/106 通过**（RC=0，97 内容包 + 9 非包步）；catalog_ref 97 包 / 1583 行，REF-01~04 全 0、**FAIL 0**；taxonomy 1583 条全落树、**孤路径 0**；id_registry 1583 条（A148/C505/E0/G421/M306/P203/X0）。执行中期 03 线并行产出 **atari-800xl**（TASK-368-B，era=1983、spec 0.2、validate 78/78），反链由 03 线填全，catalog_ref 始终 FAIL 0，终检 97 包。另登记 BlackBerry 850（M-MP-000172）在 registry 与目录精确检索 **0 命中**仍未入册、emulators_registry 34 条、自测包 10 项 / 180786 字节 / 违规 0、schema 15701 字节。

**遗留/未做**：不产包、不 allocate、不代 01/03 线登记；850 补录、第三批四台点头属外部阻塞，本卡不触发。

**漂移回写**：任务书路径写作 `D:/work/02/...`，实落 UNC `\\LUCTW\work\02\...`（D: 为陈旧本地镜像，已弃用）；内容口径无漂移。
