# TASK-358-O 完成报告

## 一、交付物

- 图鉴续卡（新增）：`repo/docs/research/小型机工作站图鉴续_358O.md`
- 完成报告（本文件）：`repo/docs/TASK-358-O_完成报告.md`

## 二、验收自证

图鉴条目数：**8 条**（小型机 4 条 + 工作站 4 条）。

图鉴节选：

> **Data General Nova（1969）：DEC 出走者的 16 位挑战。** …Data General 用「前员工造出更便宜的机器挑战老东家」的故事，为小型机战国时代写下最生动的注脚。

> **NeXT Computer（1988）：万维网诞生的机器。** …失败的硬件孕育了改变世界的软件：NeXTSTEP 后来成为 macOS 的基石。

字节数（PowerShell 实测，日志块见下）：

```
PS> (Get-Item '\\LUCTW\work\03\repo\docs\research\小型机工作站图鉴续_358O.md').Length
7669
```

## 三、完成内容

本卡承接 353-O 母本，续写小型机与工作站图鉴下一批 8 台。小型机侧四台：Data General Nova（1969）、Data General Eclipse（1974）、HP 2100/2116A/1000 谱系（1971 起）、MicroVAX II（1985）；工作站侧四台：Apollo DN100（1981）、Sun-1 至 Sun-3（1982–1985）、NeXT Computer（1988）、IBM RS/6000（1990）。体例严格沿用母本「名称（年份）：一句话定位」加叙事段、以【来源…需核实项…】收尾的写法，8 台全部对齐馆内在册研究卡（hall-mainframe 与 hall-workstation），只出清单级文本素材，未回写 content 包、未改 jsonl、未产包、未下载任何资源。经此批补位，图鉴已覆盖小型机从 DEC、Data General、HP 到 VAX 微型化的多条主线，以及工作站从 Apollo、Sun、NeXT 到 IBM POWER 的 RISC 成型脉络，为后续展陈文案与百科写回提供清单级底稿。

## 四、遗留/未做

1. 未回写任何 content 包百科正文与 jsonl，未产包、未 allocate，按任务书红线执行。
2. 未下载任何 ROM/BIOS/固件/系统镜像/贴图；模拟器仅作清单级提及，本批 8 台均未展开模拟器行，留待后续口径卡处理。
3. 8 条中所有精确参数（售价、周期、内存上限、子型号差异、收购年份等）均标「需核实」，待权威来源补齐后更新。
4. Sun-2/Sun-3 处理器与年代、Sun-3 与 SPARCstation 1 世代衔接、POWER→PowerPC 演化细节等跨代关系仅作叙事线索，未作史实结论。

## 五、漂移说明

任务书未指定「下一批」具体机种；本卡按「馆内在册研究卡中尚未写入图鉴的机型」这一口径选题，属合理补位，非漂移。交付物路径、文件名与红线均与任务书一致，无实质漂移。
