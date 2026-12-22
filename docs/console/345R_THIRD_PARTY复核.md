# 345R · THIRD_PARTY 红线逐包复核卡

> 任务 345-R（05 线）· 完成日期：2026-12-05。
> 性质：**只读逐包复核**——对 05 侧全部设备包复核 THIRD_PARTY 三件套（`THIRD_PARTY.md` + `encyclopedia.md` + `annotations\annotations.json`）齐备性，并抽查红线口径命中；**只复核不改包、不改 jsonl。**

## 一、复核命令（只读 PowerShell，`D:\work\05\repo` 下执行）

```powershell
Get-ChildItem "D:\work\05\repo\content" -Directory | ForEach-Object {
  $p=$_.FullName; "$($_.Name) THIRD_PARTY=$(Test-Path "$p\THIRD_PARTY.md") ENCY=$(Test-Path "$p\encyclopedia.md") ANN=$(Test-Path "$p\annotations\annotations.json")"
}
```

## 二、命令输出（实测汇总）

```
TOTAL_PACKAGES=60
TP_MISSING=（空，60/60 均含 THIRD_PARTY.md）
ENC_MISSING=apple-ii
ANN_MISSING=（空，60/60 均含 annotations.json）
ALL_THREE_OK_COUNT=59
```

## 三、逐包三件套复核结论

- **58 个 done 设备包**（游戏机 46 + 家电外设 12）**三件套全部齐备、0 缺件**（THIRD_PARTY.md ✅ / encyclopedia.md ✅ / annotations\annotations.json ✅）。
- content 实测共 60 包：59 包三件套齐备；唯一缺件为 **apple-ii**（旧 spec 0.2 遗留包，缺 `encyclopedia.md`），该包不在 05 侧游戏机/家电 done 目录内，属跨线历史遗留，**标需核实、待统筹裁决**。

## 四、红线口径抽查命中（340 五包实测）

| 包 | 红线口径命中 |
|---|---|
| defender-arcade | FR-E3、街机 ROM 不下载、用户自备 ✓ |
| qbert-arcade | FR-E3、街机 ROM 不下载、用户自备 ✓ |
| game-and-watch | 内置固化 ROM 不随附、不下载 ✓ |
| game-gear | FR-E3、卡带游戏 ROM 不随附、用户自备 ✓ |
| dial-up-modem | 无介质声明（media_hint=none）、固件不随附、用户自备 ✓ |

## 五、只复核不改包声明与红线

- 结论：**58/58 done 包三件套齐备、0 缺件**；另 1 遗留包（apple-ii）缺 encyclopedia.md，已显式披露、待统筹裁决。
- 本卡只复核不改包：不改 THIRD_PARTY.md、不改 jsonl、不改任何包文件；未下载 ROM/BIOS/二进制/贴图；只改 `D:\work\05\`。
