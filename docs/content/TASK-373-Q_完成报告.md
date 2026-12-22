# TASK-373-Q 完成报告：内容包 README 模板 v8

## 一、交付物

- `docs/内容包README模板_v8.md`：45,400 字节（v7 母本 31,091 字节，净增约 14.3 KB，满足 ≥8000 建议）。
- 本报告：`docs/TASK-373-Q_完成报告.md`。

## 二、做法

在 v7 全文原样保留（含 §1.6.4、§2.4）的前提下新增两条口径：**§1.6.5 手机功能机内容包派生 README 要点**（373-B nokia-5110）、**§2.5 转产包 THIRD_PARTY 原创行滚动口径（第二批）**（373-F hp-2100）；另补 §0「v7→v8 变更点」表三行、§六 两条 v8 自检项、§七 §7.4 与 §7.5 两档（清单由三档扩为五档）。

§1.6.5 写死手机包运行时：category=phone、media_hint=firmware、sinks=handheld_lcd+speaker、emulator=none、bios_required=false、input_map 七键（power/up/down/left/right/enter/clear），并把 1998、Xpress-on、单色 84×48、无 Snake 列为 meta / annotations / encyclopedia / THIRD_PARTY / MESHES 五处必改。§2.5 写死第二批滚动：原 4 条第三方行（均 2026-11-13）只增不改，6 行原创行日期 2026-12-08，且转产不改 meta.authors（hp-2100 仍署 TASK-188-A）。模板只作文档：未产包、未改 content、未动 jsonl、未下载、未做任何 git 操作。

节选自 §2.5 原创行示例：

```text
| chassis.gltf | 原创网格 | 原创 | （03 线自制） | 2026-12-08 | 373-F 转产，16 顶点/24 三角面，无第三方资产 |
```

## 三、本轮取证（实跑/实算，非引述）

- nokia-5110 `validate.py`：**84 PASS / 0 FAIL**（py -3.7 复跑）。
- nokia-5110 `encyclopedia.md`：**2,615 汉字**（`[\u4e00-\u9fff]` 实算）。
- hp-2100 `validate.py`：**84 PASS / 0 FAIL**；`model_check.py` 6 网格 MR-01~04 全过，**FAIL 0 / WARN 0**。
- 5110 与 3310 逐项对照：6 件 glTF + `whole`、16 个 component、era 1998、sources 换 Wikipedia — Nokia 5110、MESHES 48×132×31 mm；3310 的贪吃蛇、1.26 亿、113×48×22 均未见残留（encyclopedia 对 Snake/贪吃蛇 0 命中）。
- 两包 84 条 PASS 覆盖 R-089 era、R-090 网格节点名、R-091 三件套与 R-060 标注文本；5110 的 7 键属手机先例键名，不是 §1.2 的七键枚举，v8 已并列两套口径。

## 四、漂移回写

1. 373 批次登记卡称 373-B「五件套」，实盘为 **6 件 glTF + whole**（whole 无 mesh_ref）；v8 按实盘写并注明。
2. `hall-phone/15_Nokia5110产包口径卡.md` 写「7 件 glTF（含整机网格）」「input_map 8 动作」，实盘为 6 网格 + 7 键；v8 以实盘为准。
3. 5110 的 `display_role` / `motherboard_role` / `lcd_panel_role` 初稿仍含「游戏画面」「游戏运算」，属 3310 Snake 语义残留；encyclopedia 已干净、R-060 不违规，373-T 收尾已统一改为「菜单画面」「短信运算」「信息显示」。
4. hp-2100 `runtime.emulator=simh-hp2100` 未在 `01/gw/gateway.py` 的 EMULATORS 注册（现仅 fake / pdp8 / stella / mame-apple2 / altair-8800 / nova），与 353-P 同类缺口，已在 §2.5 标「后端未注册」，由 02 线裁定补注册或改 none，03 线不改 runtime。

## 五、遗留/未做

- 未复跑 01 线日检与目录入库闸门（本轮只写文档，且不做 git）。
- docs 下未找到 373-B / 373-F 完成报告，v8 数字全部由本轮实跑复现，未降级为「据交接记录」。
- 5110 annotations 的「游戏」字样已由 373-T 收尾清理；口径卡与批次登记卡的措辞未回改；`simh-hp2100` 注册待 02 线裁定。
- nokia-5110 与 hp-2100 两包均无 README.md，本模板未落包（按红线不产包，待下轮按需补写）。
