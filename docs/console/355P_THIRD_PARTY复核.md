# 355P · THIRD_PARTY 红线逐包复核卡 v3

> 任务 355-P（05 线）· 完成日期：2026-12-06。
> 性质：**只读逐包复核**——对 05 侧全部 60 个设备包复核 THIRD_PARTY 三件套齐备性，并抽查 355 轮新候选红线口径命中；**只复核不改包、不改 jsonl。**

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

## 三、逐包三件套结论

- **60/60 三件套齐备、0 缺件**（游戏机 46 + 家电外设 12 + apple-ii/apple-iie 转正 2）；较 350-R 无变化（355 轮无新产包）。

## 四、红线口径抽查命中

| 对象 | 红线口径命中 |
|---|---|
| apple-ii / apple-iie（沿用 v2） | Monitor ROM / Applesoft BASIC 不入库不下载 FR-E3 ✓ |
| defender/qbert/G&W/Game Gear/modem（沿用 v2） | FR-E3 / 内置固化 ROM 不随附 / 卡带 ROM 用户自备 ✓ |
| NEC PC-8001（355-B，新增） | 内置固化 ROM/BASIC 只标注不随附（FR-E3）✓ |
| SGI Indigo2（355-C，新增） | 系统 ROM/IRIX 固件只清单级引用（FR-E3）✓ |
| Game Boy Light（355-D 定案，新增） | 卡带游戏 ROM 用户自备（FR-E3）、emulator=none ✓ |

## 五、只复核不改包声明与红线

- 结论：**60/60 三件套齐备、0 缺件**；355 轮新候选（未产包）红线口径均「内置固化 ROM 只标注不随附 / 卡带 ROM 用户自备（FR-E3）」。
- 本卡只复核不改包：不改 THIRD_PARTY.md、不改 jsonl、不改任何包文件；未下载 ROM/BIOS/二进制/贴图；只改 `D:\work\05\`。
