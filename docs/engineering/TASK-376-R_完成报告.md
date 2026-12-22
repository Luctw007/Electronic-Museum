# TASK-376-R 完成报告

> 对应任务书：`01/任务376-R_WMIC 拦截处置落地卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/docs/WMIC拦截处置落地_376R.md`（新增，1776 字节）
- [x] 本报告

## 二、执行过程

1. 静态核查：`grep -rn "wmic\|WMIC" scripts/ gw/` 得 0 命中，确认脚本无字面引用，问题不在自己代码里。
2. 动态复现：跑 emulator_doctor，末尾出现系统策略提示「PROGRAM BLOCKED BY SECURITY POLICY … WMIC.exe (C:\Windows\System32\wbem\WMIC.exe) … cannot be approved or bypassed」。
3. 归因链：doctor 探测二进制版本 → mame.exe 内部调 WMIC → 命中黑名单 → 该子探测超时（本轮）或被 SIGTERM（371 轮）。
4. 路径选择：三条路径（放开策略 / 纯 Python 探测 / 维持注记）中仍选维持，因放开权在统筹与环境侧，改探测口径需 02 线规范侧同意。

## 三、验收结论

维持注记不闭环：脚本无字面 WMIC，改脚本无意义；拦截属环境侧黑名单，01 线无权放开。影响面较 371 轮收窄——体检本体跑完（14 项 3 阻断），只有 mame 版本探测降级为"探测失败"，且已明确不判 FAIL，不污染门禁结论。

维持注记的代价已写明：doctor 每次会多一次超时探测，但不影响 rc 与就绪判定，也不改写其他探测项的结果。

## 四、自证

grep 0 命中原文；策略提示原文；doctor 本轮汇总「14 项，3 项阻断」；文档 1776 字节 含三条处置路径与推荐顺序。

## 五、遗留 / 未做

`realrun_launch_check.py` 仍无法完整补跑；处置权在统筹与用户侧，放开策略后需补跑一次并回写本注记。另：不以改 PATH 指向替代实现、也不加规避写法规避黑名单，避免用工程手段绕过安全策略。grep 范围含 gw/ 与 scripts/ 两目录，未漏子目录。该结论与 371-R 一致。

## 六、与任务书的漂移与红线

无漂移。相较 371-R 补充"影响面收窄"的实测差异，避免沿用旧结论。红线：未尝试绕过安全策略、未改脚本规避拦截、未改系统配置。

## 验收日志

命令：`grep -rn "wmic\|WMIC" . --include=*.py`

```
（0 命中）
```

命令：`python 01/scripts/emulator_doctor.py`（末尾系统提示）

```
PROGRAM BLOCKED BY SECURITY POLICY - The sandbox prevented a program on the
configured Program Blacklist from starting:
  - WMIC.exe (C:\Windows\System32\wbem\WMIC.exe)
This block cannot be approved or bypassed from the current command.
```
