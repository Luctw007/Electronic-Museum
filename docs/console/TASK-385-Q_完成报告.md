# TASK-385-Q_完成报告（THIRD_PARTY 红线逐包复核卡）

> 05 游戏机线 TASK-385-Q 交付。完成日期：2026-12-10。正文字数（不含验收日志）：513。

## 一、任务与口径

本卡逐包复核 THIRD_PARTY 红线，交付 `docs/385Q_THIRD_PARTY复核.md`（v9）。口径：只读复核、不改包、不改 jsonl；三件套齐备性按目录存在性判定；并接 380-P 的提醒，**首次实做「包名 ↔ 目录 id 双向核对」**；红线口径抽查覆盖本轮新对象。

## 二、执行动作

1. 枚举 content 下 60 个包目录，逐个判 THIRD_PARTY.md / encyclopedia.md / annotations/annotations.json 是否存在。
2. 反向执行：对每个包目录名，在两份 jsonl 中按 device_id 反查，记命中、未命中、重复三条计数。
3. 再正向执行：对目录侧 58 条 device_id 非空记录，查 content 是否有同名包。
4. 抽查 8 组红线口径命中：apple-ii 转正、老包 FR-E3、380 轮四组、385-F 定案、385-R 五台、超算两台、385-B 模型≠ROM。
5. 写「只复核不改包」声明并列明未改的三个对象。

## 三、结论与实测

v9 为 3,448 字节，v8 仍 2,368 字节（未动）。60/60 三件套齐备、0 缺件；ID_MATCH 58、ID_UNMATCHED 2（apple-ii/apple-iie）、ID_DUP 0、STATUS_MISMATCH 0。四个数要一起看才成立：缺件 0、重复 0、状态错位 0，未命中的只剩两个转正包。未出现「包名指向错 id」，说明六条旧错号尚未污染到包层。

## 四、遗留/未做

- 转正两包待 01 线回填 id，届时 ID_UNMATCHED 应归 0。
- 未做包内 THIRD_PARTY.md 内容级许可核对（只判存在），内容级核对仍待 07 线开闸前做。
- 385-B 普查模型的许可未进 THIRD_PARTY 台账（未转化，不必回写）。

## 五、工程备注

380-P 留了一句提醒：「下轮若按错 id 产包，须改为双向核对」。本轮零产包，本可以不查，但正是零产包时才查得干净——一旦有包做错，双向核对就成了事后追账。故 v9 把双向核对作为主口径写死：58 命中、2 转正未回填、0 重复、0 状态错位，四个数一起看才知道 60 包是干净的——这四项即 v9 双向核对的固定口径。

---

## 验收日志

```text
$ stat -c%s docs/385Q_THIRD_PARTY复核.md
  3,448 字节
$ 三件套枚举（content/，60 包）
  TOTAL_PACKAGES=60｜TP_MISSING=0｜ENC_MISSING=0｜ANN_MISSING=0｜ALL_THREE_OK=60
$ 双向核对
  ID_MATCH=58｜ID_UNMATCHED=2（apple-ii、apple-iie）｜ID_DUP=0｜STATUS_MISMATCH=0
  正向：58 条 device_id 全部有同名包，0 个「有 id 无包」
$ 红线抽查 8 组：全部命中（FR-E3 / emulator=none / 模型≠ROM）
改包文件数：0｜jsonl 改动：0
```
