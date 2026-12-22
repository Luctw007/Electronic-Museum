# TASK-358-P 完成报告

## 一、任务与交付

按 358-P 任务卡，续写真跑联动文案至 v4，聚焦 altair-8800 在「simh-altair8800 已注册后」状态的联动文案。沿用母本对 pdp8 等其它真跑机型的既有文案不改写，只新增 altair-8800 联动段与必要衔接。产出两份新文件：

- 文案：`repo/docs/research/真跑联动文案v4_358P.md`
- 本报告：`repo/docs/TASK-358-P_完成报告.md`

文案全文共八节；其中第四节为 altair-8800 联动新增段，下分接线、启停、演示流程、输出 sink 衔接、清单级引用五个小段。

## 二、执行过程

1. 读任务卡与母本（353-P v3），确认续写口径与红线（只写 docs 下两个新文件、不下载任何二进制、不做 git）。
2. 核查 `01/repo/01/gw/gateway.py`：EMULATORS 已含 `simh-altair8800`（module=`gw.emulators.simh_altair_8800`、binary_env=`SIMH_ALTAIR_BIN`、binary_hint=`third_party/simh/altair8800`），即 01 线 356-B 补注册已落地。
3. 读 `content/altair-8800/meta.json` 与后端 `simh_altair_8800.py`，据此写出接线、启停、演示流程、输出 sink 衔接、清单级引用五小段；史实无来源一律标「需核实」，不臆造 SIMH 语法。

## 三、交付物自证

文案与母本的承接关系如下：第二节把 EMULATORS 注册表更新为 5 项（补入 simh-altair8800）；第三节把 altair-8800 联动状态由「缺口」改为「正常」；第四节为本次新增的 altair-8800 联动文案主体。文案字节数（PowerShell `(Get-Item ...).Length` 实测）：8537。文案节选如下：

> ### 4.3 演示流程文案（前面板手输小程序）
> 1. **复位**：按下 `sw_clear`（KEY_CLEAR），机器回初始态，`lamp_run` 熄灭。
> 2. **设定地址**：在 `sw_data_00..07` 拨出目标地址，按下 `sw_load_addr`（KEY_L）锁存地址。
> 3. **写入数据**：拨出 8 位指令码，按下 `sw_dep`（KEY_D）写入当前单元。
> 4. **检视核对**：按 `sw_exam`（KEY_E），灯条 `lamp_data_00..07` 显示当前单元内容。
> 5. **回起点运行**：重新 `sw_load_addr` 设定起始地址，按 `sw_start`（KEY_ENTER），`lamp_run` 点亮。
> 6. **暂停/复位**：按 `sw_stop`（KEY_STOP）暂停，或 `sw_clear`（KEY_CLEAR）复位收尾。

## 四、遗留/未做

1. 数据拨键 `sw_data_00..07` 在 `runtime.input_map` 无对应动作，本卡仅登记为「需核实」，未补 mapping，需 01 线或内容线评估补登记。
2. 灯条 `indicator_lamps_0`（mono1）后端「不产帧」，无位图数据来源，需 01 线补灯条位映射或内容线降级为静态展陈。
3. SIMH 命令名、就绪横幅、真机键位命名等史实细节均标「需核实」，未实测。
4. 未做：不修改 gateway.py 与任何 content 包；不下载 ROM/BIOS/二进制/贴图；不做任何 git 操作。

## 五、漂移回写

- 356-B 补注册已落地（gateway.py 实测已含 `simh-altair8800`），故无需回写「按注册后状态预写、注册落地待 01 线」。
- 与 353-P 建议值的差异：落地 `binary_env=SIMH_ALTAIR_BIN`（353-P 建议 `SIMH_ALTAIR8800_BIN`），与后端 `_find_binary()` 内部约定一致，属措辞差异，不影响联动，已在文案第二节注明。
- 以上漂移与遗留项均已同步写回文案正文，供后续线卡复核。
