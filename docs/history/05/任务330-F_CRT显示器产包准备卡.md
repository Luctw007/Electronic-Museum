# 任务 330-F · CRT 显示器产包准备卡

## 1. 适用账号
05 游戏机线（轻量化线）。只改 `D:\work\05\`，纯准备零联网。

## 2. 前置（绝对路径）
- `D:\work\05\repo\docs\research\apple-ii\30_显示外设低模样板预研卡.md`（CRT 节五要素）
- `D:\work\05\repo\docs\research\apple-ii\28_游戏摇杆产包准备卡.md`（准备卡体例母本）
- `D:\work\05\repo\content\crt-tv\meta.json`（显示设备 output_sinks 体例）
- `D:\work\05\repo\docs\catalog\家电影音与外设大类_目录_v2.jsonl`（P-MO-000001 实扫）

## 3. 交付物
`D:\work\05\repo\docs\research\apple-ii\32_CRT显示器产包准备卡.md`（>2500 字节）：产包字段清单 + assemblies 拆分 + 接口红线 + 需核实清单 + 目录方案。

## 4. 验收（可执行核对清单）
- [ ] 字节数 >2500；五节标题命中（字段清单/assemblies/接口红线/需核实/目录方案）
- [ ] id 定稿（建议 `crt-monitor`，与目录回填一致）/ era=1976 / manufacturer=多家厂商 / category=display（输出端，以 schema 为准，对齐 input-device 对偶）
- [ ] media_hint=none（无存储介质显式说明）；output_sinks 单视频 crt_display（无 audio）
- [ ] assemblies 5 件对齐预研卡（tube/bezel/chassis/control_panel/base）
- [ ] 接口红线 video_connector（RCA/NTSC 复合视频）清单级引用；目录 P-MO-000001 回填方案（不落地）

## 5. 红线
不下载 ROM/BIOS/二进制/贴图；不编造史实；只改 05 目录；禁低质；media_hint=none 显式标注（输出端无存储介质）；接口/信号无来源标 [需核实]。

## 6. 预算
40（轻量文档档，25–40 积分；预算栏 ≤230）。

## 7. 完成报告路径
`D:\work\05\repo\docs\TASK-330-F_完成报告.md`（500–600 字）。

## 8. 自包含
纯准备卡，仅依赖已产出的 30 号预研卡、28 号准备卡与目录实扫，可独立验收；产包由 330-G 承接。
