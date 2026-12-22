# 任务 335-O · Apple II 点阵打印机产包准备卡

## 1. 适用账号
05 游戏机线（Apple II/游戏机线，轻量化线）。只改 `D:\work\05\`，纯准备零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\apple-ii\32_CRT显示器产包准备卡.md`（外设准备卡体例母本）
- `D:\work\05\repo\docs\research\apple-ii\27_目录planned巡检卡.md`（打印组候选口径：无原生接口，需 SSC/并行卡前置）
- `D:\work\05\repo\docs\research\apple-ii\25_扩展卡与软件卡清单级预研卡.md`（SSC 串行卡候选）
- `D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`（P-PR-000001 实扫）

## 3. 交付物
`D:\work\05\repo\docs\research\apple-ii\37_点阵打印机产包准备卡.md`（>2500 字节）：产包字段清单 + assemblies 拆分 + components 拆分 + 目录方案 + 需核实清单（含 SSC/并行卡挂接前置说明）。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；五节标题命中（字段清单/assemblies/components/目录方案/需核实）
- [ ] id=dot-matrix-printer / era=1978 / manufacturer=Epson / category=printer / media_hint=none（纯输出外设显式说明）
- [ ] assemblies 拆分登记（case/print_head/platen/ribbon_cartridge/paper_feed 等）；打印头为识别件
- [ ] 目录方案显式注明：Apple II 原版无原生打印机接口，需 SSC 串行卡或并行接口卡挂接（清单级登记、不产扩展卡）
- [ ] runtime：emulator=none / media_hint=none / output_sinks 空数组（纯打印外设）
- [ ] 目录 P-PR-000001 回填方案（不落地）；不改 jsonl、不产包

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；不编造史实（点阵打印机规格/接口敏感值标 [需核实]）；只改 05 目录；禁低质；media_hint=none 显式声明；SSC/并行卡仅清单级登记、不产扩展卡。

## 6. 预算
40（轻量文档档，25–40 积分；预算栏 ≤230）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-335-O_完成报告.md`（500–600 字）。

## 8. 自包含
纯准备卡，仅依赖 32 号准备卡体例、27 号巡检卡打印组口径、25 号扩展卡清单与目录实扫，可独立验收；产包由 335-P 承接。
