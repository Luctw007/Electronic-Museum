# 任务341-H_主仓库LICENSE起草卡（341-H · 01 工程线）

> 适用账号：01 执行账号（Trae，VM1）。本轮 341-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标

为主仓库新增 MIT 许可全文（`D:\work\01\repo\LICENSE`，版权行写「Copyright (c) 2026 箱庭电子博物馆（Diorama Computer Museum）项目作者」），并配套一份许可声明说明 md，解释「MIT 主体 + GPL 模拟器进程隔离接入」的防传染口径，补上仓库级许可落点。

## 二、前置（先读）

1. `D:\work\01\repo\01\gw\PROTOCOL.md` 第 1 章 —— 进程隔离（ADR D1）口径，只读。
2. `D:\work\01\repo\01\licenses\MAME.md`、`D:\work\01\repo\01\licenses\SIMH.md`、`D:\work\01\repo\01\licenses\Stella.md` —— 三份第三方许可记录，只读。
3. `D:\work\01\repo\01\docs\RELEASE-v0.1.md` —— 封版口径（版本与协议单一落点），只读。
4. `D:\work\01\repo\01\scripts\work_root.py` 文件头 —— 仓内已有 MIT 头版权行写法参照（只读）。

## 三、交付物

- [ ] `D:\work\01\repo\LICENSE`（新增）：MIT 许可全文（标准三部分：版权与许可声明、授予条款、免责声明），版权行固定为 `Copyright (c) 2026 箱庭电子博物馆（Diorama Computer Museum）项目作者`；文本与仓内 gw/scripts 文件头的 MIT License 头口径一致。
- [ ] `D:\work\01\repo\01\docs\许可声明说明_341H.md`（新增 ≥1200 字节）：
  1. LICENSE 落点与版权行原文；
  2. 「MIT 主体」口径——01 线自研代码（网关 gateway.py、scripts 工具、godot/scripts 引擎脚本）均 MIT；
  3. 「GPL 模拟器进程隔离接入防传染」口径——GPL 系模拟器（MAME/SIMH/Stella 等）一律以独立子进程 + stdio 行式 JSON 通信接入（引用 PROTOCOL.md 第 1 章与 ADR D1），不链接、不内嵌其代码；第三方许可记录见 `D:\work\01\repo\01\licenses\` 三份；模拟器二进制与 ROM 由用户自备、永不入库；
  4. 声明（本卡只新增 LICENSE 与说明文档，不改任何代码）。
- [ ] `D:\work\01\repo\01\docs\TASK-341-H_完成报告.md`（见七）。

## 四、验收证据要求

PowerShell 于 `D:\work\01\repo\01`：

1. 自证：贴 `D:\work\01\repo\LICENSE` 首 5 行与末 3 行节选（版权行原文核对）+ 文件字节数。
2. 自证：贴 `许可声明说明_341H.md` 字节数（>1200）+ 防传染口径段节选。
3. `python D:\work\01\repo\01\scripts\verify_all.py --daily --cache` → 尾部 `结果：102/102 通过` + rc=0（新增 LICENSE 不影响门禁佐证）。

## 五、积分上限

≤ 240 积分（本轮轻量子任务，实际按 25-40 积分口径执行）。

## 六、红线

只改 `D:\work\01\`；不下载 ROM/二进制/贴图；史实无来源标「需核实」；git/代理/PAT/推送一律不做——git 收口由统筹负责，本线不做任何 git 操作；01 线任务书不含任何 git 条款。

## 七、完成报告

路径 `D:\work\01\repo\01\docs\TASK-341-H_完成报告.md`（500-600 字；必须贴第 四 节每条命令原始日志与退出码；必须写「遗留/未做」段）。
