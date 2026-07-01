---
name: insight-deck-expand
description: Internal worker for insight-deck. Expand story+layout into full deck plan with compressed content.
---

# insight-deck-expand (Step 6)

## Input

- `stages/05_layout.json`
- `stages/03_architecture.json`

## Output

`stages/06_deck_plan.json` — schema: `schemas/deck_plan.schema.json`

## Procedure

1. For each story page, fill `content_blocks[]` per `knowledge/compression-rules.md`
2. Set `semantic_type`, `layout_id`, `module_ref`, `reading_order`
3. Auto pages: cover, toc (if >6 pages), overview, each primary module, summary, optional qa
4. Set `delivery_mode` on root from run manifest

## Rules

- **Only primary modules get standalone pages**; secondary blocks merge into module page
- Title ≤12 Chinese chars
- KPI blocks must include `source_span`
- One topic per page
