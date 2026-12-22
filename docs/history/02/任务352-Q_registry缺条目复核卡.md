# 任务352-Q_registry缺条目复核卡（352-Q · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 352-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
在 347-I 补录 registry 30→34 条后，复核 emulators_registry 是否仍存缺条目（对照模拟器清单与槽位实盘），确认无新增缺口、34 条状态保持。只读复核，不改 registry 两份文件。

## 二、前置
- D:\work\02\repo\docs\emulators_registry.md（13460 字节）、emulators_registry.json（25397 字节）（347-I 补录后 34 条）
- D:\work\02\repo\docs\TASK-347-I_完成报告.md（补录来源：342-N/342-J 差异清单）
- D:\work\02\repo\docs\模拟器清单同步_347O.md（347-O 差异已勾销）
- D:\work\02\repo\docs\模拟器清单同步_352M.md（352-M 产物，若已出）
- D:\work\01\repo\01\slots\README.md（只读）、D:\work\01\repo\01\slots\emulators\（只读实盘 7 个 manifest）
- D:\work\其它信息\模拟器清单_20261106.md（只读）

## 三、交付物
D:\work\02\repo\docs\registry缺条目复核_352Q.md（新增，复核说明）：
①34 条现状核对——逐条登记（id/名称/许可/后端/槽位关联），确认 347-I 补录的 openmsx + SIMH 三台（simh-hp2100/simh-nova/simh-altair-8800）仍在册；
②缺条目复查——对照模拟器清单 + 槽位实盘 7 manifest，排查是否仍有「有槽位/有清单但 registry 未登记」条目，结论据实登记（预计无新增缺口）；
③与 352-M 三方对照衔接——registry 34 条 ↔ 模拟器清单 ↔ 槽位状态一致；
④结论——registry 无缺条目，34 条完整。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0（佐证未动引用结构）；
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → FAIL 0；
贴 34 条条目计数对比（34 维持）与四台补录条目字段摘录。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责。不改 emulators_registry.md/json、不改 01 线文件、不注册槽位、不建 manifest、不改 catalog registry.jsonl；许可按 342-D「已核实」登记、不臆造未核实许可。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-352-Q_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段。
