# TASK-376-C 完成报告

> 对应任务书：`01/任务376-C_simh-nova 后端注入与灯条数据补齐卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/gw/emulators/simh_nova.py`（改：stdin 注入 + mono1 灯条帧 + `--selftest`）
- [x] `01/repo/01/docs/simh_nova注入灯条补齐_376C.md`（新增，2823 字节）
- [x] 本报告

## 二、执行过程

1. 缺口定位：读 `content/data-general-nova/runtime.json` 得 output_sinks 两条（indicator_lamps_0 / terminal_0），再读后端源码——注释明写「不产帧」，且 `Popen` 未开 `stdin`，`on_input` 只追加命令文件，模拟器根本读不到，属"记账式注入"。
2. 注入落地：`Popen` 补 `stdin=subprocess.PIPE`；`on_input` 先按 `TTY_TEXT_MAP` 取 TTY 文本直写 stdin（`_inject_text`），失败或无进程回落命令文件，并在命令记录写 `injected=stdin|cmdfile` 便于审计。
3. 灯条落地：新增 `encode_mono1_lamp_frame`（16 位 SR → mono1，MSB 打包 2 字节）、`_lamp_loop`（10 fps）、`_emit_lamp_frame`（sink=indicator_lamps、format=mono1、16×1、codec=raw）；输入经 `_set_sr_bit` 记 SR 并即时补帧；`on_stop` 停线程。
4. 自测与端到端探针：`--selftest` 三断言 PASS；另以 python 子进程替代模拟器做 0.7 秒采集，验证帧流、sink、编码与注入计数。

## 三、验收结论

373-P 登记的两处缺口均落地：注入由「写文件、进程读不到」变为「直写 stdin、失败回落并留痕」；灯条由「完全没有帧」变为「16 位 mono1、10fps、输入即时补帧」。主画面仍不产帧——Nova 是终端文本流机器，符合 pdp8 母本口径，灯条是独立 sink，不冒充 CRT。

## 四、自证

`--selftest` 输出三行断言全 PASS（编码 0000/0001/8000 各 2 字节；注入回读 PROBE、rc=0；无进程返回 False）；端到端 0.7s 得 7 帧、stop 后新增 0、末帧 data=0008 对应 KEY_3 的 bit3、注入 stdin=1 回落=0。文档 2823 字节。

## 五、遗留 / 未做

① 灯条 SR 位序与面板键位映射标 `[需核实]`，待 SIMH Nova 二进制就位后做真机对灯；② terminal_0 主画面仍无帧，属骨架设计、非本卡范围；③ 未做真机联调（二进制待用户）。

## 六、与任务书的漂移与红线

任务书要求「后端注入/灯条，最小改动」，实现严格单文件、未新增事件类型（376-G 佐证未登记 0）、未引入第三方依赖；自测用 python 子进程替代模拟器，避免触碰 ROM 与二进制。红线：只改 01；未下载任何二进制；未核实项均标 `[需核实]`。

## 验收日志

命令：`python -c "from gw.emulators import simh_nova; ..."`（`--selftest`）

```
lamp mono1 bytes=2：sr=0x0000 0000 / sr=0x0001 0001 / sr=0x8000 8000
stdin 注入：写=True 回读='PROBE' rc=0
无进程回落：_inject_text → False（期望 False）
SELFTEST PASS
```

命令：端到端探针（python 子进程替代模拟器，0.7s 采集）

```
[simh-nova] 灯条线程启动：16 位 mono1 / 10.0 fps（surface=indicator_lamps）
事件统计: {'frame': 7, 'input_ack': 1, 'state': 1}
帧数: 7  灯条 id: 7  stop 后新增: 0
末帧字段: sink=indicator_lamps format=mono1 w=16 h=1 codec=raw data=0008
解码 bit3 置位: True
注入计数: stdin=1 回落=0
```
