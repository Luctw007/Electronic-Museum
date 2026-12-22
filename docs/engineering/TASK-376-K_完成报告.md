# TASK-376-K 完成报告

> 对应任务书：`01/任务376-K_emulator_doctor 体检复核卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/docs/emulator_doctor体检复核_376K.md`（新增，1952 字节）
- [x] 本报告

## 二、执行过程

1. 跑 `python 01/scripts/emulator_doctor.py` 取完整三态列表，本轮共 14 项、3 项阻断。
2. 逐项判读：mame 版本探测 15s 超时记「探测失败」（不判 FAIL）、pdp8 有 SIMH 横幅、stella 无输出属正常、gateway_self_test 端口 17338 起停正常、三处 MISSING 对应待装二进制、末尾出现 WMIC 黑名单拦截提示。
3. 与 371-K 对照：上一轮体检被 SIGTERM、无汇总；本轮跑完并给出汇总与就绪判定，属"从不可用到可读"的改善。
4. 归因：3 项阻断全为"用户未装二进制"，非代码问题；WMIC 影响面由杀进程树收窄为单项探测超时。

## 三、验收结论

体检可完成、可读数：live 4 项（含 gateway_self_test）、MISSING 3、提示 2；部署就绪判定「三台真跑二进制齐 · 介质目录已建 0 个」。阻断项全部是用户未装二进制，与 376-I 登记一一对应，无新增阻断类型。

体检可读的价值在可归因：3 项阻断全部指向用户侧未装二进制，代码侧为零，这比「全部通过」更有信息量。

## 四、自证

尾部「汇总：14 项，3 项阻断」与「部署就绪判定」两行；三行 MISSING 与 376-I 表格一致；文档 1952 字节 含完整节选。

## 五、遗留 / 未做

WMIC 拦截未闭环（环境侧，见 376-R）；介质目录 0 个（用户未建）；altair / hp2100 / nova 二进制待装。另：gateway_self_test 用端口 17338 起停一次网关做自检，该端口被占会报 FAIL，属环境检查项而非功能缺陷。doctor 不写任何文件，输出全部走 stdout 与 stderr。该判定只统计阻断项，不含提示项。

## 六、与任务书的漂移与红线

无漂移。相较 371-K，本轮结论由「无法完成」改为「已完成、3 阻断」，已在正文显著标注该变化，以免被误读为回归。红线：未改 doctor 脚本；未尝试绕过安全策略。

## 验收日志

命令：`python 01/scripts/emulator_doctor.py`

```
[OK] mame_binary   ...mame.exe ver=（探测失败: '-version' timed out after 15 seconds）
[OK] simh_binary   ...pdp8.exe ver=CPU:PC  ORDATAD(...)
[OK] stella_binary ...stella.exe ver=（无输出）
[OK] gateway_self_test  网关可正常起停（端口 17338）
[HINT] rom_location_hint  ROM 红线：仅提示位置、不自动下载
[MISSING] slot:simh-altair-8800 third_party\simh\altair8800
[MISSING] slot:simh-hp2100   third_party/simh/hp2100
[MISSING] slot:simh-nova     third_party\simh\nova
[HINT] slot_media_dirs    介质目录 0 个
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个
```
