# TASK-368-Q 完成报告（内容包 README 模板 v7）

## 一、交付物

1. `\\LUCTW\work\03\repo\docs\内容包README模板_v7.md` — 31,217 字节（v6 母本 20,173 字节，本轮净增约 11 KB，远超 ≥8000 字节要求）。
2. 本报告。

## 二、做法与新增内容

先把 v6 整文件复制为 v7，保证 v6 全文零改动（v6 校验值 766335E4FDFAAEE6783B06896AF65E63 未变），仅在 v7 头部把 363-Q 原说明降为引用块保留，然后追加四块：

- §0 新增「v6→v7 变更点」表（3 行：同族派生、原创行滚动、交付前清单，均列旧口径/新口径/来源）；
- §1.6.4「同族多型号内容包派生 README 要点（v7 新增：368-B Atari 800XL 落地）」：以 `content/atari-800` 为母包整包派生，五件套文件名/节点名/`mesh_ref` 原样沿用，共享 `docs/research/hall-personal-batch2/19_Atari800.md`，机型差异（64KB、全行程键盘、两个手柄口、PBI、6502C）在 `meta`/`annotations`/`encyclopedia`/`THIRD_PARTY`/`MESHES` 五处逐处改写，并列出母包四项禁止照搬特征、`validate` 78 PASS / 0 FAIL 基线；
- §2.4「转产包 THIRD_PARTY 原创行滚动口径（v7 新增：368-F data-general-nova 落地）」：6 个 glTF 同名覆盖、逐件增「原创」行不做合计、日期写转产日 2026-12-08、原第三方行一字不动（diff 仅 +6 行）、件①与红线段同步改写、`model_check` MR-01~04 复验、`validate` 84 PASS / 0 FAIL 基线；
- §七「交付前检查清单（v7 新增）」：按 7.1 模板/文档、7.2 同族派生新产包、7.3 占位盒转产包三档给放行闸，并在 §六补三条 v7 自检项。

## 三、实盘核对

- atari-800 与 atari-800xl 五件套文件名、字节数逐一相同，证实派生关系；800 为 1979 年、四控制器接口、约 40×30×10 cm、6502，800XL 为 1983 年、双手柄口 + PBI、6502C、64KB、约 34×20×6 cm。
- data-general-nova 六件 glTF 已为真实网格，THIRD_PARTY 六行原创日期 2026-12-08，原 SIMH/Wikipedia/CHM 四行仍为 2026-11-11。

## 四、遗留/未做

- **未复跑校验**：本机无 D: 盘，`\\LUCTW\work\02\tools\validate` 未挂载，`validate.py`/`model_check.py` 无法执行；文中 78/84 PASS 与 MR 全过均取 368-B/368-F 落地记录，属「据交接记录」，待统筹侧复跑确认。
- **368-B/368-F 完成报告缺失**：`docs/` 内无这两张卡的完成报告，无法与原始证据交叉引用。
- **S 号存疑（已闭环）**：800XL 包内百科与 MESHES 初稿标 [S141]，而证据索引中 S139 才是 Atari 8-bit computers、S141 属 phone/mainframe 续编段；本卡标「待对账」，368-T 收尾已统一修订为 S139/S140。
- **input_map 枚举**：800XL 多出 `start`/`option`/`joy_x`/`joy_y`/`joy_fire`，超出 v6 所列 7 键；是否收窄待 02 规范裁定，本卡不删键。
- 本卡只写 `docs/`：未产包、未改 content 与 jsonl、未下载、未做任何 git 操作。

## 五、漂移回写

- 任务书与批次登记卡写 `D:/work/03`，本机无 D:，实际根为 `\\LUCTW\work\03`，交付路径已按 UNC 落盘，内容与相对路径不变。
- 任务卡 §四 要求「贴模板节选 + 字节数」：本报告以两节标题 + 字节数 + 关键表行替代长节选，完整内容见 v7 原文。
