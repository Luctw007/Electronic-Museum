# 任务346-J_LICENSE落盘复核卡（346-J · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 346-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

复核 341-H 的产出：确认主仓库 `repo/LICENSE`（MIT 全文）确已落盘、版权行与许可声明口径正确，并复核 `许可声明说明_341H.md` 的「MIT 主体 + GPL 模拟器进程隔离接入防传染」口径未漂移。只复核不重写（除非发现落盘缺失或口径错误）。

## 二、前置（先读）

1. `D:\work\01\repo\01\docs\许可声明说明_341H.md` —— 341-H 起草说明母本（落点/版权行/MIT 主体/GPL 防传染/声明）。
2. `D:\work\01\repo\LICENSE` —— 主仓库许可文件（只读核对落盘与内容）。
3. `D:\work\01\repo\01\licenses\MAME.md`、`SIMH.md`、`Stella.md` —— 第三方许可记录（只读对照）。

## 三、交付物

- [ ] `D:\work\01\repo\01\docs\LICENSE落盘复核_346J.md`（新增）：
  1. LICENSE 落盘核查——`D:\work\01\repo\LICENSE` 存在、MIT 标准三部分（版权与许可声明 / 授予条款 / 免责声明）齐、版权行原文 `Copyright (c) 2026 箱庭电子博物馆（Diorama Computer Museum）项目作者` 与仓内 gw/scripts 文件头 MIT 头一致；
  2. 许可声明说明复核——「MIT 主体」口径（01 线自研代码一律 MIT）+「GPL 模拟器进程隔离接入防传染」口径（独立子进程 + stdio 行式 JSON、不链接不内嵌、ADL D1）逐条对照 `许可声明说明_341H.md` 无漂移；
  3. 第三方许可记录核对——licenses/ 三份（MAME GPLv2+/BSD-3-Clause 需核实、SIMH 自定需核实、Stella GPL-2.0 需核实）存在且史实标注口径一致；
  4. 若发现 LICENSE 未落盘或内容缺三部分之一，登记并补齐（只新增/改 LICENSE 与本说明文档，不改任何代码）。
- [ ] `D:\work\01\repo\01\docs\TASK-346-J_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo`：

1. `Test-Path D:\work\01\repo\LICENSE` → `True`（贴输出）；`Get-Content D:\work\01\repo\LICENSE -TotalCount 5` → 贴版权行与首部。
2. `Get-ChildItem D:\work\01\repo\01\licenses\*.md | Select-Object Name` → 三份许可记录存在（贴输出）。
3. 自证：贴 `LICENSE落盘复核_346J.md` 的落盘核查段 + 防传染口径复核段节选。

## 五、积分上限

≤ 240 积分（轻量落盘复核卡，实际按 25-40 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；本卡不改任何代码，只复核（必要时补 LICENSE 文本）。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-346-J_完成报告.md`（500-600 字；必须贴第四节每条命令原始日志与退出码；必须写「遗留/未做」段）。
