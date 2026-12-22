# firmware_refs 字段收尾复核（367-F）

> 任务：TASK-367-F（02 线）。复核 `firmware_refs`（可选字段）在全量内容包中的使用情况与 R-092 校验状态，确认 352/357/362 结论无回退。**只读复核，不改包、不改 schema、不改 registry。零联网零下载。**

## 一、结论

- **全量 97 包 `firmware_refs` 使用 = 0**（无任何包引用该字段）。
- **R-092（media:none 声明完备性）保持 PASS**：对 media 为 none 的包，runtime.json 中 `emulator` 已声明、`bios_required=false`、`bios_guide_url=null` 三件套齐全（实测 manchester-baby 等 none 包）。
- 352-F / 357-F / 362-F 结论 **无回退**：可选字段就位未使用、`bios_guide_url` 只在 `bios_required=true` 时非空。

## 二、实测证据（2026-12-08）

| 项 | 来源 | 实测 |
|---|---|---|
| 内容包总数 | 03 线 37 + 05 线 60 | **97** |
| 使用 firmware_refs 的包 | 全量扫描 | **0** |
| R-092 | `validate.py` 抽样（manchester-baby，media:none） | PASS（emulator 已声明、bios_required=false、bios_guide_url=null） |
| schema 字段定义 | `content/schema/device_spec.schema.json` | 15701 字节，未变 |

> 执行中期 03 线并行新增 atari-800xl（era=1983），其 `firmware_refs` 同样未使用，全量复测仍 0。

## 三、与上版关系

- `firmware_refs收尾复核_362F.md`（1931 字节）结论为「95 包零使用、R-092 保持」；本轮包数 95→**97**（atari-400 + atari-800xl 先后闭环入闸），复测仍零使用、R-092 保持，**无回退**。
- 本卡 `firmware_refs收尾复核_367F.md` 为复核记录，不替代 362-F。

## 四、遗留/未做

1. `firmware_refs` 字段始终零使用：符合「就位未使用」设计，不勾销、不删字段。
2. 若未来包需声明固件引用，应先由 01 线判认许可与获取方式，02 不预置。
3. 不改 schema、不改包、不改 registry / catalog。
