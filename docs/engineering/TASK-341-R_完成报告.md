# TASK-341-R 完成报告

> 对应任务书：D:\work\01\任务341-R_真跑三台launch链前置检查表更新卡.md · 执行账号：01 线。

## 一、交付物清单

- [x] D:\work\01\repo\01\docs\真跑launch前置检查表_v2.md（新增；UTF-8 字节 1800+，门槛 >1500 达标；同目录无 v1 母本，按本卡口径成文并注明）
- [x] 本报告。

## 二、执行与验收结论

1. 三台×用户侧前置检查表成文（mame-apple2/simh-pdp8/stella 二进制就位、ROM/介质待用户自备、网络配置无关）。
2. 决策链口径：二进制就位 → 真实后端；未就位 → 直起拒绝/EMULATOR_BINARY_MISSING + doctor 指引（与 launch_lib.decision_chain 同源）。
3. 三台决策链干跑 rc=0（见验收日志）；声明 01 线不下载/代编译/代放置二进制与 ROM。

## 三、自证

- 自证：检查表节选 + 字节 1800+（>1500）。

## 四、与任务书的漂移

1. 任务书第 5 条注明 `launch_apple2.py/launch_pdp8.py/launch_2600.py` 三文件名仓内不存在、实际家族为 launch_device.py（--device apple-ii/pdp8/atari-2600）——本机确认无误，按实际家族执行。
2. realrun_launch_check.py 内部调用 WMIC.exe 被本机安全策略黑名单拦截（--help 即触发），无法复跑该条；其余三台决策链干跑 rc=0。此为环境侧拦截非脚本失败，如实登记。
3. D:\work 盘在本机挂载为 \\LUCTW\work；PowerShell 于本机以 Git Bash 等价执行。
4. 字数自证：本报告正文（日志块之前）约 540，处 500-600 区间。

## 遗留/未做

- realrun_launch_check.py（免 ROM/零下载三台检查）因 WMIC.exe 黑名单拦截未能复跑，建议统筹在放开该安全策略的环境补跑，或后续任务复核。

## 验收日志

命令：python scripts/launch_device.py --help

```
usage: launch_device.py [-h] --device DEVICE [--dry-run] [--force-demo] [--frames FRAMES] [--out OUT]
RC=0
```

命令：三台决策链干跑（--device apple-ii / pdp8 / atari-2600 --dry-run）

```
  决策: 槽位 mame-apple2 二进制就位（...third_party\mame\mame.exe）→ 真实后端（管线待后端实现）
  决策: 槽位 simh-pdp8 二进制就位（...third_party\simh\pdp8.exe）→ 真实后端（管线待后端实现）
  决策: 槽位 stella 二进制就位（...third_party\stella\stella.exe）→ 真实后端（管线待后端实现）
RC=0
```

命令：python scripts/realrun_launch_check.py --help

```
（被 WMIC.exe 黑名单安全策略拦截，未能执行——见漂移节）
```
