# Godot 实机首验流程 v3（docs/godot_first_boot_v3.md · TASK-346-O）

> TASK-26B 交付、TASK-346-O 滚动到 v3。目标：装上 Godot 4 标准版后 10 分钟内完成第一次运行与逐项核对。
> v3 刷新 RUN-07/RUN-08 最新口径，并对齐 341-O 设计稿实施后 startup_check.gd 新增「内容包计数」第四行现象。v2 保留原文。

## 0. 安装（约 150 MB）

1. godotengine.org 下载 Godot 4.x 标准版（非 .NET）Windows zip；2. 解压双击 exe；3. 项目管理器导入 `D:\work\01\repo\godot\project.godot`；4. 打开工程（`.godot/` 缓存不提交）。

## 1. 第一次运行（F5）

预期现象：

| 步 | 现象 | 打勾 |
|---|---|---|
| 1 | 控制台无红报错；灰色大厅 | ☐ |
| 2 | `[ExhibitHost]` 输出出现 | ☐ |
| 3 | 枢纽大厅 1 台 altair-8800 + 4 门框；黎明厅 4 台经门框进入 | ☐ |
| 4 | **启动自检四行**（含新增第 4 行：`内容包 OK：content 19/19 包 · 全馆完工包 93（02 线口径）`，346-C 实施） | ☐ |
| 5 | WASD 移动、鼠标环视 | ☐ |
| 6 | HUD DevicePicker 可见；选包切换 | ☐ |
| 7 | 走近设备悬停高亮 + 点选出文案弹层 | ☐ |

## 2. 逐项核对表

device_loader / inspect_controller / explode_controller / gateway_client / exhibit_host / input_profile 六项核对（沿用 v2）。

## 3. 异常对照表

| # | 现象 | 可能原因 | 修复 |
|---|---|---|---|
| 1~6 | （沿用 v2 六行：布局失败/全黑/脚本加载/拆解/帧不更新/中文方框） | — | — |
| 7 | 点选无高亮（RUN-07） | material_override null / _hud_label 未建 | 引 DEFECT-RUN-07 |
| 8 | 面板可点但方块点选失效（RUN-08） | InspectController 被 _clear_tree 移出 | 引 DEFECT-RUN-08 |

## 4. 下一步 / 5. F-1/F-2 传送点验收

沿用 v2 §4/§5。

## 6. RUN-07 / RUN-08 最新口径（v3 刷新）

- RUN-07：点选橙色高亮 + 左上 HUD「[选中] 组件名 + role」（修复 d85e0f9，待用户重测）。
- RUN-08：面板可点/方块点选失效；绿色诊断行停 `[inspect] 初始` 未刷新；查 `[inspect-proc]` 探针；Godot 窗口标题栏项目路径必须 `D:\work\01\repo\01\godot`。

## 7. 重测四步话术（保留）

完全退出 Godot → 重开工程 → 弹窗选 Reload → F5 运行。

## 8. v2→v3 变更说明

1. §1 首验现象增补第 4 行「内容包计数」自检行（对齐 346-C 实施）；2. §6 RUN-07/08 口径刷新为最新；3. 其余节沿用 v2。
