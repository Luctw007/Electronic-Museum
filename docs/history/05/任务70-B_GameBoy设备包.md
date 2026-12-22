# 任务 70-B（05 线 2/2）：Game Boy 设备包生产（掌机第二台正式入包）

> 适用账号：05 线。前置：70-A（可并行）。依据：console-batch2/03_GameBoy.md、09/10 号建模卡与验收清单。
> demo_mode 起步（SameBoy MIT 预留真跑）。

## 一、交付物（`D:\work\05\repo\content\game-boy\`）

1. `meta.json`（era 1989；localized；category=game-console）；`runtime.json`（demo_mode；display=handheld_lcd+speaker+led；十字/AB/Start/Select 映射合法）；
2. `assemblies/` 占位盒 **6 件**：前壳（屏窗+AB 位）、后壳（电池仓）、主板（LR35902 位）、屏模组（**段码/点阵屏建模要点占位**：91x78 像素注记）、十字键模组、卡带；节点名=node_id、真实尺寸（对照 09 号卡）；
3. `annotations/annotations.json` ≥30 条（绿点阵屏、俄罗斯方块捆绑、更换卡带生态讲锚）；
4. `encyclopedia.md` ≥2500 字（手提机第一王朝、横井哲平线）；THIRD_PARTY 三件套；
5. validate **FAIL 0**；尺寸对照表（与 09 号建模卡逐项呼应）。

## 二、消耗条款

同 25/30/45/60-B/65-A 系列；≥2 轮。

## 三、完成报告（`docs/TASK-70B_完成报告.md`）

含 TASK-70 两份总收尾；与 G&W 的"手持双雄"展呈建议；开放问题。