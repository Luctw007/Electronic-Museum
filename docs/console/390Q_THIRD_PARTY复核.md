# 390Q · THIRD_PARTY 红线逐包复核卡 v10

> 任务 390-Q（05 线）· 完成日期：2026-12-10。
> 性质：**只读逐包复核**——对 05 侧全部 60 个设备包复核 THIRD_PARTY 三件套齐备性，并复做「包名 ↔ 目录 id 双向核对」；**只复核不改包、不改 jsonl。** v9（3448 字节，`385Q_THIRD_PARTY复核.md`）原文未动。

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
ID_MATCH=58     （device_id 反查命中）
ID_UNMATCHED=2  （apple-ii、apple-iie）
ID_DUP=0        （同一 device_id 未出现两次）
STATUS_MISMATCH=0（命中包对应目录行 status 全部为 done）
```

> 与 385-Q v9 逐项一致；390 轮**零产包**，故 60 包及三件套状态无变化。

## 三、逐包三件套结论

- **60/60 三件套齐备、0 缺件**（游戏机 46 + 家电外设 12 + 转正 2）。

## 四、包名 ↔ 目录 id 双向核对（沿用 v9 口径）

| 情形 | 包数 | 包 | 判定 |
|---|---|---|---|
| device_id 命中且 status=done | 58 | 全部 58 个在目录中有对应行 | ✅ 一致 |
| device_id 未命中 | **2** | apple-ii、apple-iie | ⚠️ 已知转正待回填，**非缺件、非错位** |
| device_id 重复 | 0 | — | ✅ |
| status 非 done 却已有包 | 0 | — | ✅ |

- 结论：**58/60 一一对应、2/60 属「转正包等待 01 线回填 id」的既定口径**；未出现「包名指向错 id」的情形（375 轮错号未污染到包层）。
- 反向抽查：目录侧 `device_id` 非空的 58 条记录，全部能在 `content/` 找到同名包，**0 个「有 id 无包」**。

## 五、红线口径抽查命中（390 轮新增对象）

| 对象 | 红线口径命中 |
|---|---|
| 沿用 60 包（defender / qbert / G&W / Game Gear / modem / apple-ii / Amiga 3000 / Atari 1040ST / Namco System 1 / Odyssey / 385-R 五台 / Cray T3E / CM-2） | FR-E3 / 内置固化 ROM 不随附 / 卡带 ROM 用户自备 ✓ |
| Fairchild Channel F（390-G 定案，新增） | 卡带 ROM 介质档、主机固件 BIOS 档，`emulator=none` ✓（见 390-L v12） |
| 390-R 五台候选（Intellivision / ColecoVision / Vectrex / Atari 5200 / Sega Nomad，新增） | 内置固化 ROM 只标注不随附；主机 BIOS 不随附；卡带用户自备 ✓ |
| PC Engine GT / Famicom Disk System（390-E/F，新增） | HuCard / Disk Card 只列名；System Card 与 RAM 适配器固件按 BIOS 档 ✓ |
| 390-D 开源模型补平台（新增） | 模型≠ROM：只取几何、只登记许可；CC BY 1 条 B 级可用、NC/ND 3 条判废、GrabCAD 1 条标「需核实」；转化前回写 THIRD_PARTY ✓ |

## 六、只复核不改包声明与红线

- 结论：**60/60 三件套齐备、0 缺件；58/60 包名与目录 id 一一对应，2/60 为转正待回填**。
- 本卡只复核不改包：不改 THIRD_PARTY.md、不改 jsonl、不改任何包文件；未下载 ROM/BIOS/二进制/贴图/模型文件；只改 `//LUCTW/work/05/`；未做 git。
