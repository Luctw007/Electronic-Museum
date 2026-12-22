# 合并方案说明 —— 从「多线流水线」到单一项目 Electronic Museum

> 提出日期：2026-12-23 · 状态：**方案待确认（未执行）**
> 目标：把 D:\work 下 8 条线的所有工作记录与产出，合并成一个独立项目 `D:\Electronic Museum`；D:\work 原样保留、不更改。

---

## 一、现状盘点（合并前的真实结构）

| 位置 | 内容 | 规模 |
|---|---|---|
| `01/repo/` | **monorepo 根（git 仓库）**，已平铺 01/02/03/04/05 五线镜像 | 2319 文件 |
| `01/repo/01/` | 工程线：godot 引擎 / gw 网关 / scripts / slots / catalog_index / tools | — |
| `01/repo/02/` | 管线线：docs（规范/台账）/ tools（校验器） | — |
| `01/repo/03/` | 内容线：content（计算机类设备包）/ docs（研究卡） | — |
| `01/repo/04/` | 体验线：docs（design 台本/用例） | — |
| `01/repo/05/` | 游戏机线：content（游戏机类）/ docs | — |
| `01~05/` 工作目录 | 各线当前轮任务文档（396-400）、临时脚本、`.workbuddy/memory` | — |
| `06/` | 交接文档 + 1 张截图 | 6 文件 |
| `07/` | 开源模型下载验证产物（FCStd/STEP） | 75 MB |
| `08/` | 质检 SOP | 1 文件 |
| `历史任务/` | 351-395 各轮归档的任务文档 | 2360 文件 |
| `其它信息/` | 设备统计、模拟器清单、项目建议等 | 7 文件 |
| 根目录 | `00_*.md` 交接四件套、进度报告、需求文档 | ~10 文件 |

**关键结论**：02/03/04/05 线的产出**已经镜像进 `01/repo`**，真正的"真相源"是这一份 monorepo。各线工作目录里多出来的是「任务编排文件 + 临时脚本 + 各自记忆」，不属于最终产出。

---

## 二、合并目标：单一项目结构

去掉「线」的概念，按**功能模块**组织成一个自包含项目：

```
D:\Electronic Museum\
├── README.md                 ← 总入口（新写，说明这是什么、怎么跑、怎么贡献）
├── LICENSE                   ← MIT
├── .gitignore                ← 覆盖 third_party / assets/models / 大文件
├── .github\workflows\        ← CI（门禁全绿化）
│
├── engine\                   ← Godot 引擎（主场景 + 17 个 gd 脚本 + main.tscn）
├── gateway\                  ← Python 设备网关（stdio JSON 协议 v2 + TCP）
├── scripts\                  ← 核心脚本（verify_all / sync_monorepo / slot_loader / launch_*）
├── tools\                    ← 工具链（validate / budget_check / catalog_ingest / 校验器）
├── slots\                    ← 槽位系统（slots/emulators/*/manifest.json）
├── catalog\                  ← 目录体系（registry 1583 条 / taxonomy / catalog_index 分片）
│
├── content\                  ← 内容包（计算机 + 游戏机 + 家电，101 台设备合并）
├── docs\                     ← 全部文档
│   ├── overview\             ← 项目总览 / 交接手册 / 需求 / 进度报告
│   ├── research\             ← 研究卡（03+05 合并，S 编号全局统一）
│   ├── design\               ← 体验设计（台本/用例 244-423 号）
│   └── history\              ← 历史任务归档（351-395 全部任务文档，按编号）
│
├── assets\                   ← 演示帧 + 07 线下载的开源模型（FCStd/STEP）
└── third_party\              ← 第三方二进制（MAME/SIMH/Stella，gitignore 覆盖）
```

---

## 三、目录映射规则（源 → 目标）

