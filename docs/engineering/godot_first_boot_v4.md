# Godot 实机首验流程 v4（docs/godot_first_boot_v4.md · TASK-351-O）

> TASK-26B 交付、TASK-351-O 滚动到 v4。目标：装上 Godot 4 标准版后 10 分钟内完成第一次运行与逐项核对。
> v4 刷新 RUN-07/RUN-08 最新状态 + 第四行「内容包计数」自检现象（346-C 实施后）。v3 保留原文。

## 0. 安装（约 150 MB）

1. godotengine.org 下载 Godot 4.x 标准版（非 .NET）zip；2. 解压双击 exe；3. 项目管理器导入 `D:\work\01\repo\godot\project.godot`；4. 打开工程（`.godot/` 不提交）。

## 1. 首启自检屏四项现象

| 行 | 现象 |
|---|---|
| 第 1 行 | 目录可读（res://content 枚举非空） |
| 第 2 行 | meta 可读（任一包 meta.json 解析为 Dictionary） |
| 第 3 行 | 槽位表可读（manifest 或内置登记口径） |
| 第 4 行（346-C 新增） | `内容包 OK：content 19/19 包 · 全馆完工包 93（02 线口径）`；失败降级 `内容包 FAIL：res://content 枚举异常` |

## 2. 第一次运行（F5）/ 逐项核对表 / 异常对照表

沿用 v3 §1~§3（device_loader / inspect_controller / explode_controller / gateway_client / exhibit_host / input_profile 六项 + 异常对照 8 行）。

## 3. RUN-07 / RUN-08 最新状态刷新

- RUN-07：修复待用户重测——点选橙色高亮 + 左上 HUD「[选中] 组件名 + role」（用户未重测则维持 open）。
- RUN-08：现场待 06 线接棒——面板可点/方块点选失效、`[inspect] 初始` 文本未刷新、查 `[inspect-proc]` 探针、Godot 窗口标题栏项目路径必须 `D:\work\01\repo\01\godot`。

## 4. 首启决策链与直起拒绝口径（不变）

- 二进制未就位 → 直起拒绝 + doctor 指引；三台真跑二进制就位 → 真实后端（管线待后端实现）。

## 5. 重测四步话术（保留）

完全退出 Godot → 重开工程 → 弹窗选 Reload → F5 运行。

## 6. v3→v4 变更说明

1. §1 首启自检屏四项现象表化（第四行对齐 346-C 实施）；2. RUN-07/08 最新状态刷新；3. 决策链口径不变。
