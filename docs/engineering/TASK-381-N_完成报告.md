# TASK-381-N_完成报告（first_boot 手册修订 v10）

> 01 工程线 TASK-381-N 交付。完成日期：2026-12-10。正文字数（不含验收日志）：506。

## 一、任务与口径

把 godot first_boot 手册滚动到 v10，吸收 nova 灯条核实结论与 hp2100 注册现状，交付 `docs/godot_first_boot_v10.md`。口径：另存新版本、**不改 v9**；手册里出现的每个数字都必须有本轮来源（实测或缓存），无来源的一律标 [需核实]；界面侧动态数据只给取数方式，不给死值。

## 二、执行动作

1. 读母本 `docs/godot_first_boot_v9.md`（2089 字节），抽出 v9 的变更段、四行自检、首验注意、回滚四段结构。
2. 汇总本轮证据：nova 自检 3/3 PASS 与 slot MISSING、EMULATORS 7 条、doctor 14 项 / 3 阻断与 mame 0.289、门禁 108/108（01:21:21）、完工包 99→100 漂移。
3. 改写为 v10：新增"灯条代码侧可验、真机待二进制"与"mame 探测阈值 15s→45s"两段，动态数据段改为"勿硬编码"。
4. 回滚段补 `emulator_doctor.py` 的单文件回退路径，与 gateway / slot_loader 两处并列。

## 三、结论与实测

v10 实测 2910 字节（v9 为 2089，+821）。四段结构保持：①变更段四条（灯条 / hp2100 / mame 阈值 / 动态数据）；②四行自检不变；③首验注意含三处待装、WMIC 提示、[需核实] 位序、四台预留；④回滚三处单文件可逆。数字均可溯源：0.289 来自 doctor 实测，108/108 来自统筹缓存，99/100 来自本线 slots 与 discover 两次读数。

## 四、遗留/未做

① 灯条 SR 位序与面板键位仍 [需核实]（无真机）；② 未合并到 Godot 引擎内的首验脚本（属 04 线）；③ v9 保留未删，v10 为新增文件；④ 未写灯条订阅的前端示例代码（越界 04 线）；⑤ 完工包终值待统筹收口；⑥ 未做 v9 与 v10 的逐条 diff 表，只记字节与变更段；⑦ 未同步更新 376 轮总览中指向 v9 的行。

## 五、工程备注

手册按"版本另存"管理，v9 只读不改；本轮所有新增数字都带来源标注，避免手册成为"数字谣言"的载体。变更段只写有证据的四条，不铺陈。

---

## 验收日志

```text
$ stat -c%s docs/godot_first_boot_v10.md docs/godot_first_boot_v9.md
2910    docs/godot_first_boot_v10.md
2089    docs/godot_first_boot_v9.md      # v9 未改动（另存新版本）

$ grep -c "需核实" docs/godot_first_boot_v10.md
2                       # 位序/面板键位，1 处正文 + 1 处首验注意

$ python -m gw.emulators.simh_nova --selftest | tail -1
SELFTEST PASS
$ python scripts/emulator_doctor.py | grep mame_binary
[OK] mame_binary ... ver=0.289 (mame0289)

# 阈值比对：v10 ≥ v9（2910 > 2089）→ 版本增补；引用数字 4 项均可溯源
```
