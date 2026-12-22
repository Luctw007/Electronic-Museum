# 348C_flow 孤儿清理记录

> 卡号：348-C（03 内容线）；清理对象：eniac / ibm5150 / pdp8 / vic20 / nokia-3310 五包的 `meta.json` 引用段；整改日期：2026-12-06。

## 一、清理策略

343-L 检出 38 条「annotations.json 有定义、meta.json 未引用」的 flow 类孤儿。逐条核对 `target` 字段后，全部采用**补引用**（不做删定义）：把孤儿 id 追加到 meta.json 中 `target` 所指装配体/组件的 `annotations` 数组，语义与展呈点一致，且不损失任何已撰写文案。

## 二、38 条孤儿逐条决策表

| 包 | 孤儿 id | target | 决策 | 理由 |
|---|---|---|---|---|
| eniac | first_general_computer | whole | 补引用 | 整机讲解点，挂整机 |
| eniac | women_programmers | whole | 补引用 | 人物讲解点，挂整机 |
| eniac | plugboard_programming | whole | 补引用 | 编程方式讲解，挂整机 |
| eniac | vacuum_tubes | cabinet | 补引用 | 真空管讲解，挂机柜 |
| eniac | decimal_arithmetic | accumulator_bank | 补引用 | 十进制运算，挂累加器组 |
| eniac | ww2_ballistics | whole | 补引用 | 弹道背景，挂整机 |
| eniac | reprogramming | whole | 补引用 | 重编程讲解，挂整机 |
| eniac | thirty_tons | whole | 补引用 | 体量讲解，挂整机 |
| ibm5150 | open_architecture | whole | 补引用 | 开放架构主题，挂整机 |
| ibm5150 | clone_ecosystem | whole | 补引用 | 兼容机生态，挂整机 |
| ibm5150 | bios_reverse | bios_rom | 补引用 | BIOS 逆向，挂 BIOS ROM |
| ibm5150 | isa_bus | isa_slot | 补引用 | ISA 总线，挂 ISA 插槽 |
| ibm5150 | industry_standard | whole | 补引用 | 行业标准主题，挂整机 |
| ibm5150 | microsoft_dos | whole | 补引用 | DOS 主题，挂整机 |
| ibm5150 | business_machine | whole | 补引用 | 商用机定位，挂整机 |
| ibm5150 | compatibles_wave | whole | 补引用 | 兼容机浪潮，挂整机 |
| pdp8 | minicomputer_category | whole | 补引用 | 小型机品类，挂整机 |
| pdp8 | dec_lineage | whole | 补引用 | DEC 谱系，挂整机 |
| pdp8 | front_panel_programming | panel | 补引用 | 面板编程，挂前面板 |
| pdp8 | core_memory | core_stack | 补引用 | 磁芯存储，挂磁芯栈 |
| pdp8 | paper_tape | tape_reader | 补引用 | 纸带输入，挂纸带机 |
| pdp8 | teletype_io | teleprinter | 补引用 | 电传 I/O，挂电传打字机 |
| pdp8 | minimal_isa | whole | 补引用 | 极简指令集，挂整机 |
| pdp8 | edusystem | whole | 补引用 | 教学系统，挂整机 |
| pdp8 | first_commercial_mini | whole | 补引用 | 首台商用小型机，挂整机 |
| vic20 | c64_predecessor | whole | 补引用 | C64 前身，挂整机 |
| vic20 | builtin_basic | rom | 补引用 | 内置 BASIC，挂 ROM |
| vic20 | tv_display | monitor | 补引用 | 电视显示，挂显示器 |
| vic20 | commodore_strategy | whole | 补引用 | Commodore 策略，挂整机 |
| vic20 | game_library | whole | 补引用 | 游戏库，挂整机 |
| vic20 | keyboard_case | case | 补引用 | 键盘一体机壳，挂机壳 |
| nokia-3310 | xpresson | xpresson_shell | 补引用 | Xpress-on 换壳，挂前壳 |
| nokia-3310 | snake_ii | whole | 补引用 | 贪吃蛇 II，挂整机 |
| nokia-3310 | durable | case | 补引用 | 耐用性，挂机壳 |
| nokia-3310 | monochrome_lcd | lcd_panel | 补引用 | 单色 LCD，挂 LCD 面板 |
| nokia-3310 | removable_battery | battery_cell | 补引用 | 可换电池，挂电池 |
| nokia-3310 | t9_input | key_matrix | 补引用 | T9 输入，挂键盘矩阵 |
| nokia-3310 | nokia_golden | whole | 补引用 | 诺基亚黄金期，挂整机 |

合计：补引用 38 条，删定义 0 条。

## 三、每包清理前后孤儿数对比

| 包 | 清理前 | 清理后 |
|---|---|---|
| eniac | 8 | 0 |
| ibm5150 | 8 | 0 |
| pdp8 | 9 | 0 |
| vic20 | 6 | 0 |
| nokia-3310 | 7 | 0 |
| **合计** | **38** | **0** |

清理后复检命令输出：

```
eniac: 孤儿0 []
ibm5150: 孤儿0 []
pdp8: 孤儿0 []
vic20: 孤儿0 []
nokia-3310: 孤儿0 []
```

## 四、逐包 validate 复跑日志

命令：`python D:\work\02\repo\tools\validate\validate.py D:\work\03\repo\content\<id>`

```
eniac        总计 93 条：PASS 93，FAIL 0
ibm5150      总计 84 条：PASS 84，FAIL 0
pdp8         总计 72 条：PASS 72，FAIL 0
vic20        总计 84 条：PASS 84，FAIL 0
nokia-3310   总计 84 条：PASS 84，FAIL 0
```

结论：五包 **FAIL 0**，孤儿全清零。
