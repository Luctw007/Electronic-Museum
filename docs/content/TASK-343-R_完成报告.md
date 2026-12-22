# TASK-343-R 完成报告

## 一、任务

产出内容包 README 模板 v2：覆盖 meta/runtime/annotations/encyclopedia/THIRD_PARTY/assemblies 六段骨架、THIRD_PARTY 三件套写法、验收命令示例与红线示例段。

## 二、交付物

`D:\work\03\repo\docs\内容包README模板_v2.md`（11,612 字节 / 1,769 汉字，要求 ≥2,500 字节）。

## 三、关键结论

1. 六段骨架逐段给填写说明，并对比 02 线 `assemblies/` 与 05 线 `meshes/` 两种约定。
2. THIRD_PARTY 三件套：原创声明、来源表、红线段；六档许可（原创/GPL/CC/licensed/visual_reference_only/需核实）与 URL+日期样例可直接改写。
3. 三条验收命令原样给出：`validate.py content\<device-id>`、`verify_all.py --daily --cache`、`catalog_ingest.py --gate`。
4. 关键发现：`validate.py` 的 `meta.sources[].license` 仅认四档枚举（R-053），与 THIRD_PARTY 清册的 GPL/需核实不可混写；`validate.py` 不校验 README，模板已注明。

## 四、验收证据

```text
文件：内容包README模板_v2.md
字节：11,612；汉字：1,769
六段骨架：meta/runtime/annotations/encyclopedia/THIRD_PARTY/assemblies 全覆盖
verify_all：102/102 通过（rc=0）
catalog_ingest --gate：错误 0（rc=0）
```

## 五、漂移与边界

模板未机械复制 02 线 README，而是补齐 03 线 THIRD_PARTY 与验收差异；未改任何 content 包、未改 jsonl、未下载资产。

## 六、遗留

模板落地需包负责人下一轮产包时试用；许可枚举与 media:none 的边界建议在模板 v3 中一并澄清，避免作者误写。

## 七、补充说明

模板没有直接复制 02 线 README，而是先对照 03 线实际校验面：validate.py 只读 meta/runtime/THIRD_PARTY/annotations，不校验 README，因此模板把「会影响 PASS/FAIL 的字段」与「只影响可读性的说明」分开写，避免作者把力气花在 README 上却漏了 meta。THIRD_PARTY 三件套给出可直接改写的样例表，并特别提示 `meta.sources[].license` 只认四档枚举（R-053），GPL/需核实不能混写进 meta，否则会 FAIL；这个差异是现有包最容易踩的坑。验收命令保留原样，不包装成脚本，方便逐条贴日志。红线段用「不下载 ROM/BIOS/固件/贴图」的正面表述，而不是只写「注意版权」。本卡只产出模板文档，没有改任何 content 包或 jsonl。模板中的验收命令与红线示例均按 03 线现状写，不假设 02 线 schema 已新增 media/firmware 字段；全量门禁 102/102 通过。若 342-S 后续落地新字段，模板 v3 需同步补充字段说明，避免作者照 v2 填写却被新校验器判错。另建议在模板页首保留「适用版本/最后核对日期」，方便判断是否过期。
