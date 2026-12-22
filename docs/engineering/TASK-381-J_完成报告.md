# TASK-381-J_完成报告（emulator_doctor 体检复核卡）

> 01 工程线 TASK-381-J 交付。完成日期：2026-12-10。正文字数（不含验收日志）：527。

## 一、任务与口径

复核 `scripts/emulator_doctor.py` 的三态体检（含 nova / hp2100 / altair），交付 `docs/emulator_doctor体检复核_381J.md`。口径：三态只认 OK / MISSING / HINT，阻断项必须归因到"待装二进制"或"代码问题"二者之一；体检耗时如实记录，不美化。

## 二、执行动作

1. 取母本：任务卡写 `emulator_doctor体检复核_376J.md`，实际为 `docs/emulator_doctor体检复核_376K.md`（1952 字节），按实际文件取用并回写偏差。
2. 跑 `python scripts/emulator_doctor.py` 并计时，抓尾部全部 14 行三态与汇总、就绪两行。
3. 与 376-K 对照：项数、阻断数、mame 版本、槽位数、WMIC 提示五项。
4. 归因 mame 版本行的变化：结合 381-S 的阈值调整（15s→45s）判断"此前失败属阈值问题，非二进制损坏"。

## 三、结论与实测

14 项 / 3 项阻断（全为待装二进制）与 376-K 一致；**mame 版本由"探测失败 timed out after 15 seconds"变为"0.289 (mame0289)"**，因 381-S 调整阈值后 mame 的约 30s 启动等待不再被判超时。这说明过去两轮记录的不是"环境异常"而是"阈值口径缺陷"。三态分布：OK 9 / MISSING 3 / HINT 2。就绪判定"三台真跑二进制齐 · 介质目录 0 个"不变。耗时 93s（两次 mame 探测各约 31s）。文档 2515 字节。

## 四、遗留/未做

① WMIC 黑名单拦截仍在（环境侧，见 381-Q）；② 介质目录 0 个，用户侧未放系统盘；③ 三处待装二进制仍 MISSING；④ 体检未加"探测耗时"字段（本轮以外部计时记录，未改脚本布局）；⑤ 未做 doctor 的 CI 化；⑥ 未对 mame 之外的后端做耗时基线（simh/stella 均秒回，暂无必要）。

## 五、工程备注

本轮代码改动（doctor 阈值）发生在 J 卡复核之前，故本文引用的是调整后的输出；调整前的失败输出保留在 381-S 的对照小节，两处口径可互相印证，不重复跑第二遍（省一次 90s 体检）。"探测耗时"字段是否入表留待统筹决定，本线不擅自改脚本输出布局。

---

## 验收日志

```text
$ stat -c%s docs/emulator_doctor体检复核_381J.md
2515

$ python scripts/emulator_doctor.py | grep -E "mame|汇总|就绪"
[OK] mame_binary        \\LUCTW\work\01\repo\01\third_party\mame\mame.exe ver=0.289 (mame0289)
[OK] slot:mame-apple2   \\LUCTW\work\01\repo\01\third_party\mame\mame.exe ver=0.289 (mame0289)
汇总：14 项，3 项阻断（MISSING/FAIL）
部署就绪判定：三台真跑二进制 齐 · 介质目录已建 0 个

$ time python scripts/emulator_doctor.py >/dev/null
real   1m33s          # 93s，两次 mame 探测约占 62s

# 阈值比对：阻断 3 ≤ 基线 3 → 不恶化；mame 版本可读（0.289）→ 由不可读转可读
# 调整前对照（381-S）：ver=（探测失败: ... timed out after 15 seconds）
```
