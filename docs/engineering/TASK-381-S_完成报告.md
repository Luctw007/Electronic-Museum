# TASK-381-S_完成报告（mame 探测超时排查卡）

> 01 工程线 TASK-381-S 交付。完成日期：2026-12-10。正文字数（不含验收日志）：544。

## 一、任务与口径

排查 376-T 登记的环境侧 mame 探测超时，定位成因为"阈值过小 / 环境依赖 / 网络 IO"中哪一类，并做阈值的最小调整，交付 `docs/mame探测超时排查_381S.md`。口径：结论必须有对照测量，不能只凭一条超时日志归因；无法排除的假设一律标 [需核实]；改动限定在探测参数，不动探测语义（失败仍只降级、不计 rc）。

## 二、执行动作

1. 复现：doctor（15s 阈值）对 `mame_binary` 与 `slot:mame-apple2` 均报 `timed out after 15 seconds`，体检 57s，末尾带 WMIC 提示。
2. 直测二进制：以 30s / 60s 上限三次跑 `mame.exe -version`，得 30.89s / 31.35s / 30.92s，rc=0，输出 `0.289 (mame0289)`；第二次不加速，排除冷加载与网络 IO。
3. 归因：阈值 15s < 真实耗时 31s 为直接原因；30s 固定等待与 WMIC 拦截提示同期，判高度相关但标 [需核实]（未在放开策略下对照）。
4. 最小改动：`probe_version` 增 `timeout` 参数，新增 `PROBE_TIMEOUT=15.0` 与 `MAME_PROBE_TIMEOUT=45`（`DCM_MAME_PROBE_TIMEOUT` 可覆盖）+ `probe_timeout_for()` 按文件名选阈值，simh/stella 仍 15s。
5. 复跑验证：mame 两项转 `ver=0.289`，14 项 / 3 阻断不变，耗时 93s；`py_compile` 通过。

## 三、结论与实测

直接原因 **阈值过小**（15s < ~31s），诱因 **WMIC 拦截导致的约 30s 启动等待**（标 [需核实]），排除网络 IO 与二进制损坏。调整后探测可读、阻断数不变（3，全为待装二进制）。文档 3135 字节；改动单文件、可整段回退。

## 四、遗留/未做

① WMIC 是否为 30s 等待的唯一成因待放开策略后复测；② 未把探测耗时写进 doctor 输出（只外部计时）；③ 未对 simh/stella 调阈值（实测无需）；④ 阈值 45s 在更慢的环境可能仍需上调（env 可覆盖，未做自适应）；⑤ 未跑全量门禁（并发期由统筹统一测）。

## 五、工程备注

改动前 doctor 每次白等 30s（两次 60s）才判失败，现在把等待"兑现"为可用版本信息，属负成本收益：耗时从 57s 变 93s，但换到 mame 版本可读。回滚只需删 3 个常量与 2 处调用参数。

---

## 验收日志

```text
$ stat -c%s docs/mame探测超时排查_381S.md
3135

$ python - <<'EOF'   # 直测三次
run0 rc=0 耗时=30.89s out='0.289 (mame0289)'
run1 rc=0 耗时=31.35s out='0.289 (mame0289)'
run2 rc=0 耗时=30.92s out='0.289 (mame0289)'
EOF

$ stat -c%s third_party/mame/mame.exe
316431360

$ python scripts/emulator_doctor.py | grep -E "mame_binary|汇总"
[OK] mame_binary ... ver=0.289 (mame0289)
汇总：14 项，3 项阻断（MISSING/FAIL）
# 调整前：ver=（探测失败: ... timed out after 15 seconds）

$ python -m py_compile scripts/emulator_doctor.py && echo COMPILE_OK
COMPILE_OK

# 阈值比对：实测 31.0s vs 旧阈值 15s → 必超时（复现）；实测 31.0s vs 新阈值 45s → 通过（余量 14s）
```
