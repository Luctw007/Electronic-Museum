# TASK-372-J 完成报告

**任务**：372-J schema 0.3 落地复核卡（02 线），复核 schema 0.2→0.3 落地状态。
**交付物**：`docs/schema0.3落地复核_372J.md`，实测 **2051 字节**。

**执行摘要**：只读复核 schema 现态：`content/schema/device_spec.schema.json` 实盘 **15701 字节**（md5 `4ca776c86264f35646ff391dd92c732c`），与 362/367 一致、无漂移；title / meta.spec_version enum["0.2","0.3"] / meta.firmware_refs 可选数组 / $defs.firmware_ref 形态逐项 ✓。逐包扫描：03 线 38 包 + 05 线 60 包 = **98 包，全部 spec_version=0.2**（含 03 线并行 atari-400 / atari-800xl / data-general-nova），0.3 计 0、缺失 0——存量零回归，`verify_all` 107/107 通过佐证。validate.py 消费点 R-071（spec_version∈{0.2,0.3}）/ R-002 不变；media 声明字段搁置（R-092 + runtime.media_hint）保持；与 347-H 落地说明（2420 字节）一致。

**遗留/未做**：不改 schema、不改 validate.py；无包主动升 0.3，升级窗口未触发；347-T 遗留第 6 条维持关闭。

**漂移回写**：任务书路径前缀 `D:/work/02` → 实落 UNC `\\LUCTW\work\02`；母本 367-J 记 97 包 / 106/106，本轮据实更正为 98 包 / 107/107 并补逐包扫描证据，非漂移。
