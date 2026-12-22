# TASK-371-G 完成报告

## 任务
复核 gw 网关协议 v2 与 PROTOCOL 文档一致性（含 simh-nova/altair key 修正后）。

## 执行
跑 msg_inventory_check.py，比对网关收发消息类型与 PROTOCOL.md 登记。

## 结论
发 16 / 收 15 / 未登记 0，rc=0；371-B 补注册 simh-nova + canonical 归一不新增消息类型，协议一致性无差异。

## 交付物
- docs/协议一致性核对_371G.md（新增）。

## 遗留/未做
- 无新差异；协议本轮未改事件类型。
