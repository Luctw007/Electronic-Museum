# TASK-372-A 完成报告

**任务**：372-A 开门登记卡（02 线），为本轮 20 卡建立开卡→终检基线并衔接 367 遗留。
**交付物**：`docs/372批次登记卡.md`，实测 **6657 字节**（≥1200 达标）。

**执行摘要**：开卡复跑四件套锁基线：verify_all **107/107 通过**（RC=0，98 内容包 + 9 非包步，verify_last.json total=107/passed=107/failed=[]）；catalog_ref **98 包 / 1583 行**，REF-01~04 全 0、**FAIL 0**；taxonomy 1583 条全落树、**孤路径 0**；id_registry 1583 条（A148/C505/E0/G421/M306/P203/X0）。本轮 03 线并行产出 **data-general-nova**（C-MC-000027，era=1969、spec 0.2、emulator=simh-nova、THIRD_PARTY 3009 字节、validate 84/84），落盘初期曾现 REF-02=1、verify_all 一度 106/107，03 线补反链后归 0，终检稳定 98 包。另登记 BlackBerry 850（M-MP-000172）**0 命中**未入册、emulators_registry 34 条、模拟器清单 30 条未收敛、自测包 10/180786/0、schema 15701 字节。卡面列 20 卡总纲表 + 前置清单 + 367 遗留衔接（第三批点头、850、taxonomy 171、建模口径、minicomputer 枚举差）。

**遗留/未做**：不产包、不 allocate、不代 01/03 线登记；850 补录、第三批四台点头属外部阻塞，本卡不触发。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`（D: 为陈旧镜像）；任务书验收写「106/106」，实测因 data-general-nova 并行入闸升至 **107/107**，已据实回写并登记时序差，非内容错误。
