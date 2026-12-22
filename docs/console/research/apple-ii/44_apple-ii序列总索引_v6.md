# 44 · Apple II 序列总索引 v6（10–43 号 + 350 轮新增 + 转正登记）

> 任务 TASK-350-I（05 线）· 完成日期：2026-12-06 · **另存 v6，不改 v5**。
> 性质：**纯索引**——对 `docs/research/apple-ii/` 目录 10–43 号卡片做逐号实扫登记，并登记外设产包 done 实测（12 台）+ apple-ii/apple-iie 转正；**不产包、不改 jsonl、不 allocate、不下载任何东西**。
> 版本沿革：v1（31 号）→ v2（34 号）→ v3（38 号）→ v4（42 号）→ v5（43 号）；本 v6（44 号）补登 350 轮两卡（家电外设谱系续_350O、通信外设谱系续_350P）与 apple-ii/apple-iie 转正登记。

---

## 一、10–43 号逐号索引表（沿用 v5 全量，不丢失）

10–43 号逐号索引全部沿用 v5 原文（含 345 轮新增的家电外设谱系续_345I、通信外设谱系续_345J、43 号索引 v5）。

## 二、350 轮新增两卡登记

| 卡片 | 任务 | 完成日期 | 内容要点 |
|---|---|---|---|
| 家电外设谱系续_350O.md | 350-O | 2026-12-06 | 345-I 之外家电分组补登记（影碟/录像/音响） |
| 通信外设谱系续_350P.md | 350-P | 2026-12-06 | 345-J 之外通信外设补登记（ISDN/网卡/蓝牙适配器） |

## 三、apple-ii / apple-iie 转正登记

| 包 | 年代 | 转正 | 说明 |
|---|---|---|---|
| apple-ii | 1977 | ✅（350-B 补 encyclopedia.md） | 归属 05 线，Monitor ROM/Integer BASIC FR-E3；目录 id 待统筹回填、不 allocate |
| apple-iie | 1983 | ✅（350-C 复核补齐 encyclopedia.md） | 归属 05 线，Monitor ROM/Applesoft BASIC FR-E3；目录 id 待统筹回填、不 allocate |

> 两遗留包补 encyclopedia.md 后 validate FAIL 0，content 实测 60 包三件套全齐。

## 四、外设产包 done 实测（12 台，不变）

> `catalog/家电影音与外设大类_目录_v2.jsonl` 实扫（2026-12-06），**12 台不变**：

- **5 家电**：dvd-player、cd-player、vhs-vcr、walkman-tpsl2、crt-tv。
- **7 外设**：apple-ii-joystick（P-IN-000013）、apple-ii-gamepad（P-IN-000008）、dial-up-modem（P-IN-000021）、crt-monitor（P-MO-000001）、monochrome-monitor（P-MO-000002）、floppy-drive-525（P-ST-000002）、dot-matrix-printer（P-PR-000001）。

## 五、v5 → v6 变更说明

1. 新增「350 轮新增两卡登记」表（家电外设谱系续_350O、通信外设谱系续_350P）。
2. 新增「apple-ii/apple-iie 转正登记」表。
3. done 实测滚动复核：外设 12 台不变；apple-ii/apple-iie 转正另记（不并入 12 台）。
4. v5 全量沿用，本卡另存 v6 不改 v5。

## 六、红线自查

纯索引、不产包、不改 jsonl、不 allocate、不下载任何东西；done 数（12 台）与 device_id 以目录 jsonl 实扫为准；另存 v6 不改 v5；只改 05 目录。
