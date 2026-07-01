---
name: insight-deck-story
description: Internal worker for insight-deck. Plan narrative arc and page roles.
---

# insight-deck-story (Step 4)

## Input

`stages/03_architecture.json`

## Output

`stages/04_story.json` — schema: `schemas/story.schema.json`

## Procedure

1. Choose `narrative_arc` (e.g. 现状→架构→产品→场景→价值→理念)
2. Build ordered `pages[]` with `page_id`, `role`, `title`, optional `module_ref`, `rationale`
3. Roles: cover | toc | overview | module | summary | qa
4. Every `primary_module` with `standalone_page` → one `module` page
5. Include `rationale` why each page exists in the story

## Arc templates

- **Conference share**: 背景 → 顶层设计 → 核心能力 → 落地场景 → 成效 → 理念
- **Product**: 问题 → 方案 → 架构 → 功能 → 案例 → 路线图
- **Policy**: 背景 → 目标 → 举措 → 保障 → 成效
