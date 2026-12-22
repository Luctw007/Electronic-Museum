# 任务341-Q_scale_bench_10k基准复跑卡（341-Q · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 341-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

复跑 scale_bench.py 三档（1k / 5k / 10k）万级目录基准，登记 10k 条目基准耗时四项指标（摄取秒 / 路径查询 / 关键词查询 / 内存峰值），产出基准存证供趋势对比。

## 二、前置（先读）

1. `D:\work\01\repo\01\scripts\scale_bench.py` —— 先跑 `--help`（合成 1k/5k/10k 条目录，`--max/--sizes` 参数）。
2. `D:\work\01\repo\01\scripts\catalog_ingest.py` —— 被测 Catalog 类（只读头部）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\scale_bench_341Q.md`（新增 ≥800 字节）：
  1. 三档基准表转录（n / ingest_s / path_query_ms / find_query_ms / peak_mb）；
  2. 10k 条目基准耗时登记（四项指标 + 运行时间与退出码）；
  3. 贴输出尾部；
  4. 口径声明（合成条目、本机环境，仅供趋势对比，不与其他环境直接比较）。
- [ ] `D:\work\01\repo\01\docs\TASK-341-Q_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\scale_bench.py --help` → 贴用法段。
2. `python D:\work\01\repo\01\scripts\scale_bench.py`（默认 --sizes 1000,5000,10000）→ 贴三档表尾部 + rc=0。
3. 自证：贴 10k 行四项指标登记 + 存证 md 字节数（>800）。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；01 线任务书不含任何 git 条款。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-341-Q_完成报告.md`（500-600 字；必须贴第 四 节每条命令原始日志与退出码；必须写「遗留/未做」段）。
