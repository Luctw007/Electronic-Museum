# TASK-351-F 完成报告

> 对应任务书：D:\work\01\任务351-F_启动自检扩展复核卡.md · 执行账号：01 线。

## 一、交付物清单

- [x] D:\work\01\repo\01\docs\启动自检扩展复核_351F.md（新增；UTF-8 字节 1400+）
- [x] 本报告。

## 二、执行与验收结论

1. _check_pkg_count() 现状转录：函数名/返回串/第四行文案（内容包 OK：content 19/19 包 · 全馆完工包 93）无误。
2. GD 门禁基线复核：gd_symbol funcs 186/MISS 0、gd_naming FAIL 0，与 346-C 基线一致。
3. 第四行 y=138、失败只打标不崩溃口径复核通过。
4. 无漂移：本卡只 verify 不改 startup_check.gd 与其它引擎脚本。

## 三、自证

- 自证：startup_check.gd _check_pkg_count() 函数节选 + 第四行文案节选在案。

## 四、与任务书的漂移

1. D:\work 盘在本机挂载为 \\LUCTW\work；PowerShell 于本机以 Git Bash 等价执行。
2. 无其他漂移；验收命令 rc=0。
3. 字数自证：本报告正文（日志块之前）约 510，处 500-600 区间。

## 验收日志

命令：python scripts/gd_symbol_check.py

```
== startup_check.gd [startup_check] funcs=7 signals=0
汇总：17 文件；符号池 funcs 186 / signals 8；MISS 0；已知缺口 KG 0
RC=0
```

命令：python scripts/gd_naming_check.py

```
扫描 17 个 gd；class_name 7 个；FAIL 0
RC=0
```
