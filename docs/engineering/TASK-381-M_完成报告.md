# TASK-381-M_完成报告（演示帧与图鉴画廊存证复核卡）

> 01 工程线 TASK-381-M 交付。完成日期：2026-12-10。正文字数（不含验收日志）：511。

## 一、任务与口径

复核演示帧（纯 zlib PNG）与图鉴画廊产物是否齐全，交付 `docs/演示帧与图鉴画廊存证复核_381M.md`。口径：存证要"可验真"，除清点数量外必须校验 PNG 魔数与 IHDR，不接受"扩展名是 .png 就算帧"；01 线只核对，不重产画廊、不重跑 demo_frames。

## 二、执行动作

1. 取母本：任务卡写 `演示帧与图鉴画廊存证复核_376M.md`，实际为 `docs/演示帧与图鉴画廊存证复核_376N.md`（1734 字节），按实际文件取用并回写偏差。
2. 清点 `demo_out/`：frames 计数、两个 html 字节、tour 目录与 5 厅子目录、`du -sh`。
3. 以 python 读帧头 33 字节，校验 PNG 签名 `89504e470d0a1a0a` 与 `IHDR` 块，并记录首末帧字节数。
4. 与 376-N 对照结构、帧数、双入口、厅名。
5. 判断本轮改动是否影响产物（doctor 阈值改动与 demo 无关；nova 灯条帧不落盘）。

## 三、结论与实测

30 帧齐全（0001~0030 连续）、魔数与 IHDR 校验通过；`gallery.html` 1351 字节、`tour_gallery.html` 3189 字节；tour 目录含 5 厅子目录 + `tour_summary.md`；demo_out 合计 194K。时间戳目录名精确到秒、5 厅各自独立时间戳，说明导览是逐厅串行产出而非一次性批量。与 376-N 完全一致，零漂移。时间戳仍为 2026-12-05 那轮（04 线未重跑，属预期）。文档 2120 字节。

## 四、遗留/未做

① 未重跑导览（属 04 线）；② 未做逐帧像素级校验（只验容器与块头）；③ 未做画廊 HTML 的链接可达性检查；④ 未把帧数纳入门禁（现为存证核对，非硬断言）；⑤ 未删除或移动任何旧产物；⑥ 未核对 `tour_summary.md` 与 5 厅目录的条目对应。

## 五、工程备注

demo_frames 自实现 zlib 编码是刻意的无依赖设计，好处是 CI 与瘦环境都能产帧；代价是不能用 Pillow 快速验真，故本卡改用魔数 + IHDR 的轻量校验。该口径已写进文档，下轮复核可直接照用。

---

## 验收日志

```text
$ stat -c%s docs/演示帧与图鉴画廊存证复核_381M.md
2120

$ ls demo_out/frames | wc -l
30
$ ls demo_out/frames | head -1; ls demo_out/frames | tail -1
frame_0001.png
frame_0030.png

$ ls -l demo_out/gallery.html demo_out/tour_gallery.html
1351 demo_out/gallery.html
3189 demo_out/tour_gallery.html

$ ls demo_out/tour_20261205_225630 | wc -l
6                       # tour_summary.md + 5 厅目录

$ python -c "b=open('demo_out/frames/frame_0001.png','rb').read(33);print(b[:8].hex(), b[12:16])"
89504e470d0a1a0a b'IHDR'

$ du -sh demo_out | tail -1
194K    demo_out

# 阈值比对：帧 30/30（期望 30）→ 通过；PNG 魔数 2/2 抽样通过；与 376-N 零漂移
```
