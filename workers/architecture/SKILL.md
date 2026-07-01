---
name: insight-deck-architecture
description: Internal worker for insight-deck. Build information architecture tree and primary modules.
---

# insight-deck-architecture (Step 3)

## Input

- `stages/02_knowledge.json`
- `stages/00_theme.json`

## Output

`stages/03_architecture.json` — schema: `schemas/architecture.schema.json`

## Procedure

1. Finalize `primary_modules[]` with stable `id`, `name`, `children[]`
2. Build `info_tree` nested structure
3. Mark `emphasis[]` for KPI-heavy or strategic modules
4. Set `page_candidates[]`: which modules get standalone pages (`standalone_page: true`)

## Rules

- **No visual/layout decisions** — structure only
- Typically 3–8 primary modules
- Center product/platform modules → `emphasis` + often `standalone_page` after expand
