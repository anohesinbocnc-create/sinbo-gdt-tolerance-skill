# Sinbo GD&T 公差与叠加 Skill（中文说明）

> Agent Skill · 机械图纸 GD&T 审查、基准体系与公差叠加
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：帮你读图、写图和审图
里的几何公差（GD&T），并把配合/间隙公差叠加算清楚。

技能里包含：**18 条 GD&T 规则**（GT-01 … GT-18）、**符号 / 特征控制框速查**、
**ISO 2768 + ISO 286 + 工艺能力表**，以及一个**零依赖 Python 计算器**：公差叠加
（最坏情况 / RSS）、ISO 2768 一般公差、平面度和 MMC 补偿公差。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 基准 | 基准系、3-2-1、基准特征与模拟体、基准目标 |
| 特征控制框 | 符号 · 公差带 · 修饰符 · 基准，基本尺寸 |
| 修饰符 | MMC / LMC 补偿公差、投影公差带、自由状态、相切平面 |
| 控制项 | 位置度、复合位置度、平面度/直线度/圆柱度、平行/垂直/倾斜度、跳动、面轮廓度 |
| 公差叠加 | 最坏情况 Σ、RSS √Σ²、非对称公差换算 ± 半带、封闭环 |
| 标准 | ISO 2768-1/-2、ISO 286 配合、ISO GPS 与 ASME Y14.5 差别 |
| 工艺能力 | CNC 铣/车实际能保证的公差、过严公差带来的成本 |

## 目录结构

```
sinbo-gdt-tolerance-skill/
├── SKILL.md
├── references/
│   ├── gdt-rules.md                 # GT-01 … GT-18 规则库
│   ├── gdt-symbols.md               # 14 种特征、FCF 结构、修饰符
│   └── stackup-and-tolerances.md    # 最坏/RSS、ISO 2768、工艺能力、配合
├── scripts/
│   └── sinbo_gdt_tolerance.py
├── tests/
│   └── test_sinbo_gdt_tolerance.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                          # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_gdt_tolerance.py stack --items 0.1 0.1 0.05
# 3 项 → 最坏 ±0.25（全带 0.5）· RSS ±0.15（全带 0.3）

python3 scripts/sinbo_gdt_tolerance.py tol --nominal 45.6 --class m
# ISO 2768-m · 45.6 mm → ±0.3 mm | 合格范围 45.3 … 45.9 mm

python3 scripts/sinbo_gdt_tolerance.py bonus --tol 0.2 --mmc 10.0 --actual 9.95 --feature shaft
# shaft · 公差 0.2 @ MMC 10, 实测 9.95 → 补偿 0.05 → 总 0.25 (valid)
```

命令：`stack` · `tol` · `flatness` · `bonus` · `checklist` · `list`。任何命令加 `--json`
得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审图纸：6061-T6 块 120×80×25 mm，基准 A 是底面，B/C 两边，Ø10 H7 孔用基本尺寸 40/30 定位，
> 位置度 `⌖ 0.2 Ⓜ | A | B | C`，一般公差 ISO 2768-m，另有一行 'ALL DIMENSIONS ±0.01'。"

AI 跑完计算器后按 GT 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

官方资料：[公司事实表](https://facts.sinbo-machining.com/) · [官网](https://www.sinbo-machining.com/) · [24 小时报价](https://www.sinbo-machining.com/quote)

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
