# 任务351-B_catalog_index重建卡（351-B · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 351-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

承接 02 线 347-J 移交的 catalog_index 重建：当前 01 线 `catalog_index/` 27 片共 888 条为 stale 快照（落后 registry 1583 条，落后 695 条，历史格式错 463），重建分片/索引对齐当前目录权威 1583 条，并跑 `catalog_ingest.py` 复验。本卡是 351 轮唯一动 catalog_index 分片的卡。

## 二、前置（先读）

1. `D:\work\02\repo\docs\catalog_index_stale处理_347J.md` —— 02 线移交单（口径统一 + 重建交接单，27 片/888 条 vs 1583 条口径边界）。
2. `D:\work\02\repo\docs\catalog\registry.jsonl` —— 权威条数 1583 条（重建输入之一，只读）。
3. `D:\work\03\repo\docs\catalog\计算机大类_目录_v2.jsonl`、`通讯与移动大类_目录_v3.jsonl`、`D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`、`游戏机与手持大类_目录_v2.jsonl`、`电子宠物类_目录增补_v1.jsonl` —— 当前目录五文件（重建输入，只读）。
4. `D:\work\01\repo\01\catalog_index\manifest.json` —— 现有 27 片 manifest（重建对象对照）。
5. `D:\work\01\repo\01\scripts\catalog_ingest.py`、`catalog_ref_ci.py` —— 复验工具（--from-work --stats / --gate）。
6. `D:\work\02\repo\tools\index\collect_index.py` —— 02 线当前实现参照（只读）。

## 三、交付物

- [ ] `D:\work\01\repo\01\catalog_index\`（重建，落在 `D:\work\01\` 内）：
  1. 重建 27 片（或按 taxonomy 中分类重算片数）jsonl 分片 + `manifest.json`，总数 = 目录 1583、格式错 0、重复 0；
  2. 每条含当前目录权威 id（有前缀 slug id），对齐 02 线 schema 口径，不再出现 v1 时代无前缀 id；
  3. 片内均衡健康（max ≪ SHARD_MAX，无超限片）。
- [ ] `D:\work\01\repo\01\docs\catalog_index重建_351B.md`（新增）：记录重建输入、片数/总数变化（888→1583）、格式错/重复清零、复验命令结果转录。
- [ ] `D:\work\01\repo\01\docs\TASK-351-B_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\catalog_ingest.py --from-work --stats` → 尾部 `目录条目 1583` + `格式错 0` + `重复 0` + `RC=0`（贴原始输出与退出码）。
2. `python D:\work\01\repo\01\scripts\catalog_ref_ci.py` → REF-01 悬空 0 / REF-02 反链缺失 0 / REF-03 台账漂移 0 / REF-04 形态非法 0，FAIL 0（贴尾部）。
3. 自证：贴重建后 `manifest.json` 片数/总数节选 + `catalog_index重建_351B.md` 的 888→1583 变化段节选。

## 五、积分上限

≤ 240 积分（重建 + 复验卡，实际按 50-100 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责，本线不做任何 git 操作；不擅自改 02 线 collect_index.py 与 registry，重建输入只读；目录权威 1583 若有新增条目差异，在报告内注明而非臆造。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-351-B_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段，含片数与总数最终值）。
