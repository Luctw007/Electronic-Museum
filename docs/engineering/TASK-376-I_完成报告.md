# TASK-376-I 完成报告

> 对应任务书：`01/任务376-I_真跑待装二进制登记卡.md` · 执行账号：01 线（工程线）· 执行日期 2026-12-09

## 一、交付物清单

- [x] `01/repo/01/docs/真跑待装登记_376I.md`（新增，1605 字节）
- [x] 本报告

## 二、执行过程

1. 跑 `python 01/scripts/emulator_doctor.py` 取三态：mame-apple2 / simh-pdp8 / stella 三项 [OK]（live）；simh-altair-8800、simh-hp2100、simh-nova 三项 [MISSING]。
2. 逐项登记 binary_hint 与 env 对应关系：altair→third_party\simh\altair8800 / SIMH_ALTAIR_BIN；hp2100→third_party/simh/hp2100 / SIMH_HP2100_BIN；nova→third_party\simh\nova / SIMH_NOVA_BIN。
3. 用 release_check R6 交叉验证：live 3 / dry-run 5 / missing 0（dry-run 指槽位有后端模块但无二进制），与 doctor 的 MISSING 三行一致，无非预期差异。
4. 标注本轮变化：待装口径由两台（altair、nova）扩为三台（+hp2100），与 376-B 补注册动作严格对应。

## 三、验收结论

三台待装二进制登记完整，hint 与 env 两列一一对应，用户按此放置即可从 dry-run 转 live。三台的「注册」与「后端能力」两项前置已由 376-B、376-C 完成，用户装好二进制后可直接联调，无需再改代码——这也是本卡的核心价值：把用户侧动作压缩到"只放文件"。

三台待装统一口径为「模块已注册、二进制未就位」，与四台预留方案态分开记，两类都不进阻断、也不进完成；口径分开是为了让下轮统计不把两类混作一类。

## 四、自证

doctor 汇总「14 项，3 项阻断」与三行 MISSING 一致；release_check R6 live 3 / dry-run 5 / missing 0 交叉印证；文档 1605 字节 含两表对照。

## 五、遗留 / 未做

本卡不代装、不下载任何 SIMH 二进制（红线）；hp2100 与 nova 的真机联调、nova 灯条对灯均待二进制就位。mame `-version` 15s 超时属探测降级，不影响 live 判定。另：binary_hint 用相对路径，doctor 按 REPO_ROOT 拼接并自动尝试 .exe 变体，用户放 pdp8.exe 这类带后缀文件也能命中。三台待装项与 release_check 的 dry-run 计数一致。

## 六、与任务书的漂移与红线

任务书标题只提 altair/nova 待装，正文要求含 hp2100，按正文执行并新增 hp2100 行，标题差异已回写。红线：只改 01；零下载动作；未放置任何二进制。

## 验收日志

命令：`python 01/scripts/emulator_doctor.py`（节选）

```
[OK] slot:mame-apple2   ...mame.exe ver=（探测失败: '-version' timed out after 15 seconds）
[MISSING] slot:simh-altair-8800 third_party\simh\altair8800
      >>> 把二进制放入 third_party\simh\altair8800 或设环境变量 SIMH_ALTAIR_BIN
[MISSING] slot:simh-hp2100   third_party/simh/hp2100
      >>> 把二进制放入 third_party/simh/hp2100 或设环境变量 SIMH_HP2100_BIN
[MISSING] slot:simh-nova     third_party\simh\nova
      >>> 把二进制放入 third_party\simh\nova 或设环境变量 SIMH_NOVA_BIN
[OK] slot:simh-pdp8 / slot:stella
汇总：14 项，3 项阻断（MISSING/FAIL）
```
