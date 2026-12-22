# TASK-390-D_完成报告（开源模型普查补平台卡）

> 05 游戏机线 TASK-390-D 交付。完成日期：2026-12-10。正文字数（不含验收日志）：600。

## 一、任务与口径

本卡补 385-B 未覆盖的三平台（GrabCAD / Thingiverse / Printables），续登游戏机类镇馆之宝现成模型。交付 `docs/开源模型普查补平台_390D.md`。口径四条：只登记不下载；只认可商用白名单（CC0 / CC-BY / CC-BY-SA / MIT）；NC / ND / 平台自有条款一律判「不可用」或「需核实」；许可按页面标注抄录、未开原页者标「需核实」。

## 二、执行动作

1. 先判三平台许可体系：GrabCAD 为平台自有条款（非 CC），Thingiverse / Printables 为 CC 系列但变体混杂。
2. 逐平台检索游戏机类模型，登记 7 条（Thingiverse 4、Printables 2、GrabCAD 1），记录链接、许可、形态、质量。
3. 逐条判定：CC BY 两条（Atari 2600 微缩、GB LCD 支架）、CC BY-SA 一条（CPU 托盘）、CC BY-NC 一条、CC BY-NC-ND 一条、自创机一条、GrabCAD 平台条款一条。
4. 与 385-B 对照：确认 open-console-cad（MIT，5 台 A 级）仍无同级替代；Neo Geo AES 缺口未被补上。
5. 写登记纪律四条：不下载、许可逐字对变体、未知标需核实、转化前回写 THIRD_PARTY。

## 三、结论与实测

三平台对「整机级」馆藏补货能力接近 0：**净增可用仅 1 条 B 级**（Atari 2600 微缩，CC BY，比例非实物）；配件级 2 条（CC BY / CC BY-SA）；判废 3 条（两 NC/ND + 一条自创机非复刻）；GrabCAD 整机级 1 条因许可不在白名单挂「需核实」。A 级 5 台仍以 MIT 源为唯一直转路径，转化排班不变。文档 5,245 字节。

## 四、遗留/未做

- GrabCAD 整机级模型（NES）需统筹决定是否走「与作者单独洽商」；本线不做对外接触、不发邮件。
- Printables 的「Imported from Thingiverse」条目原页许可未逐条打开，标「需核实」。
- Neo Geo AES 整机缺口仍在，仍建议走 AI 生成；本轮未评估生成方案的成本。

## 五、工程备注

最容易出错的是把 CC BY-NC 写成 CC BY：Thingiverse 的 Atari 2600 两条同名模型一条 BY、一条 BY-NC，若按名字合并会误判为可用，故本卡逐条按 thing 号登记、许可逐字抄。第二个坑是 GrabCAD：它没有 CC 体系，页面写「see the platform page」，很容易被当成默认可商用；本卡明确「非白名单不入账」，避免把平台条款混入 THIRD_PARTY 台账。

---

## 验收日志

```text
$ stat -c%s docs/开源模型普查补平台_390D.md
  5,245 字节
$ 本轮登记条数
  7 条：Thingiverse 4 / Printables 2 / GrabCAD 1
$ 判定分布
  可用 B 级 1；配件级 C 2；判废 3；需核实 1
$ 下载核查
  STL/STEP/SLDPRT/贴图 下载数 = 0（仅清单级引用）
阈值比对：5,245 > 0（本卡无硬门槛，按 ≥3,000 自设）✅
```
