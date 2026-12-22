# TASK-372-F 完成报告

**任务**：372-F firmware_refs 字段收尾复核卡（02 线），复核 firmware_refs 字段零使用收尾状态。
**交付物**：`docs/firmware_refs收尾复核_372F.md`，实测 **1965 字节**。

**执行摘要**：只读复核 firmware_refs 字段落地收尾：全量 **98 包** firmware_refs 均零使用（无包声明固件引用），与 352/357/362/367 结论一致、无回退；R-092（media:none 语义走 runtime.media_hint，emulator 已声明 / bios_required=false / bios_guide_url=null 三件套）保持 PASS（实测 manchester-baby 等 none 包）；schema `meta.firmware_refs` 可选数组形态（$defs.firmware_ref name 必填、additionalProperties:false）与 347-H 落地说明一致，schema 15701 字节未变。本轮 03 线并行 data-general-nova（emulator=simh-nova）未使用 firmware_refs，全量复测仍 0。verify_all 107/107、catalog_ref FAIL 0 佐证无回归。

**遗留/未做**：不产包、不改 schema、不改 validate.py；firmware_refs 就位未使用符合设计，不勾销不删字段；无包主动声明固件引用，不触发 0.3 升级。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；母本 367-F 记 97 包，本轮据实更正为 98 包（data-general-nova 并行入闸），非内容漂移。
