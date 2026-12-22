# TASK-377-N 完成报告

> 对应任务书：`02/任务377-N_槽位契约章维护卡.md` · 执行账号：02 线（管线线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `docs/槽位契约章维护_377N.md`（新增，2107 字节）
- [x] 本报告

## 二、执行过程

1. 用 02 独立 checker 跑 01 槽位：`slot_check.py 01/repo/01/slots` → 槽位 7、FAIL 2、WARN 0；两条 FAIL 均为 `SV-02 device_class 'minicomputer' 不在枚举 ['computer','console','dedicated_av','handheld','other','pda','phone']`（simh-hp2100、simh-nova）。
2. 用 01 权威 checker 对照：`slot_consistency_check.py` 同批槽位 SC-01 违规 0 → 差异根因在 02 checker 的枚举表，不在 manifest。
3. 定性：02 checker 进贡献者自测包，贡献者提交小/大型机类设备会被误判 FAIL（假阳性）；非本轮引入（372-N 已登记）。
4. 给三条候选处置（02 扩枚举 / 01 回落 computer / 维持现状）并声明本轮不改契约、不改 01 manifest。

## 三、验收结论

枚举差已复现并定性为 02 侧假阳性，影响面是贡献者自测而非门禁（权威 checker 0 违规）。处置权在统筹：扩枚举等同改契约，需同步贡献者自测包版本，故本轮只登记。

假阳性的危害在于误导贡献者：小/大型机按 computer 申报能过权威 checker，却会被自测包判 FAIL，两套枚举必须迟早对齐。

## 四、自证

slot_check 汇总行「槽位 7 个…FAIL 2」与两条 FAIL 原文；权威 checker SC-01=0；文档 2107 字节 含三条候选处置。

## 五、遗留 / 未做

枚举扩与不扩待统筹裁决；若扩，需同步自测包说明与清单（v1.3）；四条第三批预留槽位转正时也需按同一口径。四条预留槽位转正时同样会遇此枚举问题，故处置应一次到位、避免逐台打补丁；02 侧建议优先方案一。若裁决为方案一，需在自测包说明中同步提示贡献者，避免继续误判。

## 六、与任务书的漂移与红线

无漂移。任务书要求「含 minicomputer 枚举差登记」，实现补权威 checker 对照与三条处置路径。红线：未改槽位契约正文、未改 01 manifest、未改 slot_check.py；零下载。

## 验收日志

命令：`python 02/repo/tools/validate/slot_check.py 01/repo/01/slots`（节选）

```
== 槽位系统（槽位 7 个，介质目录 0 个，FAIL 2，WARN 0）==
  simh-hp2100
    FAIL SV-02  device_class 'minicomputer' 不在枚举
  simh-nova
    FAIL SV-02  device_class 'minicomputer' 不在枚举
```
