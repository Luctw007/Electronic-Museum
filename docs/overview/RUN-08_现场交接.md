# RUN-08 现场交接（debug 专员接棒必读）

> 本文档是 DEFECT-RUN-08 的**最新现场**，接棒后先读本文件再动手。
> 病历主文档：`D:\work\01\repo\01\docs\defects\DEFECT-RUN-08.md`（git 同步中）。

## 一、缺陷是什么（用户原话）

- "看到的都是黑色或者白色的方块，按 f1 会出一些计算机选项但是不能选择，方块不能点击"
- 第二轮复测："方块不会被点击，没有橙色，没有装载，鼠标部分场景可用"

## 二、已做的修复（均已推 GitHub，别再重做）

| 提交 | 内容 |
|---|---|
| c4b6c6a | 面板鼠标捕获联动（device_picker/encyclopedia_panel/hall_nav_panel 开面板释放鼠标、关面板恢复）+ 点选坐标自适应 + main.tscn 加环境光 |
| 35d9e11 | 拾取改为"真实网格 AABB 中心"投影；高亮直接作用于命中 MeshInstance3D（原 gltf 分支高亮设在空容器上无效）；加 HUD 诊断行 |
| 28b1ddc | 诊断行在 _ready 即写初始文本 `[inspect] 初始: target=…` |
| 90344ed | `_process` 每 60 帧 print 探针 `[inspect-proc] frame=… target=… label_ok=…` |

## 三、当前已知事实（用户实测）

1. 新代码在跑：HUD 出现绿色 `[inspect] 初始: target=DeviceRoot:<Node3D#…>`（target 非 null）。
2. 该行**始终停在"初始"文本**，未被 `_process` 刷新（用户："没有meshs"）。
3. Godot 4.3 headless（`--headless --path D:\work\01\repo\01\godot --quit-after 120`）：
   exit=0，无 SCRIPT ERROR（仅 dummy 渲染器 `mesh_get_surface_count m null` 预期噪音）。
4. 启动自检三行 OK（目录 20 子目录、meta apple-ii OK、槽位内置口径）。
5. content 19 个设备包 meta 合法（apple-ii 有真 gltf，其它多为占位盒 0.3×0.2×0.2）。
6. `set_hud_label` 全仓无人调用（不影响，_ready 自建 label 分支成立）。

## 四、未解之谜（本单核心）

**为何 `_process` 没有刷新诊断行？** 分支排查树：

1. 让用户运行后看 **Godot 输出面板** 有无 `[inspect-proc]`：
   - **完全没有** → `_process` 没跑：查节点是否被移出场景树 / SceneTree.paused /
     脚本是否被引擎禁用（输出面板应有红色报错）；查 `_ready` 是否完整跑完（在 `_ready` 末尾
     加 print 验证）。
   - **有且 label_ok=True** → 逻辑在跑但文本没显示：查 HUD 绘制顺序/遮挡
     （gateway_client 音频行、narr_player 行的 y 坐标是否撞 150）、Label 可见性。
   - **有且 label_ok=False** → `_ready` 的 hud 分支没进：查 `/root/Main/HUD` 路径与
     `_hud_label` 初始值。
2. 另验证用户是否真的在跑本工程：让用户读 Godot **窗口标题栏**项目路径，必须是
   `D:\work\01\repo\01\godot`（旧副本路径会导致一切现象矛盾）。
3. 别忘了经典纪律：**改动后用户必须完全退出 Godot 重开**（防旧缓冲回写）。

## 五、红线与规矩（照旧）

- 只改 `01\godot\scripts\` 与 `01\docs\defects\`（本线范围）；git 提交/推送由统筹做，
  你不做 git 操作。
- 修复后跑 `python D:\work\01\repo\01\scripts\gd_symbol_check.py` 与
  `gd_naming_check.py` 确认 MISS 0 / FAIL 0。
- 病历更新 DEFECT-RUN-08.md（状态改为 closed 时附"用户确认"截图/原话），并通知统筹
  跑 gen_defects_index.py 收口。
