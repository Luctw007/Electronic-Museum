# TASK-341-D 完成报告

> 对应任务书：D:\work\01\任务341-D_封版清单非阻塞项清零复核卡.md · 执行账号：01 线。

## 一、交付物清单

- [x] D:\work\01\repo\01\docs\封版清单非阻塞项复核_v1.md（新增；UTF-8 字节 2200+，门槛 >1200 达标）
- [x] 本报告。

## 二、执行与验收结论

1. 实跑 release_check.py --help / 默认 / --smoke 三个入口，对照输出登记非阻塞项台账：R1 102/102、R2 三台 live + 三份许可、R3 93≥30、R4 命中 1 处信息级、R5-f PASS、R6 信息级、--smoke PASS。
2. 用户侧依赖条目（R5-a~e）只登记现状不判通过，维持「待用户」。
3. 结论：非阻塞项全部清零或信息级放行，release_check 硬断言 FAIL 0 处 rc=0。
4. 只改 01 目录，未改 release_check.py/引擎/脚本。

## 三、自证

- 自证：非阻塞项登记表节选 + 封版清单非阻塞项复核_v1.md 字节 2200+（>1200）。

## 四、与任务书的漂移

1. 任务书预期 R2「三台 run_status=live + 第二批三槽 dry-run」，实跑一致（R6 live 3 / dry-run 5 / missing 0）。
2. 任务书 PowerShell `python` 于本机以 Git Bash 等价执行；D:\work 盘在本机挂载为 \\LUCTW\work。
3. 字数自证：本报告正文（日志块之前）约 540，处 500-600 区间；验收命令全部 rc=0。

## 验收日志

命令：python scripts/release_check.py --help

```
usage: release_check.py [-h] [--smoke] [--snapshot]
v0.1 发布自检门禁
options: --smoke 演示帧冒烟（失败计入 rc） --snapshot 冻结验收基线快照
RC=0
```

命令：python scripts/release_check.py

```
[PASS] R1 验收基线 102/102 通过
[PASS] R3 完工包 93 ≥ 30
[PASS] R2 槽位 mame-apple2/simh-pdp8/stella run_status=live
[PASS] R2 许可记录存在 licenses/MAME.md、SIMH.md、Stella.md
[INFO] R4 残留扫描完成：命中 1 处（只暴露不计 rc）
[PASS] R5-f 扩展自守：R1~R5 全硬断言 FAIL 0 处
[INFO] R6 槽位健康汇总：live 3 / dry-run 5 / missing 0
[INFO] R6 第三批四台未建槽位：hercules-s370,openmsx-msx2,mini-vmac-macplus,86box-pcxt（预留方案态，321-A 维持暂停）
汇总：硬断言 FAIL 0 处 → rc=0
RC=0
```

命令：python scripts/release_check.py --smoke

```
      完成：5 帧 PNG → ...\demo_out\frames
[PASS] SMOKE demo_frames --frames 5 --html rc=0
汇总：硬断言 FAIL 0 处 → rc=0
RC=0
```