| 源（D:\work） | 目标（Electronic Museum） | 说明 |
|---|---|---|
| `01/repo/.git` | `.git` | 保留完整 git 历史 |
| `01/repo/LICENSE` + `README.md` | `LICENSE` + 重写 `README.md` | 新 README 作总入口 |
| `01/repo/.github/` | `.github/` | CI 原样 |
| `01/repo/01/godot/` | `engine/` | 引擎 |
| `01/repo/01/gw/` | `gateway/` | 网关 |
| `01/repo/01/scripts/` | `scripts/` | 核心脚本 |
| `01/repo/01/tools/` + `01/repo/02/tools/` | `tools/` | 工具链合并 |
| `01/repo/01/slots/` | `slots/` | 槽位 |
| `01/repo/01/catalog_index/` | `catalog/` | 目录分片 |
| `01/repo/03/content/` + `01/repo/05/content/` | `content/` | 设备包合并（无冲突，机型不同） |
| `01/repo/01/third_party/` + `01/repo/third_party/` | `third_party/` | 二进制，gitignore |
| 各线 `docs/` | `docs/` 按子类 | research/design/overview 分流 |
| `历史任务/` | `docs/history/` | 2360 文件全保留 |
| `其它信息/` + `00_*.md` + 报告/需求 | `docs/overview/` | 项目文档 |
| `07/models-*` | `assets/models/` | 75MB 模型，gitignore |
| `06/` 交接 + `08/质检SOP` | `docs/overview/` | 归入文档 |

**不并入**：各线 `.workbuddy/`（会话缓存）、临时脚本 `_gen_*.py`、`github.txt`（令牌，绝不入库）。

---

## 四、去重说明

- 02-05 线工作目录里的 `repo/` 与 `01/repo/02-05` 是**同一份内容的镜像**（由 sync_monorepo 维护）。合并时**只取 `01/repo` 这一份**，各线工作目录的 repo 副本不再重复并入。
- 结果：合并后不会有两份相同内容，总量约等于 `01/repo`（去重后）+ 文档 + 历史。

---

## 五、风险与注意事项（重要）

1. **git 历史**：保留 `01/repo/.git` 可保住全部提交历史；但合并会大量移动文件路径，git 会记录为"重命名/移动"，历史可追溯但 diff 会变大。这是正常现象。
2. **脚本路径锚定**：代码已做「零绝对路径」改造（`work_root.py` 自动探测），**不依赖 D:\work 绝对路径**，搬迁到 D:\Electronic Museum 后应可开箱即用——但**需合并后跑一次 `verify_all` 验证**。
3. **跨仓引用**：部分脚本/CI 可能还残留 `01/scripts/` 这类 monorepo 内部相对路径，合并后目录结构变了，**需要 grep 检查并修正残留引用**。
4. **07 线 75MB 模型**：FCStd/STEP 是重资产，进 git 会拖慢仓库，建议放 `assets/models/` 并 gitignore，或干脆不并入（留在 D:\work 备查）。
5. **github.txt 令牌**：绝不复制进新项目（PAT 铁律）。

---

## 六、已确认的决策（2026-12-23 用户拍板）

| # | 决策点 | 结论 |
|---|---|---|
| 1 | git 仓库 | **保留完整历史**（复制 01/repo/.git） |
| 2 | 历史任务归档 | **全部并入** `docs/history/`（2360 份） |
| 3 | 07 线 75MB 模型 | **留在 D:\work 不动**（不并入新项目） |
| 4 | 后续管理模式 | **彻底停用多线流水线**，改单一项目直接维护 |

---

## 七、执行计划（分 6 步，可回滚）

1. **建仓**：创建 `D:\Electronic Museum`，复制 `01/repo/.git` 保留历史；
2. **搬引擎与代码**：engine / gateway / scripts / tools / slots / catalog / third_party 按映射就位；
3. **合内容包**：03 + 05 的 content 合并进 `content/`（101 台设备，无机型冲突）；
4. **归文档**：docs/overview（总览/交接/需求/报告）+ research（研究卡）+ design（设计）+ history（2360 份归档）；
5. **写总入口**：新 README + .gitignore（third_party、大文件）+ LICENSE；
6. **验证**：跑 `verify_all --daily --cache` 确认门禁仍全绿，grep 残留路径并修正。

每步执行后核对；D:\work 全程只读、不动。

---

*方案已确认，待执行。*
