# 380P · THIRD_PARTY 红线逐包复核卡 v8

> 任务 380-P（05 线）· 完成日期：2026-12-09。
> 性质：**只读逐包复核**——对 05 侧全部 60 个设备包复核 THIRD_PARTY 三件套齐备性，并抽查 380 轮新候选红线口径命中；**只复核不改包、不改 jsonl。**

## 一、复核命令（只读，`//LUCTW/work/05/repo` 下执行）

```text
枚举 content/ 下 60 个包目录，逐个判定 THIRD_PARTY.md / encyclopedia.md / annotations/annotations.json 是否存在
```

## 二、命令输出（实测汇总，2026-12-09）

```text
TOTAL_PACKAGES=60
TP_MISSING=（空，60/60 均含 THIRD_PARTY.md）
ENC_MISSING=（空，60/60 均含 encyclopedia.md）
ANN_MISSING=（空，60/60 均含 annotations.json）
ALL_THREE_OK_COUNT=60
```

## 三、逐包三件套结论

- **60/60 三件套齐备、0 缺件**（游戏机 46 + 家电外设 12 + apple-ii/apple-iie 转正 2）；较 375-P 无变化（380 轮无新产包）。

## 四、红线口径抽查命中

| 对象 | 红线口径命中 |
|---|---|
| apple-ii / apple-iie（沿用） | Monitor ROM / Applesoft BASIC 不入库不下载 FR-E3 ✓ |
| defender/qbert/G&W/Game Gear/modem（沿用） | FR-E3 / 内置固化 ROM 不随附 / 卡带 ROM 用户自备 ✓ |
| Commodore Amiga 3000（380-B，新增） | Kickstart ROM 只清单级引用（FR-E3）✓ |
| Atari 1040ST（380-C，新增） | TOS ROM 只清单级引用（FR-E3）✓ |
| Namco System 1（380-D 定案，新增） | 基板 ROM 不随附（FR-E3）、emulator=none ✓ |
| 380-Q 五台家用机候选 | 内置/卡带 ROM 只标注不随附（FR-E3）✓ |

## 五、id 勘误对复核的影响（本轮新增）

> 复核只按包目录名进行、不按目录 id 匹配，故上轮候选 id 勘误（Namco System 1 / Konami GX / System 24 / 喷墨 / 电唱 / LCD 六条）**不影响本卡 60/60 结论**；但下轮若按错 id 产包，包名会与 id 错位，届时本类复核须改为「包名 ↔ 目录 id 双向核对」。

## 六、只复核不改包声明与红线

- 结论：**60/60 三件套齐备、0 缺件**；380 轮新候选（未产包）红线口径均「整机 ROM/基板 ROM 只清单级引用或不随附（FR-E3）」。
- 本卡只复核不改包：不改 THIRD_PARTY.md、不改 jsonl、不改任何包文件；未下载 ROM/BIOS/二进制/贴图；只改 `D:\work\05\`。
