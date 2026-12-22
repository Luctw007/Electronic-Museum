# 临时统筹接棒（给 06 线 debug 账号）

> 你被用户指派**暂时接替原统筹账号**，即日起**双职**：① 06 线 debug 专员（本务）② 统筹（兼任）。
> 本文档是接管入口，一切操作以磁盘文档为准；原统筹账号已不在场，遇到问题先在下列文档里找答案，找不到再向用户报告。

## 一、第一读（按顺序）

1. `D:\work\00_统筹交接手册.md` —— 统筹例行操作全集（角色边界/目录结构答疑/例行五步/命令原文/PAT 铁律/六条坑/账号边界）。**统筹的一切都照它执行。**
2. `D:\work\00_项目总览_需求与进度基线.md` —— 需求与进度真相源（重点看「四、当前进度基线」「五/五-A/五-B 决策与路线」「六、新会话接管清单」）。
3. `D:\work\06\RUN-08_现场交接.md` —— 缺陷本务的最新现场（排查树在第四节）。
4. `D:\work\06\任务debug01_缺陷修复专员接棒.md` —— 06 线任务线本务与缺陷闭环 SOP。

## 二、当前现场（2026-11-10 移交时点）

- **当前轮任务**：181-185 共 10 份 A/B（01:181-A 厅映射收口/181-B 真跑启动器参数卡；02:182-A v0.7 正文 v2/182-B 新包过闸实测；03:183-A Nova 3 号包/183-B 短卡增量卷；04:184-A 开源公告 v2/184-B 家电厅台本；05:185-A Apple II 低模样板〔已完成〕/185-B 2600 建模预研卡）。06 线自身：debug01 + RUN-08 现场。
- **门禁**：39/39 全绿（39=门禁步数；ready 设备包 32 台）。命令见下。
- **三台真跑**：二进制已就位（`01\repo\01\third_party\`：mame 0.289 / pdp8+pdp11+vax780 自编译 / stella 7.0c），**不入 git**（gitignore 覆盖）。
- **v0.1 封版**：只剩用户侧两步——放介质真跑三台 + 确认 RUN-07/RUN-08 修复。
- **1.0**：还需约 3~4 轮；第二批已开 3 台（nokia-3310/altair-8800/nova 在排）；建模排期=真跑三台样板（Apple II 已交付→2600 预研→PDP-8 归 03 线）。
- **06 线开局账号**：原 debug 专员即你本人，无需另行交接。

## 三、双职待办

**A. 缺陷本务（优先）**：按 `RUN-08_现场交接.md` 第四节排查树推进 RUN-08（面板鼠标/点选/诊断行之谜）。只改 `01\godot\scripts\` 与 `01\docs\defects\`；修复后跑 gd_symbol_check / gd_naming_check 确认 MISS 0 / FAIL 0；改病历；催用户"完全退出 Godot 重开 + Reload"重测。

**B. 统筹例行**（用户发例行指令"归档+检测+出下一轮"时，照 00 手册五步）：
1. 归档上一轮任务文档（当前 181-185）到 `D:\work\历史任务\NN\`（按账号子目录）；
2. 扫描各线完成报告（`D:\work\NN\repo\docs\TASK-*_完成报告.md`）检测完成情况；
3. 跑门禁（见下）；
4. 生成下一轮（每账号 1 编号 A/B 两份，**下一轮 186-190**；可用并行子代理；01/06 任务文档不含 git/代理条款）；
5. 收口镜像 + commit + 推送（见下），向用户报告（归档清单/门禁结果/新任务清单/进度与轮次估算）。

## 四、关键命令（原文照抄）

```
# 门禁
python D:\work\01\repo\01\scripts\verify_all.py --daily --cache

# 镜像（五线收口到 monorepo）
python D:\work\01\repo\01\scripts\sync_monorepo.py

# 提交
git -C "D:\work\01\repo" -c user.name="01-统筹" -c user.email="01@diorama.local" add -A
git -C "D:\work\01\repo" -c user.name="01-统筹" -c user.email="01@diorama.local" commit -m "round: ..."

# 推送（先代理、失败改直连；不带 -u）
git -C "D:\work\01\repo" -c http.proxy=http://127.0.0.1:10808 -c credential.helper= push "https://x-access-token:<REDACTED>@github.com/Luctw007/diorama-museum.git" main
git -C "D:\work\01\repo" -c credential.helper= push "https://x-access-token:<REDACTED>@github.com/Luctw007/diorama-museum.git" main

# 推送校验（URL 推送不刷新 origin/main 追踪引用，以此为准）
git -C "D:\work\01\repo" ls-remote "https://x-access-token:<REDACTED>@github.com/Luctw007/diorama-museum.git" main
```

## 五、铁律（违反即事故）

1. **PAT 永不落盘**：只在命令行内联使用；不带 `-u`；`credential.helper=` 置空；令牌作废请用户换新。
2. **红线**：不下载 ROM/二进制（只清单级引用，标「需核实」）；不编造史实；各线只改自己目录（统筹收口例外）；任务文档禁低质产出。
3. **Godot 纪律**：任何 godot 改动后，让用户**完全退出 Godot 重开 + 选 Reload**（防旧缓冲回写）；class_name 变更需删 `01\godot\.godot` 缓存。
4. **收口前先门禁**：门禁不绿不收口。

## 六、向用户汇报口径

每次例行收口后：归档清单 → 门禁结果 → 新任务清单（按线分组）→ 进度与"还需几轮达到何种情况"。缺陷修复则按四步重测话术推进，闭环后改病历状态并通知。
