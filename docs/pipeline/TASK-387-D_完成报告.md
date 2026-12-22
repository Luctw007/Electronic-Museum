# TASK-387-D_完成报告（许可台账滚动核查卡 v17）

> 02 管线线 TASK-387-D 交付。完成日期：2026-12-10。正文字数（不含验收日志）：525。

## 一、任务与口径

本卡把许可台账从 v16 滚到 v17，登记 382 轮之后新增包 motorola-startac 的许可结构，并复核待核实项与台账漂移。口径：只读包内 `THIRD_PARTY.md` 与 `meta.json`，不下载许可证原文、不改台账原文、不改 03 线文件；无来源一律「需核实」，不臆造结论。

## 二、执行动作

1. 读 `03/repo/content/motorola-startac/THIRD_PARTY.md` 与 meta：7 个 gltf 全为 03 线自建原创低模（16 顶点 / 24 三角面），材质仅 baseColorFactor、无 image 引用；
2. 逐行登记三个来源档位：Wikipedia（cc，文档索引）、Computer History Museum（visual_reference_only，未取用图片）、文案与标注（原创）；
3. 核 runtime 口径：emulator=none、bios_required=false、bios_guide_url=null，R-092 media:none 断言成立；固件、基带镜像、SIM 应用均不入库；
4. 复核存量三包（osborne-1 / nokia-5110 / hp-2100）不变，未改其 THIRD_PARTY 原文；
5. 跑 catalog_ref_check 与 id_registry 交叉核对：100 包 / 1583 行，REF-01~04 全 0、FAIL 0，未使用 0。

## 三、结论与实测

v17 实测 **3458 字节**（v16 2907，+551）；台账表 10 行（表头 + 分隔 + 8 条资产/口径行）。新增包许可结构合规、无第三方再分发资产；唯一新增待核实项为 GSM 功能机模拟器（MAME handheld 驱动等）覆盖度与许可。台账漂移为零：100 包 / 1583 目录行，与 registry、目录使用三者相等。

## 四、遗留/未做

候选模拟器许可（mini-vmac / PCem / MAME / SIMH / Fuse / Snes9x / Mesen）仍未取得原文；hp-2100 的 SIMH 版本条款仍「需核实」；BlackBerry 850 固件仍仅清单级引用、不入册。未下载任何许可证文本；未做 git 操作；零联网零下载。

## 五、工程备注

- 台账只登记「新增包 + 待核实滚动 + 漂移复核」三段，历史行以引用母本方式承接，避免全文复制造成双份维护。
- 本轮把「原创低模顶点/三角面」与「无 image 引用」并列登记，便于 S 卡建模预算复核交叉引用。
- 跨线包数用 03（40）+ 05（60）= 100 与 catalog_ref 的 100 双向验证，排除单脚本口径偏差。

---

## 验收日志

```text
$ stat -c %s docs/许可台账滚动核查卡_v17.md docs/许可台账滚动核查卡_v16.md
3458   v17
2907   v16（母本未改）
$ grep -c "^|" docs/许可台账滚动核查卡_v17.md
10
$ python tools/validate/catalog_ref_check.py
内容包 100 个，目录条目 1583 行；REF-01 0 / REF-02 0 / REF-03 0（未使用 0）/ REF-04 0；FAIL 0
$ python tools/index/id_registry.py --report
A148 / C505 / E0 / G421 / M306 / P203 / X0 = 1583
阈值比对：包数 100 = 40 + 60，与 catalog_ref 一致  ✔
```
