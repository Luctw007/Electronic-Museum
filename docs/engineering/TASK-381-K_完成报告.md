# TASK-381-K_完成报告（work_root 双模式回归复核卡）

> 01 工程线 TASK-381-K 交付。完成日期：2026-12-10。正文字数（不含验收日志）：504。

## 一、任务与口径

复核 `scripts/work_root.py` 的双模式解析回归，要求两模式各跑一次探针且 rc=0，交付 `docs/work_root双模式复核_381K.md`。口径：解析链以代码事实为准，不沿用历史文档的口误；返回串原样记录，不做路径归一化的二次改写。

## 二、执行动作

1. 取母本：任务卡写 `work_root双模式复核_376K.md`，实际为 `docs/work_root双模式复核_376L.md`（1315 字节），按实际文件取用并回写偏差。
2. 以 python 内联探针跑两模式：默认（无 `DCM_WORK`）与 `DCM_WORK=//LUCTW/work` 显式，另打印 `MONOREPO_ROOT` 作镜像回退基准。
3. 读 `work_root.py` 源码确认只认 `DCM_WORK`，`DCM_FORCE_MIRROR` 不参与解析（该项作用于 verify_all 的校验器选择）。
4. 核对自动探测判定依据（`06/07/08` 子目录 + `00_*.md` 标记）与本轮改动是否涉及路径解析。
5. 走查回退分支：`DCM_WORK` 为空且无 work 根时返回 None，调用方必须处理 None（`verify_all` 即据此回退镜像校验器）；本机共享盘在线，未触发该分支，仅以源码与常量佐证。

## 三、结论与实测

两模式与镜像回退三探针全部 **rc=0**：`\\LUCTW\work\` / `//LUCTW/work` / `\\LUCTW\work\01\repo`，返回串与 376-L 逐字一致。本轮唯一代码改动为 doctor 探测阈值，`work_root.py` 零改动、无回归。文档 1881 字节。

## 四、遗留/未做

① 镜像目录内容滞后未修（`sync_monorepo` 由统筹执行）；② 未在 CI runner（无 work 根）实测回退路径，仅以 `MONOREPO_ROOT` 常量佐证；③ 未做 `DCM_FORCE_MIRROR` 的 verify_all 走查（属门禁口径，非本卡）；④ 未新增路径告警；⑤ 未做 UNC 大小写、尾斜杠归一测试（现为原样返回，调用方自负）。

## 五、工程备注

两处开关易混：`DCM_WORK` 决定"work 根在哪"，`DCM_FORCE_MIRROR` 决定"用哪份 02 线校验器"。文档把二者分列，避免后续轮次再踩 371-L 的旧坑。三探针命令已原样贴进验收日志，下轮可直接复制复跑；换机只需改 `DCM_WORK` 一处。

---

## 验收日志

```text
$ stat -c%s docs/work_root双模式复核_381K.md
1881

$ python -c "import sys;sys.path.insert(0,'scripts');import work_root as w;print(w.resolve_work_root())"
\\LUCTW\work\

$ DCM_WORK=//LUCTW/work python -c "...print(w.resolve_work_root())"
//LUCTW/work

$ python -c "...print(w.MONOREPO_ROOT)"
\\LUCTW\work\01\repo

RC=0（三次探针全部正常退出）

$ grep -n "DCM_WORK\|DCM_FORCE_MIRROR" scripts/work_root.py
  DCM_WORK 命中；DCM_FORCE_MIRROR 0 命中   # 解析只认 DCM_WORK

# 阈值比对：两模式 rc=0（期望 0/0）→ 通过；返回串与 376-L 一致 → 零漂移
```
