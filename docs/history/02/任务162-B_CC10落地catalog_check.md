# 任务 162-B（02 线）：CC-10 media_class 覆盖率规则落地 catalog_check.py（软落地·分阶段）

> 适用账号：02 线。目标：把 125 已定稿的 CC-10 草案（media_class 覆盖率校验）实现进 `catalog_check.py`，
> 采用「默认仅告警、严格开关显式开启」的软落地方式，确保媒体字段回填完成前，存量目录与 22 台已量产包不被全量否决。

## 一、适用

02 账号（管线线）。

## 二、前置引用（执行前必读）

- `D:\work\02\repo\docs\CC-10规则草案_media_class覆盖率.md`（判据/输出格式/编号裁决，125 已定稿）
- `D:\work\02\repo\tools\validate\catalog_check.py`（现 CC-01~08，per_rule 汇总 + render_report/render_json + 退出码）
- `D:\work\02\repo\tools\validate\catalog_ref_check.py`（REF-01~04；确认 CC-10 与 REF 不撞号，CC-09 语义已归 REF-02）
- `D:\work\02\repo\tools\index\media_infer.py`（置信度只在此产生；写明 WARN<0.6 的置信度来源与归属，避免重复造轮子）
- `D:\work\02\repo\docs\内容包与目录规范_v0.6.md`（目录键名）、`docs\规范增补_v0.6.2.md` 六、`docs\规范增补_v0.6.3.md`
  （确认 media_class 枚举 cartridge/disk/tape/cd/dvd/card/firmware/app_package/无 与增补无冲突）
- `D:\work\00_项目总览_需求与进度基线.md`（四·进度基线「门禁 34/34 全绿」——落地不得使默认门禁变红）

## 三、交付物（`D:\work\02\repo\`）

1. `tools\validate\catalog_check.py`：新增 CC-10 规则，与 CC-01~08 同构——
   - 判据：目录条目 `media_class` 字段缺失或空串 = FAIL；存在且非空 = PASS；置信度 <0.6 的 WARN 不在本工具算
     （置信度仅由 media_infer 产生，方案里写明委托关系，避免重复实现）；
   - 软落地开关：默认（无开关）缺失仅记 WARN、不进 FAIL 计数、退出码不因 CC-10 转非零；
     提供 `--require-media-class` 严格模式，缺失记 FAIL 并计入 fail/退出码（供回填完成后启用）；
   - `per_rule` 汇总、`render_report`、`render_json` 均补齐 CC-10 维度，格式对齐 CC-01~08。
2. `docs\CC-10规则草案_media_class覆盖率.md`：状态「草案」→「已实现」，补「实现说明 + 严格模式启用交接条件」
   （回填完成且默认模式 CC-10 缺失计数归 0 后，方可在 verify_all 侧打开严格开关）；不改他线文件。

## 四、验收（粘贴日志）

- `python tools\validate\catalog_check.py <03/05 全部目录 jsonl>`：贴原文，CC-10 默认仅 WARN，末行 FAIL 0（存量不破门禁）；
- `python tools\validate\catalog_check.py <03/05 全部目录 jsonl> --require-media-class`：贴原文，CC-10 严格下报出「缺失 N 条」真实 FAIL 计数（N = 当前未回填条数）；
- 回归：`python tools\validate\catalog_check.py <同上> --json` 贴 per_rule 段，确认 CC-01~08 的 FAIL/PASS 与落地前一致（不新增）；
- 文档：CC-10 草案状态变更 + 严格开关交接条件的片段/截图。

## 五、约束/红线

- 只修改 `D:\work\02\repo`（catalog_check.py + CC-10 草案文档）；03/05 目录文件只读，不回填 media_class；
- 存量兼容：默认模式下 22 台已量产包及 1562 条目录不得因 CC-10 新增而全量否决（FAIL 必须保持 0）；
- 编号不撞号：CC-10 专指 media_class 覆盖率（125 已裁决），反链义务固定 REF-02，不得复用/混淆 CC-09；
- 不下载 ROM/二进制；覆盖率数字必须来自真实实跑，不得编造；
- 禁止低质产出：实现须与 CC-01~08 同构、带日志验证，禁止只改文档不动代码。

## 六、预算

≤ 240 积分。

## 七、完成报告

`D:\work\02\repo\docs\TASK-162-B_完成报告.md`。