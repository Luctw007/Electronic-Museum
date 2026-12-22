# TASK-387-N_完成报告（槽位契约章维护卡）

> 02 管线线 TASK-387-N 交付。完成日期：2026-12-10。正文字数（不含验收日志）：553。

## 一、任务与口径

本卡维护槽位契约章登记，复起 02 独立 checker 对 device_class='minicomputer' 的枚举差并登记裁决前状态。口径：只登记不改契约正文、不改 01 线 manifest、不改 slot_check.py；slots_root 以位置参数传入；minicomputer 枚举 SV-02 属既有假阳性；不跑 verify_all。

## 二、执行动作

①跑 tools/validate/slot_check.py 并传 //LUCTW/work/01/repo/01/slots，取槽位 7 / 介质 0 / FAIL 2 / WARN 0；②定位两处 FAIL 为 simh-hp2100 与 simh-nova 的 minicomputer 不在枚举；③核其余五槽位 SV-01~05 全 PASS；④对照 01 权威 checker SC-01 违规 0 的既有登记；⑤维持三条候选处置并写明契约章状态。

## 三、结论与实测

387N 文档实测 3291 字节（382N 2804，+487）。槽位 7 / FAIL 2 / WARN 0 与 377-N、382-N 逐项一致，连续第三次复现，非本轮引入。两处 FAIL 同为 DEVICE_CLASS_ENUM 未含 minicomputer 这一根因，01 权威 checker 报 SC-01=0，按统筹口径定性为既有假阳性，登记不改脚本。

## 四、遗留/未做

三条候选处置（02 扩枚举 / 01 manifest 回落 computer / 维持现状只标注）仍待统筹裁决，本轮维持第三项；若选扩枚举须同轮 slot_check.py 升版 + 自测包 v1.3 + CONTRIBUTING 提示撤销。契约 v0.5 正文与母本草案 44088 字节未动。下轮复测裁决是否回写。未跑全量门禁、未做 git、零联网零下载。

## 五、工程备注

- slots_root 以位置参数传入，不是可选开关，写清命令形态避免下轮误用默认路径。
- 把 02 独立 checker 的 FAIL 2 与 01 权威 checker 的 0 违规并列，明确差异在实现侧而非契约侧。
- 风险面写到贡献者自测包：slot_check.py 19474 字节在包内，误判会挡下小/大型机类贡献。
- 本轮未调度 01 权威 checker，SC-01=0 沿用 382-N 登记，未臆造本轮实测。
- 未改契约正文、未改 01 线 manifest、未改 slot_check.py，只登记。
- FAIL 2 与 WARN 0 并列登记，说明两处是硬失败而非告警，判读口径与 382-N 一致。
- 三条候选处置按改动面从大到小排列（扩枚举 / 回落 / 维持），便于统筹一次性裁决。

---

## 验收日志

```text
$ stat -c %s docs/槽位契约章维护_387N.md docs/槽位契约章维护_382N.md
3291   387N
2804   382N（母本未改）
$ python tools/validate/slot_check.py //LUCTW/work/01/repo/01/slots | head -1
== 槽位系统（槽位 7 个，介质目录 0 个，FAIL 2，WARN 0）==
$ python tools/validate/slot_check.py //LUCTW/work/01/repo/01/slots | grep -c 'FAIL SV-02'
2      （simh-hp2100 / simh-nova，均为 minicomputer 枚举差）
门禁基线（统筹实测、本轮唯一次）：109/109 通过 rc=0（2026-12-10，100 内容包 + 9 非包步）
阈值比对：FAIL 2 全为既有假阳性；只登记不改脚本，基线门禁不受影响  ✔
```
