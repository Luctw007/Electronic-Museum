# TASK-376-G 完成报告

> 对应任务书：`01/任务376-G_网关协议 v2 一致性复核卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/docs/协议一致性核对_376G.md`（新增，1728 字节）
- [x] 本报告

## 二、执行过程

1. 跑 `python 01/scripts/msg_inventory_check.py`，得发出类型去重 16、接收去重 15、未登记 0。
2. 逐个核对本轮改动是否触碰协议面：376-B 只增注册表条目与归一函数，`start_device` 的字段与错误码（EMULATOR_NOT_FOUND / EMULATOR_BINARY_MISSING）不变；376-C 复用既有 `frame` 事件，仅把 sink 置 indicator_lamps、format 置 mono1。
3. 查 PROTOCOL v2 对 format 的定义：属透传字段、未做封闭枚举，与 `links` 分片路径同构，故 `mono1` 无需新增登记项，文档也无需改版。
4. 与 371-G 对照：发 16 / 收 15 / 未登记 0 三项完全相同，零漂移。

## 三、验收结论

协议 v2 与 PROTOCOL 文档一致性无差异、未登记 0。两项代码改动均在协议边界内：一项改「可接受的 emulator 名」，一项改「frame 的 sink/format 取值」，都不需要新增消息类型，也不改变 v1 兼容性。

结论落在「无需改版」上：协议未增字段、错误码未变，只多了注册表条目，故 v2 文档保持原样、不升版本。

## 四、自证

汇总行「发 16 / 收 15 / 未登记 0」；[提示] 全部消息类型已在 PROTOCOL.md 登记；文档 1728 字节 收录 16/15 两行完整类型清单。

## 五、遗留 / 未做

mono1 作为开放取值未做封闭枚举，本轮判定无需改协议文档；若后续要收紧 format 枚举，应由 02 线规范侧发起，01 线不擅自改协议文档。另：msg_inventory_check 只做静态扫描与登记比对、不启动网关，故不受端口占用与 WMIC 拦截影响。清单按行去重，不区分类别名与实例名。

## 六、与任务书的漂移与红线

无漂移。任务书要求「含 hp2100/altair key 修正后」复核，已按此口径逐项说明两项改动对协议的影响。红线：只读协议文档；未改 02 线文件；未新增事件类型。

## 验收日志

命令：`python 01/scripts/msg_inventory_check.py`

```
网关发出消息类型（去重 16）：audio_chunk, error, frame_ready, heartbeat_ack, input,
input_ack, light_state, list_emulators_ack, load_state, save_state,
slots_summary_ack, start, start_device_ack, status, stop, stopped
网关接收消息类型（去重 15）：ack, audio, error, frame, heartbeat, input_ack,
input_event, light_state, list_emulators, load_state, save_state,
slots_summary, start_device, state, stop
[提示] 全部消息类型已在 PROTOCOL.md 登记
汇总：发 16 / 收 15 / 未登记 0
```
