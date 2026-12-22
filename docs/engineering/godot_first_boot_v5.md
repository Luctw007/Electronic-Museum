# Godot 实机首验流程 v5（docs/godot_first_boot_v5.md · TASK-356-N）

> TASK-26B 交付、TASK-356-N 滚动到 v5。目标：装上 Godot 4 标准版后 10 分钟内完成第一次运行与逐项核对。
> v5 吸收 356 轮启动自检与 simh-altair8800 注册变化。v4 保留原文。

## 0. 安装（约 150 MB）

1. godotengine.org 下载 Godot 4.x 标准版 zip；2. 解压双击 exe；3. 导入 `D:\work\01\repo\godot\project.godot`；4. 打开工程。

## 1. 首启自检屏四项现象（346-C 实施）

| 行 | 现象 |
|---|---|
| 第 1 行 | 目录可读（res://content 枚举非空） |
| 第 2 行 | meta 可读（任一包 meta.json 解析为 Dictionary） |
| 第 3 行 | 槽位表可读（manifest 或内置登记口径） |
| 第 4 行 | `内容包 OK：content 19/19 包 · 全馆完工包 93（02 线口径）`；降级 `内容包 FAIL：res://content 枚举异常` |

## 2. 第一次运行（F5）/ 逐项核对 / 异常对照

沿用 v4 §2~§3（六项核对 + 异常对照 8 行）。

## 3. RUN-07 / RUN-08 最新状态

- RUN-07：修复待用户重测（点选橙色高亮 + [选中] 标签）；RUN-08：现场在 06 线（`D:\work\06\RUN-08_现场交接.md`）。

## 4. simh-altair8800 注册变化（356-B 吸收）

- 356-B 补注册后，altair-8800 真跑链路解锁：二进制未就位 → `EMULATOR_BINARY_MISSING + doctor 指引（third_party\simh\altair8800 或 SIMH_ALTAIR_BIN）`；装二进制后 → 真实后端。

## 5. 重测四步话术（保留）

完全退出 Godot → 重开工程 → 弹窗选 Reload → F5 运行。

## 6. v4→v5 变更说明

1. §4 新增 simh-altair8800 注册变化（356-B 吸收）；2. RUN-07/08 状态刷新；3. 其余沿用 v4。
