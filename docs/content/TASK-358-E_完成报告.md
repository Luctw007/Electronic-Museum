# TASK-358-E 完成报告

## 一、交付概述

本卡按任务 358-E 执行 353-E《画廊补图实施清单》P0 第一批的清单级登记，新增文件《画廊补图P0第一批_358E.md》。交付物逐台登记 20 台优先级最高机型的补图去向（编号／机名／厅／目录 id／补图去向登记／优先级），并附「只登记不下载」声明。全程未下载、未内嵌任何图片，未改动任何既有文件，未做 git 操作。

## 二、自证

P0 第一批清单节选（共 20 台，下为前 6 台真跑矩阵）：

```text
| 1 | PDP-8         | 大型机厅 | C-MC-000005 | P0-① | Wikimedia Commons CC → thumbs/pdp8.ctex |
| 2 | PDP-11/70     | 大型机厅 | C-MC-000012 | P0-① | Wikimedia Commons CC → thumbs/pdp11.ctex |
| 3 | VAX-11/780    | 大型机厅 | C-MC-000017 | P0-① | Wikimedia Commons CC → thumbs/vax11.ctex |
| 4 | Altair 8800   | 个人机厅 | C-PC-000122 | P0-① | Wikimedia Commons CC → thumbs/altair-8800.ctex |
| 5 | Data General Nova | 小型机厅 | C-MC-000027 | P0-① | Wikimedia Commons CC → thumbs/data-general-nova.ctex |
| 6 | HP 2100       | 小型机厅 | C-MC-000046 | P0-① | Wikimedia Commons CC → thumbs/hp-2100.ctex |
```

字节数：7632（`(Get-Item '…\research\画廊补图P0第一批_358E.md').Length`）。

## 三、遗留/未做

1. 未下载、未内嵌、未转存任何图片／贴图／ROM／BIOS／二进制，仅做文本级登记。
2. ENIAC／EDVAC／EDSAC／Manchester Baby 四台为 CHM `visual_reference_only`，未取得可再分发授权，需另找可授权版或降级原创渲染 R；史实无来源处已标「需核实」。
3. System/360、UNIVAC I、CDC 6600 三台属部分可执行，Wikimedia CC 版待逐张核实。
4. Nokia 8110／3310 竖构图裁切与留白规则待 04 线设计稿定稿。
5. 未做 git 操作、未 allocate、未改 jsonl 与 content 包、未新建目录条目。

## 四、漂移说明

与任务书无实质漂移，仅两处补充：其一，353-E 未列「厅」字段，本卡自 343-N §1 逐台回填，其中 CDC 6600、Cray-1 原表记作「超算」，本卡补「厅」字统一口径；其二，落盘路径沿用 353-E §六 `godot/content/thumbs/<device-id>.ctex`，未新增规则。
