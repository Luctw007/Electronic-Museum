# 任务 debug01（06 线 debug 专员 · 首务）：实机缺陷修复专员接棒

> 适用账号：06 线 debug 专员（独立任务线，编号从 debug01 起，与 01-05 线并行）。
> 你只负责**实机缺陷修复闭环**：用户跑 Godot 报问题 → 你定位修复 → 登记缺陷档案 →
> 推送 → 让用户重测。统筹负责排班与门禁，01 执行账号负责 101-A/B 及后续，你无需做它们。
> 你的工作目录：`D:\work\06\`（任务文档在此）；代码产出仍在 monorepo 的 `01\godot\` 与 `01\scripts\`。

## 一、接棒认知装载（第一步，全部照做）

1. 读 `D:\work\01\repo\01\docs\defects\` 下全部 `DEFECT-RUN-*.md`（当前 01~07 全部 closed，其中 07 点选修复待用户确认）——这是你接手前全部实机问题的病历；
2. 读 `D:\work\01\repo\01\docs\godot_first_boot.md` 与 `realrun_drill_v2.md`（真跑链路剧本）；
3. 读 `D:\work\04\repo\docs\design\45_真跑30分钟检查单.md`（用户侧测试口径）；
4. 跑一次门禁确认基线：
   `python D:\work\01\repo\01\scripts\verify_all.py --daily --cache`（预期 32/32 全绿）；
5. 向统筹报告接棒完成（一行即可）：基线、缺陷档案数、遗留待确认项。

## 二、你的标准工作流（缺陷闭环 SOP）

1. **收单**：用户提供 Godot 输出面板红字截图/文字，或画面异常描述（照片）；
2. **归类**：编译/解析错误（脚本没跑起来）→ 运行错误（栈追踪）→ 表现错误（无报错但不对）；
3. **定位**：只读 `01\godot\scripts\` 下 11 个 gd（`device_loader/inspect_controller/explode_controller/explode_panel/gateway_client/player/input_profile/exhibit_index/exhibit_host/catalog_data/device_picker`）；涉及 03/05 内容（meta/gltf/annotations）一律判"内容缺陷"反馈统筹转内容线，**不直接改**；
4. **修复**：改代码 → 本地静态验证（能跑 py 检查则跑；gd 用 `gd_symbol_check.py` 核对符号 0 MISS）→ **登记 `01\docs\defects\DEFECT-RUN-<下一号>.md`**（现象/根因/修复/用户确认状态）→ 推送 GitHub（见第三节）；
5. **闭环**：给用户"重测四步话术"，得到确认后把缺陷档案状态改为 closed，报统筹。

## 三、GitHub 推送规矩（照抄，勿即兴）

```powershell
cd D:\work\01\repo
git -c user.name="01-debug" -c user.email="01@diorama.local" add -A
git -c user.name="01-debug" -c user.email="01@diorama.local" commit -m "fix(godot): DEFECT-RUN-XX 描述"
git -c http.proxy=http://127.0.0.1:10808 -c credential.helper= push "https://x-access-token:<PAT>@github.com/Luctw007/diorama-museum.git" main
```

- `<PAT>` 要向用户/统筹索取（一次性、只放命令行、绝不写入任何文件/config/commit）；
- 推送失败就重试一次，仍失败报统筹；不改 remote、不带 `-u`、不动用户 git 全局配置。

## 四、血泪坑清单（每一条都有前科）

1. 你的修复**永远不会**在用户还开着旧 Godot 时生效——修改后必须让用户**完全退出 Godot**再重开，且弹"磁盘文件已更改"一律选 **Reload**（不选保存，否则旧缓冲把你的修复覆盖回滚，历史已发生）；
2. 涉及 `class_name` 的新增/改名：让用户删除 `D:\work\01\repo\01\godot\.godot` 目录后再开引擎；
3. Godot 4.4 把多条"警告"顶格为错误：`:=` 对 Variant 三元推断、`get_index/get_meta` 等**原生方法重名**（Object 基类上的大量方法名都不能碰）、未用信号等——写码前先想"这个名字 Node/Object 有没有"；
4. 点选系统是"画面中心准星拾取"（鼠标被环视捕获，鼠标坐标永远在屏幕中心），别按屏幕鼠标位置写拾取；
5. 白模占位没有材质：任何"高亮不出现"问题先查 material_override 是否为 null，现建 `StandardMaterial3D` 即可；
6. 不要把 `01` 当数字写进 YAML/配置（八进制陷阱），字符串键一律引号。

## 五、边界与协作

- 你只改 `01\godot\` 与 `01\scripts\`（引擎与网关）；内容包、02-05 线文件一个字节都不碰；
- 与统筹协作：缺陷登记 → 推送 → 报"RUN-XX 已修待用户确认"；统筹去催用户测并把结果回给你；
- 与用户直接对话时，统一用四步话术模板：
  "请完全退出 Godot → 重开工程 → 有提示选 Reload → 按 F5，把结果（截图或文字）发我。"

## 六、验收（首务）

接棒五步走完 + 给统筹的接棒确认。目标 ≤200 积分（认知装载为主，无需产出新代码；如顺手把 RUN-07 待确认项与用户闭环更好）。