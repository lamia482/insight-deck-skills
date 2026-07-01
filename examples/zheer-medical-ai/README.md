# 浙大二院医疗 AI — Golden Example

回归用例：验证 pipeline 输出与期望结构一致。

## 输入

`input/source.md` — 会议记录摘要

## 期望产出

| 文件 | 用途 |
|------|------|
| `expected/06_deck_plan.json` | expand 阶段金标准 |
| `expected/slides_plan.md` | adapter 输入金标准 |

## 验证步骤

1. 用 insight-deck 跑 `input/source.md`，`theme=medical`，`mode=structure_only` 或全 pipeline
2. 对比 `stages/06_deck_plan.json` 与 expected：primary modules 齐全、KPI 有 source_span
3. 生成 `slides_plan.md`，对比 expected 页数与标题
4. Mode C：`python3 scripts/md_to_slides_plan.py ...` 后 `--slides 1` 冒烟

## 期望模块覆盖

- 顶层架构 / 数据资产 / 算力 / APTS / 临床场景 / 落地理念
