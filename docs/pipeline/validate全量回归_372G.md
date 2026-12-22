# validate 全量回归复核（372-G）

> 任务：TASK-372-G（02 线）。在 367 轮终检闭环（atari-800xl 入闸）后，复跑全量门禁与 validate 抽样；本轮 03 线并行产出 data-general-nova、nokia-5110 转入 done，终检确认 98 包无回归。**只读复核，不改包、不改校验器。零联网零下载。**

## 一、全量门禁（实测，终检）

| 工具 | 命令 | 结果 |
|---|---|---|
| verify_all | `python 01/repo/01/scripts/verify_all.py --daily --cache` | **107/107 通过，RC=0**（98 内容包 + 9 非包步） |
| catalog_ref | `tools/validate/catalog_ref_check.py` | REF-01~04 全 0，**FAIL 0**（98 包 / 1583 行） |
| taxonomy | `tools/index/taxonomy_check.py` | 1583 条落树，**孤路径 0** |

verify_all 末行：`结果：107/107 通过`；`验收缓存已写 .../verify_last.json`（total=107 / passed=107 / failed=[]）。98 包逐项 `PASS FAIL 0`。

## 二、validate 抽样（实测，`tools/validate/validate.py`）

| 包 | 线 | spec_version | 总计 | PASS | FAIL | 备注 |
|---|---|---|---|---|---|---|
| data-general-nova | 03 | 0.2 | 84 | 84 | 0 | 本轮 03 线并行入闸包，era=1969，emulator=simh-nova，全绿 |
| nokia-5110 | 03 | 0.2 | 84 | 84 | 0 | 第四批本轮转入 done 包，全绿 |
| atari-800xl | 03 | 0.2 | 78 | 78 | 0 | 367 轮并行入闸包，本轮复测全绿 |
| atari-400 | 03 | 0.2 | 78 | 78 | 0 | 362 轮并行入闸包，本轮复测全绿 |
| amstrad-cpc464 | 03 | 0.2 | 66 | 66 | 0 | 第四批 done 包 |
| manchester-baby | 02（自测） | 0.2 | 49 | 49 | 0 | media:none，R-092 PASS |

抽样覆盖：本轮新增包（data-general-nova）、本轮转 done 包（nokia-5110）、上轮新入闸包（atari-800xl/atari-400）、第四批已 done 包（amstrad-cpc464）、02 侧自测包（manchester-baby），均 FAIL 0。

## 三、与上版关系

- `validate全量回归_367G.md`（2185 字节）记录 367 轮 atari-800xl 并行入闸（落盘即带反链、无 REF-02 闪烁）。
- 本轮新增 data-general-nova：03 线落盘初期曾出现时序差（catalog_ref REF-02=1、verify_all 一度 106/107、RC=1），03 线补反链后归零，终检 107/107、RC=0，时序差已闭环。
- 门禁基线由 106/106（97 包）升至 **107/107（98 包）**。

## 四、遗留/未做

1. 第三批四台未建 manifest，不纳入 validate（待用户点头，非回归）。
2. 抽样未覆盖全部 98 包逐包贴出（全量绿由 verify_all 107/107 背书）。
3. 不改 validate.py / 不改包 / 不改 registry。
