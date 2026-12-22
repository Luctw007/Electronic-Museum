# TASK-382-P_完成报告（第三批四台 manifest 预审卡）

> 02 管线线 TASK-382-P 交付。完成日期：2026-12-10。正文字数（不含验收日志）：520。

## 一、任务与口径

滚动 377-P 至 v8，预审第三批四台（hercules-s370 / openmsx-msx2 / mini-vmac-macplus / 86box-pcxt）的 manifest 预留方案，登记仍待点头。口径：预审不建正式 manifest、不改 01 线文件、不下载二进制。

## 二、执行动作

1. 逐字段复核四台的八项（device_class / backend_type / module / binary_env / binary_hint / media_class / 许可 / 目标设备）；
2. 核对四台在模拟器母表 34 条内均在册；
3. 复核 01 线槽位仍为 7 个，无新 manifest；
4. 新增参照：用本轮 osborne-1 作为 computer 类落地模板。

## 三、结论与实测

预审文档 2879 字节。四台字段齐备、无回退；media_class 仍四项标「需核实」；枚举差提示延续（转正时用 computer 可避 SV-02）；唯一前置仍是用户点头三项（顺序 / 合规路径 / BIOS-ROM 红线）。

## 四、遗留/未做

四台均无二进制来源确认（binary_hint 只写目录名）；openmsx-msx2 的 device_class 由 console 修正为 computer 的动作待 01 线建 manifest 时执行。

## 五、工程备注

- 预审表按字段为行、四台为列，便于横向对比缺项，而不是逐台读叙述。
- 「唯一前置是点头」这句每轮复述一次，防止被误读为技术未就绪。
- 本轮新增的 osborne-1 参照价值在于：它证明 computer 类 + emulator=none 也能过 84 条断言，无需为四台强行找后端。
- 四台若转正，SV-03 会按「无 binary」通过，但「真跑」仍依赖用户装置，这一区分写在遗留里。
- 预审不写启动命令与路径细节，避免被当作可执行方案直接照抄。
- media_class 四项待核实是四台共同短板，转正前须逐台补依据，不能沿用同类设备的默认值。
- 文档长度与 377-P 同档，未因新增参照段而膨胀。
- 四台的许可分档里只有 hercules 的 QPL 已核实，其余三项均带需核实标记。
- 预审不写 manifest 的 JSON 片段，防止被直接复制成正式文件绕过点头流程。

---

## 验收日志

```text
$ stat -c %s docs/第三批四台manifest预审_382P.md
2879
$ ls 01/repo/01/slots/emulators
fake-slot mame-apple2 simh-altair-8800 simh-hp2100 simh-nova simh-pdp8 stella   （仍 7，未建新 manifest）
$ grep -c "computer" docs/第三批四台manifest预审_382P.md
4      （表中 3 处 + 枚举差提示 1 处）
```
