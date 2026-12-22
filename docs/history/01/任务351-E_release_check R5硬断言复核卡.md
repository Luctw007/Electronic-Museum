# 任务351-E_release_check R5硬断言复核卡（351-E · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 351-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

346-G 的滚动复核：实跑 `release_check.py`，复核 R5（转硬相关）各断言的当前状态——硬断言必须 FAIL 0（rc=0），用户侧阻塞项（B-4 实测值 / F-13 二进制 / F-14 六项实机 / 69 项实机走查）只登记不判、不销账、不转硬。产出一份「硬断言 FAIL 0 + 非用户阻塞项登记」存证卡。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\release_check_R5硬断言复核_346G.md` —— 346-G 母本（硬断言 FAIL 0 处 rc=0 + R5_HARD 维持 False）。
2. `D:\work\01\repo\01\docs\R5转硬四前提进度盘点卡_v6.md` —— 四前提当前状态（仍全待用户）母本。
3. `D:\work\01\repo\01\docs\封版清单非阻塞项复核_v2.md` —— R1~R6 + --smoke 非阻塞项登记参照。
4. `D:\work\01\repo\01\scripts\release_check.py` —— 复核对象（只读/复跑）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\release_check_R5硬断言复核_351E.md`（新增）：
  1. release_check 输出尾部转录（「汇总：硬断言 FAIL 0 处 → rc=0」）；
  2. R5 各断言状态表（R5-a~e 恒信息级 [INFO] 不计 rc、R5-f 判硬自守 PASS、R5_HARD 维持 False）；
  3. 硬断言清单登记——逐条列硬断言项与 PASS/FAIL，确认 FAIL 0；
  4. 非用户阻塞项登记段——R1~R3/R5-f/--smoke 等不依赖用户侧前提的条目状态（清零/信息级放行），用户侧条目（B-4/F-13/F-14/69 项）只登记现状不判通过。
- [ ] `D:\work\01\repo\01\docs\TASK-351-E_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. `python D:\work\01\repo\01\scripts\release_check.py` → 尾部 `汇总：硬断言 FAIL 0 处 → rc=0`（贴原始输出与退出码）。
2. 自证：贴 `release_check_R5硬断言复核_351E.md` 的硬断言清单段 + 非用户阻塞项登记段节选。

## 五、积分上限

≤ 240 积分（实跑复核卡，实际按 30-50 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——收口由统筹负责，本线不做任何 git 操作；不改 release_check.py，R5_HARD 维持 False 不转硬、不销账、不代填实测值。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-351-E_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段）。
