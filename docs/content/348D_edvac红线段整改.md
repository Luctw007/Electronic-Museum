# 348D_edvac 红线段整改记录

> 卡号：348-D（03 内容线）；整改对象：`D:\work\03\repo\content\edvac\THIRD_PARTY.md`；唯一允许改写该包文件的卡。整改日期：2026-12-06。

## 一、整改前后对比

整改前（343-M 复核结论）：THIRD_PARTY.md 具备许可分档、来源 URL、获取日期三件套，但**缺显式红线段**——全文未出现「ROM/BIOS/固件不下载」类声明，是 33 包中唯一不合规者。

整改前检测命令输出：

```
$t = Get-Content -Raw 'D:\work\03\repo\content\edvac\THIRD_PARTY.md'; if ($t -match '不下载|不随附|用户自备') { '红线段: 存在' } else { '红线段: 缺失' }
红线段: 缺失
```

整改动作：在文末「## 声明」之后新增「## 红线声明」一节，原文如下：

```
## 红线声明

- 本包**不下载、不随附、不内置**任何 ROM、BIOS、固件、系统镜像、模拟器二进制或设备贴图。
- 上述第三方资产仅在清单中登记来源 URL 与获取日期，供事实转述与授权追溯之用。
- 如需在本地运行任何模拟器或系统镜像，须由用户自备，并自行遵守相应许可与当地法律；本包不提供任何下载入口或镜像文件。
```

整改后检测命令输出：

```
红线段: 存在
```

原有许可分档表、URL 列、获取日期列（2026-10-31）均原样保留，未改 meta.json、未改 encyclopedia.md。

## 二、validate 复跑日志

命令：`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\edvac`

```
PASS  R-089  meta.era                   未填 era（可选）
PASS  R-090  gltf                       glTF 网格节点名与 node_id 对应
PASS  R-091  THIRD_PARTY.md             THIRD_PARTY 行三件套（分档+URL+日期）合法
PASS  R-092  runtime.json               media:none 声明字段完备（emulator 已声明、bios_required=false、bios_guide_url=null）
------------------------------------------------------------------------------
总计 127 条：PASS 127，FAIL 0
```

结论：**FAIL 0**，红线段补齐且三件套仍合法。

## 三、边界与后续

- 本卡只改 edvac 包 THIRD_PARTY.md 一个文件，符合任务书边界。
- 整改结果交 348-L 做 33 包三件套复核 v2 复验，本卡不重复复核其他包。
