# 任务342-L_CONTRIBUTING修订v2卡（342-L · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 342-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
把 CONTRIBUTING.md 由 v1 修订为 v2：贡献门槛口径统一为「规范 v0.6.x 体系 + 门禁 0 FAIL + 贡献者自测包 + 槽位即插即用」四件，并补「预留方案态」槽位表述。只改本文件。

## 二、前置
- D:\work\02\repo\docs\CONTRIBUTING.md（现 v1，15897 字节；§三槽位贡献、§四自测口径、§五红线、§六衔接章节）
- D:\work\02\repo\docs\规范增补_v0.6.2.md（模拟器单一真相源 + 反链义务 REF-02）
- D:\work\02\repo\docs\贡献者自测包说明_v1.2.md、D:\work\02\repo\docs\自测包内容清单_v1.2.md
- D:\work\02\repo\docs\内容包与目录规范_v0.6.md、D:\work\02\repo\docs\规范v0.5_槽位契约章草案.md
- D:\work\01\repo\01\slots\README.md（只读，槽位即插即用与预留态口径）

## 三、交付物
修改 D:\work\02\repo\docs\CONTRIBUTING.md → v2：
①标题改「（v2）」+ 头部追加 v2 变更说明（TASK-342-L，列出修订口径）；
②贡献门槛四件口径——规范 v0.6.x 体系（正文 + 增补 v0.6.1~v0.6.3）；门禁 0 FAIL（verify_all 全绿 + REF 四查全 0）；贡献者自测包（自测命令口径与 贡献者自测包说明_v1.2.md 一致，测试套件入口 D:\work\02\repo\tools\validate\tests\run_tests.py）；槽位即插即用（新模拟器一律走 manifest，引用 v0.5 槽位契约章与 v0.6.2 单一真相源）；
③§四自测口径更新——内容包校验 0 FAIL、REF 四查（REF-01~04 全 0）、目录条目自检、id 唯一（id_registry allocate）、gd 自测（GN-01~03），全部换为当前真实路径与命令形态；
④§三槽位贡献补「预留方案态」表述——module=null 为 reserved 预留槽位（不声称可玩、不下发二进制），第三批四台（hercules-s370/openmsx-msx2/mini-vmac-macplus/86box-pcxt）未建 manifest 属规范内预留行为，先写 manifest 后补后端；
⑤§五红线五条保持（ROM/二进制永不进仓、许可三件套、id 唯一、线间边界、反链义务）；
⑥§六衔接章节只保留指引性描述——git 收口由统筹负责，本线不做任何 git 操作；文档内不得出现任何 git 操作指令。

## 四、验收证据要求
贴修订前后小节对照（改动小节清单 + diff 摘要）；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0（文档修订不得破坏校验基线）；
核对 CONTRIBUTING.md 全文不含任何 git 操作指令（仅保留「git 收口由统筹负责，本线不做任何 git 操作」表述）。贴证据。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\（仅 CONTRIBUTING.md 一份文件）；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-342-L_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
