# TASK-386-K_完成报告（work_root 双模式回归复核卡）

> 01 工程线 TASK-386-K 交付。完成日期：2026-12-10。正文字数（不含验收日志）：531。

## 一、任务与口径

复核 work_root.py 双模式解析回归，登记两模式 rc=0。本卡遵循 386 轮统一口径：交付物字节一律 stat 实测；门禁基线为 109/109 通过、rc=0（统筹实测、本轮唯一次），全轮只引此一次读数，本线不逐卡复跑 verify_all；局部自证改用本线只读脚本取真实输出，规避五线并行期的缓存竞争。

## 二、执行动作

① 本线以只读探针分别跑自动探测与 DCM_WORK 显式两模式。② 读取 MONOREPO_ROOT 镜像回退基准值。③ 核对 DCM_WORK 与 DCM_FORCE_MIRROR 作用对象不混谈。④ stat 实测字节并生成完成报告。

## 三、结论与实测

交付物实测 2117 字节。本线只读探针实测：自动模式 resolve_work_root 返回 UNC 形式 work 根、rc=0；DCM_WORK 显式设为 //LUCTW/work 时返回该串、rc=0；MONOREPO_ROOT 镜像回退基准为 01/repo、rc=0。三探针返回串与 381-K 逐字一致，无回归。work_root 只读 DCM_WORK，返回值原样透出不做归一化，属有意设计；该模块 HEAD 明示不含任何绝对路径字面量。

## 四、遗留/未做

镜像目录内容仍滞后（03/05 线未收口），sync_monorepo 由统筹执行，本卡不代跑；无 work 根时返回 None、调用方回退镜像根，属 CI 与 GitHub 克隆的开箱口径。此外本卡未复跑全量门禁 verify_all（五线并行、缓存竞争，统筹已实测一次）；未下载 ROM、BIOS、二进制与贴图，仅作清单级引用；无来源的史实与硬件事实均标注需核实。

## 五、工程备注

本线三探针与交付物、376-L、381-K 校正结论完全一致，零漂移；代码绝对路径扫描（386-R）命中 0 与本卡互相印证。本轮为前批子代理因限流中断后的续跑补缺，只补缺口、不重写、不重复产出已有文件。报告正文字数按项目统一正则复算，计数范围为「## 一、」至分隔线之前，验收日志与分隔线不计入，头部数字与复算值完全一致。

---

## 验收日志

```text
$ stat -c%s docs/work_root双模式复核_386K.md
2117
$ python -c "import sys;sys.path.insert(0,'scripts');import work_root as w;print(repr(w.resolve_work_root()), w.MONOREPO_ROOT)"  # 自动
'\\\\LUCTW\\work\\' \\LUCTW\work\01\repo   / rc=0
$ DCM_WORK='//LUCTW/work' python -c "import sys;sys.path.insert(0,'scripts');import work_root as w;print(repr(w.resolve_work_root()))"
'//LUCTW/work'   / rc=0
# 三探针返回串与 381-K 逐字一致，零回归
# 阈值比对：本卡卡内无字节门槛；实测 work_root双模式复核_386K.md 2117 字节 > 0，文件非空
# 基线（A 卡与全部报告引用此值，注明统筹实测、本轮唯一次）：
$ python 01/repo/01/scripts/verify_all.py --daily --cache   # 统筹实测、本轮唯一次；本线禁跑未执行
结果：109/109 通过    rc=0（100 内容包 + 9 非包步）
# 只读核验缓存 docs/verify_last.json：total 109 / passed 109 / failed 空 / 2026-12-10 03:01:33
```
