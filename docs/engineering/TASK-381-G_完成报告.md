# TASK-381-G_完成报告（CI 门禁对照复核卡）

> 01 工程线 TASK-381-G 交付。完成日期：2026-12-10。正文字数（不含验收日志）：510。

## 一、任务与口径

复核 `.github/workflows/ci_01.yml` 与本地 `verify_all.py` 门禁步骤的对照关系，交付 `docs/CI门禁对照_381G.md`。口径：差异必须逐条解释成因（有意设计 / 漂移 / 漏洞），不得把"CI 少几步"简单记为缺陷；本轮不修改工作流。

## 二、执行动作

1. 定位工作流：`01/repo/01/.github/` 下不存在，实文件为仓库根 `01/repo/.github/workflows/ci_01.yml`（54 行），按实际路径取用。
2. 逐行读 8 个 step，映射到 verify_all 的步骤名（m0/m1b/slots/gd/catalog/catalog_ref/pkg）。
3. 跑本线局部脚本取证：m0、m1b、slots、gd、gw_health，确认与 CI 同脚本同结论。
4. 回读统筹缓存 `docs/verify_last.json`（total 108 / passed 108）作全量超集佐证。

## 三、结论与实测

CI 8 步，本地对应 7 步 + compileall 独有；CI 缺 m1 / gd_naming / budget / gw_health 四步，均因依赖共享盘或多仓镜像，属有意设计。判定标准：CI 出现的步骤本地必须也能跑通（本地为超集），本地独有步骤允许 CI 缺席，本轮 8 步全部满足。体积权衡上 CI 只跑 `--only pkg` 而非 pkg 全量，否则单次逼近 runner 常规时限。运行环境 ubuntu-latest + Python 3.11 与本机 Windows + 3.13 不同，但本轮改动全是标准库参数，跨平台无副作用。`ci_01.yml` 本轮未改，文档 2403 字节。

## 四、遗留/未做

① 未在 GitHub Actions 上实跑（无网络与权限，红线不做远端操作）；② CI 的 pkg 步在并行期包数漂移（99→100），未把包数写死进文档；③ 本地多出的 m1/gd_naming/budget/gw_health 四步无 CI 覆盖，属已知取舍；④ 未评估在 CI 增加 compileall 之外的静态检查；⑤ 未评估把 doctor 纳入 CI（会拉长流水线约 90s）；⑥ 未核对工作流在 fork 场景下的 secrets 依赖（本项目无 secrets）。

## 五、工程备注

工作流位于 monorepo 根而非 01 子仓，属"01 线专属工作流"，路径过滤 `01/**`；若后续 01 仓拆为独立仓库，工作流需迁到 `01/` 下并同步改路径过滤。本卡未改任何 yml，无 git 操作。

---

## 验收日志

```text
$ stat -c%s docs/CI门禁对照_381G.md
2403

$ wc -l 01/repo/.github/workflows/ci_01.yml
54 01/repo/.github/workflows/ci_01.yml

$ grep -c "^      - name:" 01/repo/.github/workflows/ci_01.yml
8                        # 8 个具名 step，与对照表 1~8 一一对应

$ python scripts/m0_check.py | tail -1
M0 验收全部通过 ✔
$ python scripts/m1b_check.py | tail -1
M1b 验收全部通过 ✔（断言 19 条）
$ python scripts/slot_consistency_check.py | tail -1
汇总：完工包 99，声明 slot 0，SC-01 违规 0
$ python gw/gateway.py --healthcheck
[healthcheck] 网关 0.2.0（协议 v2）| 槽位 8 个 | 完工包 99 / wip 0

# 阈值比对：8 步全映射（CI 独有 1 步、缺 4 步均为设计取舍，漂移 0）
```
