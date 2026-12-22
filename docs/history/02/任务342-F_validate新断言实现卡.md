# 任务342-F_validate新断言实现卡（342-F · 02 管线线）

> 适用账号：02 执行账号（Trae，VM2）。本轮 342-A~T 共 20 卡，由统筹（dsh）发布。

## 一、目标
在 validate.py 增加一条断言：runtime/meta 中声明 `media: none` 或「无介质」的包必须存在对应声明字段（对齐 dial-up-modem 先例）。改后跑测试套件 FAIL 0。

## 二、前置
- D:\work\02\repo\tools\validate\validate.py（先读，理解 Result/Report 结构、_check_* 方法族与 R-xxx 规则编号空间）
- D:\work\02\repo\content\schema\device_spec.schema.json（runtime.media_hint 枚举含 none）
- D:\work\05\repo\content\dial-up-modem\runtime.json（只读先例：media_hint=none、emulator=none、bios_required=false、bios_guide_url=null、output_sinks=[]）
- D:\work\02\repo\tools\validate\tests\run_tests.py（测试套件入口）

## 三、交付物
修改 D:\work\02\repo\tools\validate\validate.py（本卡唯一允许改的 .py）：
新增断言方法（建议命名 `_check_media_none`，规则编号按现有编号空间顺延）：当 runtime.json 的 `media_hint == "none"`（或 meta 声明「无介质」）时，必须存在对应声明字段——①`emulator == "none"`；②`bios_required == false`；③`bios_guide_url == null`；任一缺失/冲突 → FAIL，输出行格式与现有规则一致（`FAIL R-xxx <path> <消息>`），计入末行 FAIL 计数。对 media_hint 非 none 的包零影响；dial-up-modem 等存量 none 包应 PASS。
不改 schema、不改其他 .py；如需补反例优先用临时目录破坏法；确需常驻夹具时只允许改 D:\work\02\repo\tools\validate\tests\ 内夹具 json，并在完成报告注明。

## 四、验收证据要求
`python D:\work\02\repo\tools\validate\tests\run_tests.py` → 全部 PASS、FAIL 0；
`python D:\work\02\repo\tools\validate\validate.py D:\work\02\repo\content\test-device` → FAIL 0；
只读抽验先例包：`python D:\work\02\repo\tools\validate\validate.py D:\work\05\repo\content\dial-up-modem` → FAIL 0 且新断言 PASS；
反例自测：把 dial-up-modem 复制到系统临时目录，破坏 bios_required/emulator 字段后重跑 → 断言命中 FAIL（临时目录勿留在 02 仓库）。
贴全部日志与退出码。

## 五、积分上限
≤240

## 六、红线
只改 D:\work\02\（且只改 validate.py 一个 .py）；不下载 ROM/二进制/贴图；史实无来源一律标「需核实」；git 收口由统筹负责，本线不做任何 git 操作。不触碰 schema、不修改 03/05 线包文件（只读校验）。

## 七、完成报告
路径 `D:\work\02\repo\docs\TASK-342-F_完成报告.md`；500-600 字；贴验收日志；写"遗留/未做"段（含新规则编号、与 342-E/342-S 的依赖说明）。
