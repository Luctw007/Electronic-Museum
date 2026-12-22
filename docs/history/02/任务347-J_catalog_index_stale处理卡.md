# 任务347-J_catalog_index_stale处理卡（347-J · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 347-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
承接 342 轮遗留第 7 条（catalog_index 01 线分片索引 stale：888 条 vs 目录 1583 条）与 342-O「27 片 vs 24 片口径」差异，产出 02 侧口径统一说明与重建交接单。只读核查 + 出交接单，不改 01 线 catalog_index。

## 二、前置
- D:\work\02\repo\docs\分片健康_342O.md（342-O 产物：27/27 片一致、总和 888、格式错 463、stale 落后 registry）
- D:\work\02\repo\docs\TASK-342-O_完成报告.md
- D:\work\01\repo\01\catalog_index\manifest.json（只读，27 片声明）
- D:\work\01\repo\01\catalog_index\（只读，27 个 jsonl）
- D:\work\02\repo\tools\index\collect_index.py（分片索引生成器）
- D:\work\02\repo\docs\catalog\registry.jsonl（1583 行，只读）
- D:\work\02\repo\docs\全包索引.md

## 三、交付物
D:\work\02\repo\docs\catalog_index_stale处理_347J.md（新增，02 侧口径统一说明 + 重建交接单）：
①口径统一——「24 片 / 1583 行」为任务书历史预设口径，「27 片 / 888 行」为 01 线 catalog_index 实盘（v1 时代 stale 快照），二者非同一对象：27 片 = 01 线展陈分片现状、1583 = 当前目录/registry 权威条数，逐条说明口径边界；
②stale 实况——888 条落后于 registry 1583 条、格式错 463（stale 快照内 03 线 slug id，当前目录已迁移格式错 0）、均衡健康 max 126 ≪ 5000（内容健康但总量落后）；
③重建交接单——列 01 线重建所需输入（registry 1583、当前目录五文件、collect_index.py 当前实现）、期望产出（27 片 = 目录 1583、格式错 0）、本线只登记不改的边界；
④与 347-I（registry 补录）、347-O（模拟器清单同步）的交叉依赖登记。

## 四、验收证据要求
贴片数/各片行数/总和/重复数/格式错数核对输出（可用一次性只读脚本，脚本若落盘必须落在 D:\work\02\ 内）；
只读操作，不改 01 线 catalog_index 任何文件；
`python D:\work\02\repo\tools\validate\catalog_ref_check.py` → REF-01~04 全 0、FAIL 0。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不重跑/不修改 collect_index.py、不改 01 线 catalog_index、不改 registry；重建属 01 线职责，本卡只出交接单。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-347-J_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段（含重建移交 01 线）。
