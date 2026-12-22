# 343-M THIRD_PARTY 三件套复核

> 03 线 TASK-343-M 交付。逐包复核 03 侧 33 个内容包的 THIRD_PARTY.md 三件套（许可分档 + URL + 访问日期）与红线段。本卡只复核登记，不改包、不产包、不改 jsonl。

## 一、33 包逐包复核表

| # | 包 | 许可分档（实扫） | URL 数 | 日期数/格式 | 与 meta.sources | 红线段 | 结论 |
|---|---|---|---|---|---|---|---|
| 1 | altair-8800 | 原创,cc,licensed,visual_reference_only,需核实 | 5 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 2 | amiga-1000 | 原创,cc,GPL,licensed,visual_reference_only | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 3 | amiga500 | 原创,cc,GPL,licensed | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 4 | atari-st | 原创,cc,GPL,licensed | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 5 | bbcmicro | 原创,cc,licensed | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 6 | cdc-6600 | 原创,cc,visual_reference_only,需核实 | 2 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 7 | commodore64 | 原创,cc,licensed | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 8 | cray-1 | 原创,cc,visual_reference_only,需核实 | 2 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 9 | data-general-nova | 原创,cc,licensed,visual_reference_only,需核实 | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 10 | dynatac-8000x | 原创,cc,visual_reference_only | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 11 | edsac | 原创,公共领域,cc,licensed,visual_reference_only | 6 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 12 | edvac | 原创,公共领域,cc,licensed,visual_reference_only | 5 | 1/YYYY-MM-DD | 一致 | **无** | **不合格（缺红线段）** |
| 13 | eniac | 原创,公共领域,cc,licensed,visual_reference_only | 5 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 14 | hp-2100 | 原创,cc,licensed,visual_reference_only,需核实 | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 15 | ibm5150 | 原创,cc,licensed | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 16 | iphone | 原创,cc | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 17 | macintosh128k | 原创,cc,GPL,licensed,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 18 | manchester-baby | 原创,公共领域,cc,GPL,licensed,visual_reference_only | 5 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 19 | next | 原创,cc,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 20 | nokia-3310 | 原创,cc,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 21 | nokia-8110 | 原创,cc,需核实 | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 22 | palm-pilot | 原创,cc,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 23 | pdp11 | 原创,cc,licensed,visual_reference_only | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 24 | pdp8 | 原创,cc,licensed,visual_reference_only | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 25 | pet2001 | 原创,cc,GPL,licensed,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 26 | sparcstation-1 | 原创,cc,visual_reference_only,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 27 | system360 | 原创,cc,visual_reference_only | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 28 | trs80-model1 | 原创,cc,GPL,licensed,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 29 | univac-1 | 原创,cc,visual_reference_only,需核实 | 2 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 30 | vax11 | 原创,cc,licensed,visual_reference_only | 4 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 31 | vic20 | 原创,cc,GPL,licensed,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 32 | x68000 | 原创,cc,licensed,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |
| 33 | zx-spectrum | 原创,cc,GPL,licensed,需核实 | 3 | 1/YYYY-MM-DD | 一致 | 有 | 合格 |

**统计**：33/33 包具备许可分档列；33/33 具备 URL（每包 2–6 条）；33/33 具备 YYYY-MM-DD 访问日期且与 `meta.sources[].accessed_at` 唯一日期一致；32/33 具备明确红线段；1 包（edvac）缺红线段。

## 二、扫描命令输出（原文）

```text
foreach ($d in (Get-ChildItem 'D:\work\03\repo\content' -Directory)) {
  $tp = Join-Path $d.FullName 'THIRD_PARTY.md';
  if (Test-Path $tp) {
    $t = Get-Content -Raw $tp;
    $u = ([regex]::Matches($t, 'https?://')).Count;
    $dt = ([regex]::Matches($t, '20\d{2}-\d{2}-\d{2}')).Count;
    $tier = ([regex]::Matches($t, '原创|GPL|CC|licensed|visual_reference_only|需核实')).Count;
    "{0}|url={1}|date={2}|tier行={3}" -f $d.Name, $u, $dt, $tier
  }
}
```

实际输出 33 行，覆盖全部 33 包；每包 `url≥2`、`date≥2`（同一访问日期在表内重复出现，唯一日期为 1 个）、`tier行≥2`。日期结构核对另用 JSON 解析 `meta.json` 的 `accessed_at`，33/33 与 THIRD_PARTY 唯一日期一致，`diffs=[]`。

## 三、不合规项清单

| # | 包 | 不合规项 | 证据 | 严重度 |
|---|---|---|---|---|
| 1 | edvac | 缺「ROM/BIOS/固件不下载」红线段 | `D:\work\03\repo\content\edvac\THIRD_PARTY.md` 声明段仅说明原创与公共领域/视觉参考，未出现 ROM/BIOS/固件/不下载字样 | 低（该机无 ROM 依赖，但模板要求显式声明） |

其他 32 包：未发现缺分档、缺 URL、缺日期或日期格式异常。

## 四、整改建议（只登记，不改包）

1. **edvac**：在 `THIRD_PARTY.md` 声明段补一行「本包无 ROM/BIOS/固件依赖；如有相关镜像，一律不下载、不随附，用户自备」，使红线段显式化。
2. **分档大小写统一**：现有包同时使用 `cc` 与 `CC`、`visual_reference_only` 与「仅视觉参考」，建议后续模板统一为小写枚举 + 中文说明，避免扫描口径分歧（不影响现有 validate）。
3. **URL 与日期成对**：33 包均满足；建议后续保持「每条第三方资产一行、URL 与日期同列」的写法，便于机器扫描。
4. **原创占位盒声明**：33 包均已声明原创占位盒（8 顶点/12 三角面）；本卡抽验 vic20 为标杆（分档+URL+日期+红线段齐备）。

## 五、边界声明

本卡**只复核登记，不改包、不产包、不改 jsonl**；edvac 红线段补齐由包负责人后续执行，03 线不在本卡动任何 content 文件。

---

> 复核结论：33 包三件套整体合规（分档/URL/日期 33/33），红线段 32/33；唯 edvac 缺显式红线声明，已登记整改。
