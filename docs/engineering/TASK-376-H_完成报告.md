# TASK-376-H 完成报告

> 对应任务书：`01/任务376-H_CI 门禁对照复核卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/docs/CI门禁对照_376H.md`（新增，1819 字节）
- [x] 本报告

## 二、执行过程

1. 读 `.github/workflows/ci_01.yml`，逐行提取 steps：compileall（-q gw scripts）、m0_check、m1b_check、slot_consistency_check、gd_symbol_check、catalog_ingest --gate --gate-verify、catalog_ref_ci、verify_all --only pkg，共 8 步。
2. 记录环境差异：runs-on ubuntu-latest、setup-python 3.11、working-directory 带引号 "01"（YAML 八进制陷阱）、触发路径限 `01/**` 与工作流自身。
3. 与本地 verify_all 的 m0/m1b/m1/slots/gd/gd_naming/budget/catalog/catalog_ref/pkg/wip/gw_health 全量步骤做差集，得四类差异并逐条判定是否有意。
4. 确认本轮未改 ci_01.yml，8 步与 371-H 一致；以 A 卡 107/107 作本地超集佐证，并核对 376-B 改动后 m0、slot_consistency 两脚本（CI 第 2/4 步）本地复跑通过。

## 三、验收结论

CI 与本地门禁为「子集-超集」关系，四类差异全部有意：CI 缺 m1/gd_naming/budget/gw_health/wip（依赖共享盘或多仓镜像）、多 compileall（捕获语法错）、catalog_ref 走仓内镜像双源、pkg 只跑 --only。本轮改动纯标准库、跨平台无副作用，CI 无需改配置。

四类差异均判为有意：CI 是本地全量的子集而非同集，差异清单已逐条写明哪边多哪步、为何多。

## 四、自证

8 步逐条列于文档对照表；本地 107/107 覆盖 CI 第 2~8 步超集；376-B 后 m0 与 slot_consistency 均通过（同一脚本）；文档 1819 字节。

## 五、遗留 / 未做

CI 未包含本轮专属断言（canonical 多写法等价、nova 灯条帧格式）；如需固化，应下轮给 CI 加一步轻量单测，属排期事项，本卡不做。另：CI 触发路径含 01/**，docs 改动同样会命中，故本轮新增文档不会绕过 CI。本地全量步骤共 12 项，多于 CI 的 8 项。该差异已登记，不构成门禁缺口。

## 六、与任务书的漂移与红线

无漂移。任务书要求「复核 ci_01.yml 与本地 verify_all 步骤对照」，实际按实测重列 8 步并显式编号，纠正 371-H 表中步骤序号不显式的问题。红线：未改 CI 配置；未触发远端构建；无 git 推送动作。

## 验收日志

命令：`grep -n "name:\|run:" .github/workflows/ci_01.yml`（节选）

```
- name: 编译检查（全仓 .py）
  run: python -m compileall -q gw scripts
- name: M0 网关验收
  run: python scripts/m0_check.py
- name: M1b 单设备验收
  run: python scripts/m1b_check.py
- name: 槽位一致性检查
  run: python scripts/slot_consistency_check.py
- name: Godot 符号自检
  run: python scripts/gd_symbol_check.py
- name: 目录摄取门禁
  run: python scripts/catalog_ingest.py --gate --gate-verify
- name: 目录引用一致性
  run: python scripts/catalog_ref_ci.py
- name: 全部内容包校验
  run: python scripts/verify_all.py --only pkg
```
