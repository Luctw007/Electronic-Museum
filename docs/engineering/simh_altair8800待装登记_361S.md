# simh_altair8800 待装登记 361S（docs/simh_altair8800待装登记_361S.md · TASK-361-S）

> TASK-361-S 交付。登记 simh-altair8800 注册后的真跑待装二进制口径，不代装。

## ① 待装口径

- **状态**：后端已注册（356-B），真跑链路已解锁，实测待用户装 SIMH altair 二进制。
- **注册信息**：网关 EMULATORS 条目 `simh-altair-8800`，module `gw.emulators.simh_altair_8800`，binary_env `SIMH_ALTAIR_BIN`，binary_hint `third_party/simh/altair8800`。

## ② 决策链实测

```
launch_device --device altair-8800 --dry-run
slot 提示: simh-altair8800 → simh-altair-8800
决策: 二进制未就位 → EMULATOR_BINARY_MISSING + doctor 指引:
     把二进制放入 third_party\simh\altair8800 或设环境变量 SIMH_ALTAIR_BIN
```

## ③ 命名注记

- 03 线 runtime 声明 `simh-altair8800`（无连字符），slot_loader.ALIASES 归一为规范 id `simh-altair-8800`（有连字符），与 manifest/类名一致。

## ④ 不代装声明

- 不下载/不放置 SIMH altair 二进制（红线）；仅登记待装口径，待用户装二进制后转真实后端（同三台真跑口径）。
