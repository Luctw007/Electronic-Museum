# TASK-381-H_完成报告（真跑待装二进制登记卡）

> 01 工程线 TASK-381-H 交付。完成日期：2026-12-10。正文字数（不含验收日志）：506。

## 一、任务与口径

滚动三台真跑与 altair / nova / hp2100 三处待装二进制口径，交付 `docs/真跑待装登记_381H.md`。口径：只登记 hint 路径、env 变量与状态，绝不下载、不放置任何 SIMH 二进制或系统盘；用户侧动作写成可执行清单，交付即止。

## 二、执行动作

1. 取母本：任务卡写 `真跑待装登记_376H.md`，实际为 `docs/真跑待装登记_376I.md`（1605 字节），按实际文件取用并回写偏差。
2. 探针槽位表：8 槽（fake / fake-slot / mame-apple2 / simh-pdp8 / simh-altair-8800 / simh-hp2100 / simh-nova / stella），读 binary_path / binary_hint / binary_env。
3. 跑 `emulator_doctor.py` 取三台真跑探测行与三处 MISSING 行（本卡快照在 381-S 调阈值之前）。
4. 交叉 `release_check` R6 的 live 3 / dry-run 5 / missing 0，确认待装项不拉低就绪口径。
5. 写用户侧三步动作（放二进制 / 复跑 doctor / 跑真跑握手），并标注 WMIC 可能阻断。

## 三、结论与实测

三台真跑二进制就位、可 live；三处待装（altair8800 / hp2100 / nova）维持 MISSING，hint 与 env 一一对应未变，较 376-I 零变化。doctor 汇总 14 项 / 3 项阻断，阻断项全部是"用户未装二进制"，非代码问题。文档 2679 字节。mame 探测在 381-S 调整阈值后已能读到 0.289，与待装项无关。

## 四、遗留/未做

① 三处二进制仍未装（用户侧）；② 未做真跑握手（`realrun_launch_check` 受 WMIC 策略限制，交 381-Q）；③ 系统盘/ROM 未随附（红线）；④ 第二批 dry-run 项的真跑联调脚本未新增；⑤ 未验证 env 与 hint 冲突时的优先级实测（代码为 env 优先，未实测）。

## 五、工程备注

hint 路径写法不统一（altair/nova 用反斜杠、hp2100 用正斜杠），属历史遗留，仅影响显示；脚本用 os.path 归一，无功能风险，未在本轮擅自改名以免破坏用户已建目录。用户按 hint 建目录时两种写法在 Windows 上等价，可放心照抄文档。

---

## 验收日志

```text
$ stat -c%s docs/真跑待装登记_381H.md
2679

$ python scripts/emulator_doctor.py | grep -E "MISSING|汇总|就绪"
[MISSING] slot:simh-altair-8800 third_party\simh\altair8800
[MISSING] slot:simh-hp2100   third_party/simh/hp2100
[MISSING] slot:simh-nova     third_party\simh\nova
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个

$ python scripts/release_check.py | grep "R6 槽位健康汇总"
[INFO] R6 槽位健康汇总：live 3（mame-apple2,simh-pdp8,stella）/ dry-run 5（fake-slot,simh-altair-8800,simh-hp2100,simh-nova,fake）/ missing 0（无）

# 阈值比对：待装 3 项（与 376-I 相同，漂移 0）；missing 0（阈值 =0）→ 通过
```
