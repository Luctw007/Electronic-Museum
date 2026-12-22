# 395Q · THIRD_PARTY 红线逐包复核卡（395 轮）

> 任务 395-Q（05 游戏机线）· 395 轮 · 完成日期：2026-12-10。
> 上游母本：`390Q_THIRD_PARTY复核.md`（3,509 字节，v10）。
> 性质：**只读逐包复核**——对 05 侧全部 **60 个设备包**复核 THIRD_PARTY 三件套齐备性，复做「包名 ↔ 目录 id 双向核对」，并复核 395 轮新增登记对象的红线口径；**只复核不改包、不改 jsonl。** 390Q 原文未动。
> 许可：MIT License — Copyright (c) 2026 箱庭电子博物馆项目组（Hako Electronic Museum Project）。

## 一、复核命令（只读，`//LUCTW/work/05/repo` 下执行）

```text
枚举 content/ 下 60 个包目录，逐个判定 THIRD_PARTY.md / encyclopedia.md / annotations/annotations.json 是否存在
再对每个包目录名，在 catalog 两份 jsonl 中按 device_id 反查记录，核对 id/name/status
```

## 二、命令输出（实测汇总，2026-12-10 本卡重扫）

```text
TOTAL_PACKAGES=60
TP_MISSING=（空，60/60 均含 THIRD_PARTY.md）
ENC_MISSING=（空，60/60 均含 encyclopedia.md）
ANN_MISSING=（空，60/60 均含 annotations/annotations.json）
ALL_THREE_OK_COUNT=60
ID_MATCH=58
ID_UNMATCHED=2  （apple-ii、apple-iie）
ID_DUP=0
STATUS_MISMATCH=0
```

> 与 390-Q v10 逐项一致；395 轮**零产包**，故 60 包及三件套状态无变化。

## 三、逐包三件套结论

- **60/60 三件套齐备、0 缺件**（游戏机 46 + 家电外设 12 + 转正 2）。

## 四、包名 ↔ 目录 id 双向核对（沿用 v10 口径）

| 情形 | 包数 | 包 | 判定 |
|---|---|---|---|
| device_id 命中且 status=done | 58 | 全部 58 个在目录中有对应行 | ✅ 一致 |
| device_id 未命中 | **2** | apple-ii、apple-iie | ⚠️ 已知转正待回填，**非缺件、非错位** |
| device_id 重复 | 0 | — | ✅ |
| status 非 done 却已有包 | 0 | — | ✅ |

- 结论：**58/60 一一对应、2/60 属「转正包等待 01 线回填 id」的既定口径**。
- 反向抽查：目录侧 `device_id` 非空的 58 条记录，全部能在 `content/` 找到同名包，**0 个「有 id 无包」**。

## 五、红线口径抽查（395 轮新增对象）

| 对象 | 红线口径命中 |
|---|---|
| 沿用 60 包 | FR-E3 / 内置固化 ROM 不随附 / 卡带 ROM 用户自备 ✓ |
| Sega Master System（395-G 定案，G-HC-000031） | 卡带介质档 + 主机 BIOS 档分列；`emulator=none` ✓（见 395-L v13 §二） |
| 395-R 五台候选（Odyssey² / Super Cassette Vision / Casio PV-1000 / 3DO / Atari Jaguar） | 介质档与固件档分列；3DO 光盘不提供 ISO 指引；Jaguar 双档边界 ✓ |
| S355 RCA Studio II / S356 Bally Astrocade | 内置固化 ROM 只标注不随附；BASIC 卡归介质档（不归系统软件）✓ |
| **395-B 开源模型（10 个 STEP/FCStd，MIT）** | **模型 ≠ ROM**：纯几何、不进 FR-E3，但转化前须回写目标包 THIRD_PARTY（来源 URL + MIT + 是否改动/重拓扑）✓ |
| Namco 基板 0 入包（395-D / 395-O） | 若 396 产 `namco-system1`：ROM 用户自备、`namcos1` 键先注册、包内不得夹带 ROM/BIOS ✓ |

## 六、395-B 模型资产的 THIRD_PARTY 特殊复核（本轮新增）

本次复核**首次出现「非 ROM 类外部资产」进入红线视野**：`tiansongyu/open-console-cad`（MIT）的 5 台 10 个 3D 文件落盘于 `//LUCTW/work/07/models-console-395B/`，**不在 repo 内、不进 content**，因此本轮 **60 包三件套不受影响**。风险点在下一轮转化：
1. 重拓扑后的网格**属衍生作品**，THIRD_PARTY 须写明「原仓库 MIT + 已修改（重拓扑至 N 顶点）」；
2. 若使用仓库内 `previews/` 贴图做展签，须单独核许可（本线**未下载**任何贴图，禁项已执行）；
3. 模型文件内若夹带原厂商标/丝印文字，展签不得直接使用注册商标。

## 七、只复核不改包声明与红线

- 结论：**60/60 三件套齐备、0 缺件；58/60 包名与目录 id 一一对应，2/60 为转正待回填**。
- 本卡只复核不改包：不改 THIRD_PARTY.md、不改 jsonl、不改任何包文件；未下载 ROM/BIOS/贴图（395-B 只下载 MIT 3D 几何，另册登记）；只改 `//LUCTW/work/05/`；未做 git。

## 八、遗留与下轮复测项

1. apple-ii / apple-iie **转正待回填**已跨 390/395 两轮，回填前 2/60 状态不变。
2. 395-B 模型若 396 轮转化，须逐台补 THIRD_PARTY 三项（来源 / 许可 / 改动），本卡只给口径。
3. 三件套复核仍靠人工枚举；建议 396 轮起把「60/60 三件套」写成脚本断言（不改包，只读断言）。
