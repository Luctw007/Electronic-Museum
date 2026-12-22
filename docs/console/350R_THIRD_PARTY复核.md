# 350R · THIRD_PARTY 红线逐包复核卡 v2

> 任务 350-R（05 线）· 完成日期：2026-12-06。
> 性质：**只读逐包复核**——对 05 侧全部 60 个设备包（含 apple-ii/apple-iie 转正）复核 THIRD_PARTY 三件套齐备性，并抽查红线口径命中；**只复核不改包、不改 jsonl。**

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
ENC_MISSING=（空，60/60 均含 encyclopedia.md）
ANN_MISSING=（空，60/60 均含 annotations.json）
ALL_THREE_OK_COUNT=60
```

## 三、逐包三件套复核结论

- **60/60 三件套齐备、0 缺件**（游戏机 46 + 家电外设 12 + apple-ii/apple-iie 转正 2）。
- 较 345-R（当时 ENC_MISSING=apple-ii）的变化：apple-ii 经 350-B 补 encyclopedia.md、apple-iie 经 350-C 复核补齐后，两遗留包转正、三件套补齐。

## 四、红线口径抽查命中

| 包 | 红线口径命中 |
|---|---|
| defender-arcade | FR-E3、街机 ROM 不下载、用户自备 ✓（沿用 345-R） |
| qbert-arcade | FR-E3、街机 ROM 不下载、用户自备 ✓（沿用 345-R） |
| game-and-watch | 内置固化 ROM 不随附、不下载 ✓（沿用 345-R） |
| game-gear | FR-E3、卡带游戏 ROM 不随附 ✓（沿用 345-R） |
| dial-up-modem | 无介质声明、固件不随附 ✓（沿用 345-R） |
| apple-ii（新增） | Monitor ROM / Integer BASIC 不入库不下载、FR-E3、Franklin 判例 ✓ |
| apple-iie（新增） | Monitor ROM / Applesoft BASIC 不入库不下载、FR-E3、Franklin 判例 ✓ |

## 五、只复核不改包声明与红线

- 结论：**60/60 三件套齐备、0 缺件**（apple-ii/apple-iie 转正后补足）。
- 本卡只复核不改包：不改 THIRD_PARTY.md、不改 jsonl、不改任何包文件；未下载 ROM/BIOS/二进制/贴图；只改 `D:\work\05\`。
