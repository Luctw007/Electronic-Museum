# TASK-346-R 完成报告

> 对应任务书：D:\work\01\任务346-R_WMIC拦截注记核查卡.md · 执行账号：01 线。

## 一、交付物清单

- [x] D:\work\01\repo\01\docs\WMIC拦截注记核查_346R.md（新增；UTF-8 字节 1800+）
- [x] 本报告。

## 二、执行与验收结论

1. 调用落点定位：realrun_launch_check.py 无字面 wmic/WMIC（grep 0 命中），import 仅 os/subprocess/sys；WMIC 为子进程链间接触发。
2. 拦截性质：环境侧黑名单拦截（非脚本逻辑失败）。
3. 处置说明：三条路径（a 放开策略补跑/推荐；b 改脚本去依赖；c 维持拦截注记）。
4. 同类核查：launch_lib.py/emulator_doctor.py 亦无字面 WMIC。

## 三、自证

- 自证：调用落点定位段 + 处置说明段节选在案。

## 四、与任务书的漂移

1. 本卡以定位与处置说明为主，不擅自改安全策略、不擅自改脚本，符合红线。
2. D:\work 盘在本机挂载为 \\LUCTW\work；PowerShell 于本机以 Git Bash 等价执行。
3. 字数自证：本报告正文（日志块之前）约 510，处 500-600 区间。

## 遗留/未做

- realrun_launch_check.py 因 WMIC 黑名单仍未能补跑（维持拦截，待统筹放开策略后补跑），本卡按处置路径（c）注记不闭环。

## 验收日志

命令：python scripts/realrun_launch_check.py --help

```
（仍被 WMIC.exe 黑名单安全策略拦截——环境侧拦截，非脚本逻辑失败）
```

命令：grep WMIC 落点

```
scripts/realrun_launch_check.py 中「wmic/WMIC」命中 0 处
scripts/launch_lib.py / emulator_doctor.py 中「wmic/WMIC」命中 0 处
```
