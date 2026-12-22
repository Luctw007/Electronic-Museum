# 任务353-Q_内容包README模板v4卡（353-Q · 03 内容线）

> 适用账号：03 执行账号（WorkBuddy，VM2）。本轮 353-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 348-Q 的内容包 README 模板 v3，升级为 v4：合入本轮新口径——THIRD_PARTY 红线句式统一（「不下载/不随附/用户自备」三词必中，覆盖 26 包句式问题）、S 编号避让（03 线从 S279 起、05 线不得自取）、产包开产字段（原创占位盒/真实网格五件套）。本卡只作文档，不产包、不修改任何现有包、不动 jsonl。

## 二、前置（先读，绝对路径，均只读）

1. `D:\work\03\repo\docs\内容包README模板_v3.md` —— v3 母本（骨架、THIRD_PARTY 三件套+红线段、annotations 无孤儿、encyclopedia ≥2500、验收命令）。
2. `D:\work\03\repo\docs\348L_THIRD_PARTY复核v2.md` —— 26 包红线句式口径问题母本。
3. `D:\work\03\repo\docs\348M_质检复跑v2.md` —— ≥2500 汉字与孤儿基线。
4. `D:\work\03\repo\docs\research\研究卡系列总索引_v9.md` —— S 编号避让口径母本。
5. `D:\work\03\repo\docs\research\第四批9台产包字段清单_348F.md` —— 产包字段口径。

## 三、交付物（必须落在 D:\work\03\ 内）

- [ ] `D:\work\03\repo\docs\内容包README模板_v4.md`（≥2500 字节）：
  ① v3→v4 变更点表（红线句式统一三词必中、S 编号避让口径、原创网格/占位盒产包字段、产包豁免卡验收）；
  ② 模板骨架沿用 v3（meta/runtime/annotations/encyclopedia/THIRD_PARTY/assemblies 或 meshes）；
  ③ THIRD_PARTY 红线段统一句式（「本包**不下载、不随附、不内置**任何 ROM、BIOS、固件、系统镜像、模拟器二进制或设备贴图……如需本地运行须由用户自备」）；
  ④ annotations 无孤儿写法与 encyclopedia ≥2500 基准（沿用 v3）；
  ⑤ 验收命令示例（validate.py / model_check.py / verify_all.py / catalog_ingest.py / catalog_ref_check.py）。

> 边界：只作文档模板，复制到 `content/<device-id>/README.md` 时按实际设备改写尖括号占位。

## 四、验收证据要求

PowerShell 工作目录 `D:\work\03\repo`：
1. `py -3.7 D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 全 PASS、rc=0，贴输出尾部 + `VERIFY_RC=0`。
2. `py -3.7 D:\work\01\repo\01\scripts\catalog_ingest.py --gate` → rc=0，贴输出 + `INGEST_RC=0`。
3. 本卡纯文档无产包，`validate.py` 不适用。
4. 自证：贴交付物字节数（>2500）+ 变更点表行数 + 统一句式命中行。

## 五、积分上限

≤ 240 积分（文档模板卡，非产包）。

## 六、红线

- 只改 `D:\work\03\`；只作文档模板，不产包、不修改现有包、不动 jsonl。
- 不下载/不启动 ROM、BIOS、固件、二进制、模拟器、贴图；只做清单级引用。
- 史实无来源一律标「需核实」，不编造。
- git/代理/PAT/推送一律不做——收口由统筹负责。

## 七、完成报告

- 路径：`D:\work\03\repo\docs\TASK-353-Q_完成报告.md`。
- 要求：500–600 字（不含日志块）；含交付物清单、验收命令日志与退出码、「与任务书的漂移」、结尾写「遗留/未做」段。
