# 任务 96-B（01 线 2/2）：CI 补挂 catalog/catalog_ref/pkg（镜像回退化改造）

> 适用账号：01 线。前置：91-A（CI 五步绿）、monorepo 镜像已含 02-05。目标：CI 从
> "5 步最小集"升级到"全门禁"——镜像在仓库里，目录类步骤现在也能在 runner 上跑。

## 一、交付物（`D:\work\01\repo\`）

1. 镜像回退改造（模式同 91-A m1b 的 `_pkg_root`）：catalog_ingest（CATALOG_ROOTS）、
   verify_all 的 catalog/catalog_ref/pkg 步骤所用路径，一律"monorepo 镜像优先、
   `D:\work` 回退"（新增可选参数 `--work-root`，默认维持 D:\work 不动即可）；
2. `.github/workflows/ci_01.yml` 增步：`catalog`（--gate --gate-verify）、
   `catalog_ref`、`pkg`（用镜像内 02 校验器与 03/05 镜像包），全部 FAIL 0 才绿；
3. 推送并贴 Actions 全绿证据（连续两轮：首跑失败清单→修复→success）。

## 二、验收

CI 运行日志含 catalog/catalog_ref/pkg 三步且 conclusion=success；本地
`verify_all --daily --cache` 不回归（31/31）。目标 ≤250 积分。

## 三、完成报告（`01/docs/TASK-96B_完成报告.md`，≤500 字）