# TASK-373-N 完成报告（通讯类目录复核 v7）

## 一、交付物

- `\\LUCTW\work\03\repo\docs\373N_通讯类目录复核v7.md`：14,868 字节（要求 ≥4000，达标）。
- 本报告 `\\LUCTW\work\03\repo\docs\TASK-373-N_完成报告.md`。

## 二、实扫结论

以 `py -3.7`（`utf-8-sig`）只读实扫 `repo\docs\catalog\通讯与移动大类_目录_v3.jsonl`：306 行、解析错误 0、无 BOM、13 键形状统一；**done 6、planned 300**（v6 为 5/301）。四前缀 M-MP 171（done 5）、M-PD 69（done 1）、M-PG 40、M-TL 26，均自 000001 连续、无断号无重号；id/name/device_id 重复均 0；版本唯一 v3，v1/v2 仅在归档位；planned 300 条 device_id 全为 null，无提前 allocate。

分类分布为功能机 110、智能手机 61、PDA-Palm 系 39、PDA-Windows CE 30、数字寻呼 27、按键电话 21、汉字寻呼 13、拨盘电话 5，合计 306；era 覆盖 1920 至 2014 且无空值，sources 全为 S63B。

M-MP-000016（Nokia 5110）回填已完整落地：done / `nokia-5110` / `hall-phone/10_Nokia5110.md`，`content/nokia-5110` 六件套齐备，`meta.id`、`meta.name.zh` 与目录一致，调研稿实际存在，done 链路闭合；6 个 done 包悬空 0、空包 0。BlackBerry 850 仍不存在（M-MP-000172 号位空置），目录内 BlackBerry 8 条全为 planned，000172 号位可直接承接补录。

复核方法：逐行解析 306 行全部成功；二进制读取首三字节与换行计数判定 BOM 与换行；与 v2 备份做原始行级（剔除行尾回车）比对，差异仅 3 行；与 md 做 id 双向对账；对 6 个 done 包逐一核对六件套并读取 `meta.json` 内层身份；回查每条 research_doc 指向文件是否存在。

## 三、漂移回写

1. **文件级重写（已收尾规范化）**：回填脚本曾把 jsonl 换行全量改为 LF；收尾已恢复 CRLF 306 行，最终字节 103,156（+29）、SHA-256 803dc588…，语义仍是相对 v2 的 3 行增量（000014/000015/000016）。
2. **md 滞后**：`目录_v3.md`（41,190 字节，mtime 未变）第 60 行 000016 仍为 planned、device_id 列「—」；id 对账仍 306↔306 全等，仅状态字段不同步。
3. **前缀不一致**：000016 的 research_doc 写作 `hall-phone/...`，其余 5 条为 `docs/research/hall-phone/...`，两者均可解析，风格待统一。

## 四、遗留 / 未做

- md 未同步（换行风格、000016 状态）均只登记未改动，须由后续卡或统筹收口；本卡不写 md。
- M-MP-000172 未补录、BlackBerry 850 未入库；M-PG 40 条、M-TL 26 条仍零产包，产包洼地未变。
- 未改 jsonl、未改 content 包、未 allocate、未下载任何 ROM/BIOS/二进制/贴图，未做任何 git 操作；临时核查脚本已清理。iPhone 包内命名粒度差沿用 v6 观察，未处理。
- 未复核 v1 归档条目细节，未评估换行变更对下游消费方的影响，未校验 300 条 planned 文案质量，未对既有 5 个 done 包做内容级完整性校验，上述均留待后续批次。
