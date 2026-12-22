# TASK-363-C 完成报告（126 号 · Data General MV/8000 研究卡）

## 一、交付物

- 研究卡：`repo/docs/research/hall-mainframe/60_DGMV8000.md`，字节数 5785。
- 本报告：`repo/docs/TASK-363-C_完成报告.md`。

## 二、S 编号对号节选

126 号占 **S289–S290**（前 125 号已占 S01–S288）。出处清单两条：

| 编号 | 来源 | 许可 |
|---|---|---|
| S289 | Wikipedia — Data General Eclipse MV/8000 | CC（BY-SA） |
| S290 | Wikipedia — The Soul of a New Machine | CC（BY-SA） |

## 三、完成情况

研究卡严格对齐 hall-mainframe 七节体例（59 号样板），七节俱全：一史实（含事实表、技术要点、叙事锚点）、二尺寸依据、三部件分解草图清单、四 L1-L3 拆解要点、五模拟器行、六出处清单、七展呈叙事建议。史实核心要素已收录：1980 年发布、项目代号「Eagle」、Data General 首款 32 位小型机、对标 VAX-11/780、微码实现并兼容 16 位 Eclipse、上承 Nova/Eclipse、下接 MV 系列，以及 Tracy Kidder《The Soul of a New Machine》(1981) 获普利策奖一事。模拟器行按任务书定为 emulator="none"，SIMH eclipse 模拟器作候选、许可与成熟度标「需核实」。无来源细节（尺寸、容量、性能、扩展上限）一律标「需核实」。

## 四、遗留/未做

1. 未下载任何 ROM/BIOS/二进制/贴图，仅清单级引用来源条目。
2. 未做 git 操作，未产包、未改 jsonl、未 allocate。
3. SIMH eclipse 对 MV/8000 支持程度、AOS/VS 镜像合法性未核实，留待设备包阶段。
4. 尺寸与外观未核实，仅作清单级标注。

## 五、与任务书漂移回写

任务书正文写「126 号占 S289–S290」，与总索引 v11 一致（126–150 预留 S289–S338）；排班表 343-D 仍为旧稿 S287–S288，本卡按任务书与索引对号取 S289–S290，无漂移。研究卡文件名按排班表建议 `60_DGMV8000.md`，无冲突。
