# TASK-371-F 完成报告

## 任务
复核启动自检屏 gd 符号自检 MISS 0/FAIL 0。

## 执行
跑 gd_symbol_check.py 与 gd_naming_check.py。

## 结论
gd_symbol：17 文件、funcs 186/signals 8、MISS 0、KG 0，rc=0；gd_naming：17 gd、class_name 7、FAIL 0，rc=0。启动自检四行口径不变。

## 交付物
- docs/启动自检扩展复核_371F.md（新增）。

## 遗留/未做
- 无；startup_check.gd 本轮未改。
