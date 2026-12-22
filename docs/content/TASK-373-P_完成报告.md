# TASK-373-P 完成报告

## 一、完成内容

本卡严格只读实扫 01 线网关与 03 线内容包，续写《真跑联动文案 v7》，交付两个文件：`03/repo/docs/research/真跑联动文案v7_373P.md`（25186 字节，汉字 3649）与本报。v7 共十二节，覆盖 Nova 接线（前面板拨键/灯条 ↔ input_map ↔ 网关 ↔ 后端）、启停与异常流程、演示口播、output_sinks 衔接、清单级引用（不下载）、altair 注册状态、与 v6 差异表及需核实汇总；所有未实测的命令、横幅、键位语义均标「需核实」。

## 二、实扫结论

1. simh-nova 已注册：gateway.py 第 89–95 行，module=gw.emulators.simh_nova，binary_env=SIMH_NOVA_BIN，binary_hint=third_party/simh/nova，未配 keymap；静态 EMULATORS 共 6 项。
2. 启动时 apply_slots 按「内置优先、同名跳过」并入 fake-slot 与 simh-hp2100，运行时共 8 项；list_emulators 回 desc/license/available 三项。
3. altair 两份 runtime 仍写 simh-altair8800；网关仅在 cmd_start_device 调用 slot_loader.canonical 归一为 simh-altair-8800，功能性阻断解除，字面命名仍未统一。
4. 本机 _binary_ok('simh-nova') 为 False，start_device 应回 EMULATOR_BINARY_MISSING，而非 v6 所称 EMULATOR_NOT_FOUND；后端 on_input 只回 input_ack 并写命令文件，不注入 SIMH stdin，也不发 frame/light_state。
5. 网关超时与兜底为 START_TIMEOUT 八秒、STOP_TIMEOUT 五秒、KILL_GRACE 两秒，连续三次失败重启降级 degraded；nova 无 keymap，input_map 八项中 power 属孤儿映射，八个数据拨键未登记动作，指示灯无数据来源。

## 三、漂移回写

v6 称 nova 未注册、altair 必报 EMULATOR_NOT_FOUND、注册表 5 项、list_emulators 应回 6 项、gateway 773 行；本轮实扫为 nova 已注册、altair 由别名兜底、静态 6 项/运行时 8 项、784 行 37101 字节。simh_nova.py 仍 181 行/8101 字节；6 个原创网格合计 11873 字节、每件 16 顶点 24 三角面，均未漂移。相应验收判据已在 v7 第十节改写。

## 四、遗留/未做

- 未改 01 线代码、content 包与 slots；未下载或编译任何二进制、ROM、纸带；未 allocate、未改 jsonl、未做 git 与门禁。
- 未实测真实 SIMH：NOVA simulator 横幅、启动脚本语法、stdin 注入、save/load 快照恢复均标需核实。
- 拨键注入未闭环、16 位键/灯缺口、power 孤儿映射、灯条无 light_state、altair 命名统一，均只登记未修，留待 01 线与统筹裁决。
- 未启动网关服务、未做真实联调与前端拾取复验；网格尺寸与面板字符仍缺档案依据，属需核实项。
- 只读导入 gateway 与 slot_loader 可能刷新 01 线 __pycache__ 字节码缓存，未触碰任何源码或数据。

## 五、自证

v7 含逐字注册表、精确行号、错误码与超时表、start_device 的 JSON 示例及端到端时序；字节 25186，满足 ≥6000 要求。
