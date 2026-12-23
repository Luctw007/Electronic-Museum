# TASK-399-B 完成报告（台本 406 号 · 真跑三台演示台本 v11）

## 一、交付物
新增 `docs/experience/design/406_真跑三台演示台本v11.md`（母本 388 号 v10，388 原文不覆盖），字节数 **9448**。

## 二、变更摘要
1. 卷首元数据滚动：任务 394-B→399-B，上游母本 370→388 号，日期 2026-12-24，版本 v10→v11。
2. §2 四台 runtime 只读复测改为新单目录 `content/` 路径重读：emulator、output_sinks、input_map 动作数（57/8/12/8）四台全同值；新增 version 字段登记，发现两处漂移并标 [需核实]——apple-ii `version=0.287` 与旧记 0.307 不符、atari-2600 `version=7.0` 与旧记 7.0c 不符，不改 §1 主表、待 01 线裁定。
3. 新增结论五：pdp8 首次出现 `assemblies` 目录（5 文件），v10 记「—」，登记为拆解件上线。
4. §7 包面口径由「42 包」抬为「104 包单目录面」，三件新包仍只登记不进四台。
5. §9 遗留扩为 B-1~B-9（新增 version 漂移两项、pdp8 assemblies 一项）。

变更段节选（§2 表 apple-ii 行）：「emulator=mame，version=0.287，output_sinks=crt_internal + speaker_0 + led_power，input_map 动作数 57，与 v10 对比：同值（version 漂移待核）」。

## 三、复测方法
以只读方式打开 `content/<包>/runtime.json` 比对 emulator / version / output_sinks / input_map 四字段，件数按 `assemblies/` 目录内文件个数计数；全程未改任何源文件、未联网、未触碰 D:/work。

## 四、遗留/未做
- 四台真跑介质仍未到，D1~D6 彩排勾位全 [待实机]，未做实机回填；四台无一台升级，三档状态维持原口径，未写「已通过」。
- apple-ii/atari-2600 两处 version 漂移仅登记未裁定，未改 §1 主表。
- altair-8800 SIMH 二进制 + 许可仍未到位（version 占位 0.0.0）。
- 未做 git 操作、未下载任何二进制/ROM/贴图、未搬运 IP 专属标志。

## 五、漂移回写
任务书交付物路径 `D:/work/04/repo/docs/design/406_...md` 已按路径映射译为 `D:/Electronic Museum/docs/experience/design/406_...md`；报告路径同译。交付物无内容漂移，仅路径名随新结构调整。

## 六、备注
pdp8 assemblies 新见结论与 408/409 号共用并互相引用，后续任一处改数须三卡双向同步；本卡未新增 event_id、未代 01 线登记键名。
