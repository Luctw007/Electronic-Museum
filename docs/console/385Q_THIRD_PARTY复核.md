# 385Q · THIRD_PARTY 红线逐包复核卡 v9

> 任务 385-Q（05 线）· 完成日期：2026-12-10。
> 性质：**只读逐包复核**——对 05 侧全部 60 个设备包复核 THIRD_PARTY 三件套齐备性，并**首次执行「包名 ↔ 目录 id 双向核对」**；**只复核不改包、不改 jsonl。** v8（2368 字节）原文未动。

## 一、复核命令（只读，`//LUCTW/work/05/repo` 下执行）

```text
枚举 content/ 下 60 个包目录，逐个判定 THIRD_PARTY.md / encyclopedia.md / annotations/annotations.json 是否存在
再对每个包目录名，在 catalog 两份 jsonl 中按 device_id 反查记录，核对 id/name/status
```

## 二、命令输出（实测汇总，2026-12-10）

```text
TOTAL_PACKAGES=60
TP_MISSING=（空，60/60 均含 THIRD_PARTY.md）
ENC_MISSING=（空，60/60 均含 encyclopedia.md）
ANN_MISSING=（空，60/60 均含 annotations.json）
ALL_THREE_OK_COUNT=60
ID_MATCH=58     （device_id 反查命中）
ID_UNMATCHED=2  （apple-ii、apple-iie）
ID_DUP=0        （同一 device_id 未出现两次）
STATUS_MISMATCH=0（命中包对应目录行 status 全部为 done）
```

## 三、逐包三件套结论

- **60/60 三件套齐备、0 缺件**（游戏机 46 + 家电外设 12 + 转正 2）；与 380-P 结论一致（385 轮无新产包）。

## 四、包名 ↔ 目录 id 双向核对（v9 新增口径）

> 380-P 曾提示「若按错 id 产包，包名会与 id 错位，届时须改为双向核对」。本轮实做，结论如下：

| 情形 | 包数 | 包 | 判定 |
|---|---|---|---|
| device_id 命中且 status=done | 58 | 全部 58 个在目录中有对应行 | ✅ 一致 |
| device_id 未命中 | **2** | apple-ii、apple-iie | ⚠️ 已知转正待回填，**非缺件、非错位** |
| device_id 重复 | 0 | — | ✅ |
| status 非 done 却已有包 | 0 | — | ✅ |

- 结论：**58/60 一一对应、2/60 属「转正包等待 01 线回填 id」的既定口径**；未出现「包名指向错 id」的情形（即 375 轮错号尚未污染到包层）。
- 反向抽查：目录侧 `device_id` 非空的 58 条记录，全部能在 `content/` 找到同名包，**0 个「有 id 无包」**。

## 五、红线口径抽查命中

| 对象 | 红线口径命中 |
|---|---|
| apple-ii / apple-iie（沿用） | Monitor ROM / Applesoft BASIC 不入库不下载 FR-E3 ✓ |
| defender / qbert / G&W / Game Gear / modem（沿用） | FR-E3 / 内置固化 ROM 不随附 / 卡带 ROM 用户自备 ✓ |
| Commodore Amiga 3000 / Atari 1040ST（380 轮） | Kickstart / TOS ROM 只清单级引用（FR-E3）✓ |
| Namco System 1（380-D 定案） | 基板 ROM 不随附（FR-E3）、`emulator=none` ✓ |
| Magnavox Odyssey（385-F 定案，新增） | 无固化 ROM；`emulator=none` ✓（见 385-K v11） |
| 385-R 五台候选（新增） | SMS/7800/PCE/AES 主机 BIOS 不随附、卡带 ROM 用户自备 ✓ |
| Cray T3E / CM-2（385-D/E，新增） | 系统固件按 BIOS 档，不随附不下载 ✓ |
| 385-B 开源模型（新增） | 模型≠ROM：只取几何、许可回写 THIRD_PARTY，不夹带 ROM ✓ |

## 六、只复核不改包声明与红线

- 结论：**60/60 三件套齐备、0 缺件；58/60 包名与目录 id 一一对应，2/60 为转正待回填**。
- 本卡只复核不改包：不改 THIRD_PARTY.md、不改 jsonl、不改任何包文件；未下载 ROM/BIOS/二进制/贴图；只改 `//LUCTW/work/05/`；未做 git。
