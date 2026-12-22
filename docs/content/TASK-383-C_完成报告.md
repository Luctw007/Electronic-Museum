# TASK-383-C_完成报告（第四批产包续卡（下一台试产））

> 03 内容线 TASK-383-C 交付。完成日期：2026-12-10。正文字数（不含验收日志）：581。

## 一、任务与口径

按 02 线 allocate 前置三条件（真号在册、反链可填、许可三件套可写）选第四批下一台：选 `Motorola StarTAC`（M-MP-000027），理由是真号在册、目录行 planned 可回填、许可三件套可写，且为 348-F 九台清单中第一台未产机型。要求五件套齐备、validate FAIL 0、回填目录 1 条。

## 二、执行动作

自建七装配体（上盖、下机身、铰链、键盘、显示、主板、电池）与十六元件；写 meta.json、runtime.json、encyclopedia.md、annotations（24 role + 10 flow）、7 个原创低模 glTF（两段盒体）、MESHES.md、THIRD_PARTY.md；逐件跑 validate、model_check、budget_check；回填 `通讯与移动大类_目录_v3.jsonl` 的 M-MP-000027（只改 1 行、保留 CRLF、无 BOM）。

## 三、结论与实测

validate **91 条 PASS / FAIL 0**；model_check MR-01~04 全过；7 件 budget 均 **16 顶点 / 24 三角面**；百科 2,791 汉字（门槛 2,500）；annotations 34 条、flow 孤儿 0。目录 103,156 → 103,197 B（+41 B），done 6→7。首次校验曾报 R-018（缺 whole_role）与 R-060（role 含「需核实」）两项 FAIL，补 whole_role、清未定标记后复跑通过。

## 四、遗留/未做

第四批仍余 4 台（TI-99/4A、Palm III、Manchester Mark 1、IBM 701）；`runtime.emulator=none`，GSM 功能机无成熟模拟器，翻盖开合以装配演示承载，未做动画 timeline（需 C4 级文案与相机参数，另卡）。尺寸、88 克重量、屏规格、铰链结构均标「需核实」。THIRD_PARTY 中 MESHES 口径曾误写 12/20，按实测改为 16/24。

## 五、工程备注

临时生成脚本交付前删除；未下载任何 ROM / 固件 / 贴图；材质仅 baseColorFactor，纹理数 0。回填行按原 `", "` 风格序列化，避免整表格式漂移。

包内 7 个网格的坐标已写入顶点，`transform` 保持原点，后续若要按真实装配关系重排须整包重算，避免与上盖压叠。百科与 annotations 的「需核实」只出现在说明性文件，标注文本内一处未留，符合 R-060 的硬约束。

新包的五件套字段全部照 osborne-1 骨架移植，只把品类相关字段改写，因此校验条数从 84 变为 91（多出 7 条来自装配体与元件的数量差）。这说明 validate 的条数与包结构相关，而不是固定值，后续比较条数时须同时看装配体与元件数。
---

## 验收日志

```text
stat: meta 15,377 B / runtime 1,271 B / encyclopedia 11,022 B（2,791 汉字）/ annotations 9,214 B
      assemblies/MESHES.md 2,250 B / THIRD_PARTY.md 2,741 B / 7 glTF 1,978–1,996 B
validate: 总计 91 条：PASS 91，FAIL 0
model_check: 7 网格 MR-01~04 全过，FAIL 0 WARN 0
budget_check（逐件 7 次）: 顶点 16 / 三角面 24（精确）
目录回填: 通讯 v3 103,156 B → 103,197 B（+41 B，1 行）；done 6→7，planned 300→299；CRLF 保留、无 BOM
```
