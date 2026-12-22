# TASK-368-P 完成报告（真跑联动文案 v6）

## 一、任务概述

按 368-P 任务卡，承接《真跑联动文案 v5》续出 v6：并入 368-F 转产后的 data-general-nova 网格登记与联动文案（前面板拨键/灯条与 input_map、启停、演示、output_sinks 衔接、清单级引用），并保留 altair-8800 口径。纯文档卡：未改 01 线 gateway.py、未改 content 包、未下载、未 allocate、未改 jsonl、未做 git。

## 二、交付物

- `repo/docs/research/真跑联动文案v6_368P.md`（新增，20706 字节，199 行）
- 本报告（`repo/docs/TASK-368-P_完成报告.md`）

## 三、关键发现

1. 只读实扫 01 线 `gw/gateway.py`（773 行）：EMULATORS 仅 5 项，key 为 fake、simh-pdp8、stella、mame-apple2、simh-altair-8800；**simh-nova 未注册**，全文无 nova 字样。
2. `gw/emulators/simh_nova.py` 已存在（181 行 / 8101 字节，BANNER_RE="NOVA simulator"，二进制走 SIMH_NOVA_BIN），属「模块已写、未注册」；start_device 必报 EMULATOR_NOT_FOUND。
3. **更正 v5**：altair 内容侧 `runtime.emulator="simh-altair8800"`，网关注册名实为 `simh-altair-8800`，二者不一致且无别名层，故 v5「已闭合」结论不成立，同样报 EMULATOR_NOT_FOUND。
4. 368-F 网格实测：6 件 glTF 合计 11873 字节，每件 16 顶点 / 72 索引（24 三角面）、1 材质、0 贴图。
5. 结构缺口：Nova 为 16 位机，数据拨键与灯仅 8 位；`input_map.power` 无同名组件（altair 同型孤儿映射）。
6. v6 已写全启停六步、演示七步与两 sink 现状：终端文本可用，灯条无数据源；网关具备 frame/audio/light_state 通路，但 nova 后端均未发送。

## 四、自证

节选：「**`simh-nova` 不在注册表内**：全文扫描 `nova` 字样在 `gateway.py` 中**零命中**；`EMULATORS` 字典于第 89 行闭合。」计量：v6 文案 20706 字节；另实测 `simh_nova.py` 181 行、6 网格各 16 顶点 / 72 索引。扫描全程仅用 py -3.7 只读，未执行写操作与外部访问。

## 五、遗留/未做

- simh-nova 注册与 altair key 统一属 01 线/统筹动作，本卡只出交接建议，未执行改动。
- 后端未把命令真正注入 SIMH stdin、不发 light_state，灯条无帧，仍待 01 线。
- 16 位字长与 8 位拨键/灯的结构缺口未补，需内容线后续排期。
- 网格精确尺寸、就绪横幅、启动命令语法均标「需核实」，未实测。
- 368-F 完成报告未在 docs/ 检出，网格证据以包内 MESHES.md / THIRD_PARTY.md 与本次实测为准。

## 六、与任务书漂移

无实质漂移：交付物路径、v6 文件名、体例与红线均按任务书执行。唯一回写：v5 把 altair 注册 key 记为 `simh-altair8800`，本卡按实扫更正为 `simh-altair-8800`，已在 v6 §2.3 登记。
