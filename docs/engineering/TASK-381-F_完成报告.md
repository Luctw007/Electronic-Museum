# TASK-381-F_完成报告（网关协议 v2 一致性复核卡）

> 01 工程线 TASK-381-F 交付。完成日期：2026-12-10。正文字数（不含验收日志）：508。

## 一、任务与口径

复核 gw 网关 stdio 行式 JSON 事件协议 v2 与 `gw/PROTOCOL.md` 的一致性，交付 `docs/协议一致性核对_381F.md`。口径：以 `msg_inventory_check.py` 的"未登记 0"为硬指标，另抽查 4 条关键消息的字段形状；协议为契约文档，无一致性问题不改版。

## 二、执行动作

1. 取母本：任务卡写 `协议一致性核对_376F.md`，实际为 `docs/协议一致性核对_376G.md`（1728 字节），按实际文件取用并回写偏差。
2. 跑 `python scripts/msg_inventory_check.py`，抓发出 16 / 接收 15 / 未登记 0 与末行提示。
3. 抽查 `start_device`、`start_device_ack`、`frame_ready`、`error` 四条，对照 PROTOCOL §10.1~§10.3 的字段表。
4. 判断本轮改动（doctor 探测阈值）是否触碰网关事件流，并复核 376-B/376-C 继承项。

## 三、结论与实测

**发 16 / 收 15 / 未登记 0**，rc=0，与 376-G、371-G 完全一致，零漂移。抽查四条的字段形状未变：nova 的 `format=mono1` 走"format 字段透传"路径，不是新增枚举，故 PROTOCOL v2（16995 字节）无需改版。抽样覆盖控制面（`start_device`）、应答面（`start_device_ack`）、数据面（`frame_ready`）与错误面（`error`），四类都有对照，不是只挑好看的看。本轮唯一代码改动在体检脚本，不参与事件流，协议零影响。文档 2102 字节。

## 四、遗留/未做

① 未做网关与真实 Godot 客户端的端到端联调（属 04 线实机范围）；② `mono1` 若未来成为强枚举，需要在 PROTOCOL 增补格式表——当前判为透传，暂不预置；③ 未做协议版本兼容矩阵（v1 客户端回归）的实跑；④ 未改动 `gw/` 任何文件；⑤ 未把"新增事件类型需先登记"写成脚本级断言，仍是人工核对。

## 五、工程备注

消息清单工具是静态提取（扫 `type=` 字面量 + PROTOCOL 登记表），非抓包，故可作为低成本回归常驻；代价是动态拼 `type` 的写法会漏，新事件必须显式登记（本轮未触发）。本轮无 git 操作。

---

## 验收日志

```text
$ stat -c%s docs/协议一致性核对_381F.md
2102

$ python scripts/msg_inventory_check.py | tail -4
网关接收消息类型（去重 15）：ack, audio, error, frame, heartbeat, input_ack, input_event, light_state, list_emulators, load_state, save_state, slots_summary, start_device, state, stop
[提示] 全部消息类型已在 PROTOCOL.md 登记
汇总：发 16 / 收 15 / 未登记 0
RC=0

$ stat -c%s gw/PROTOCOL.md
16995

# 阈值比对：未登记 0（阈值 =0）→ 通过；发 16 / 收 15 与 376-G 基线一致 → 零漂移
```
