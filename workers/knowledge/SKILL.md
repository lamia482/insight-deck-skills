---
name: insight-deck-knowledge
description: Internal worker for insight-deck. Extract modules, KPIs, relationships from document JSON.
---

# insight-deck-knowledge (Step 2)

## Input

`stages/01_document.json`

## Output

`stages/02_knowledge.json` — schema: `schemas/knowledge.schema.json`

## Procedure

1. Deduplicate overlapping sections
2. Build `module_candidates[]` with `name`, `summary`, optional `children[]`, `source_span`
3. Collect `kpis[]` from metrics (must match document sources)
4. Infer `relationships[]`: causal | flow | hierarchy | temporal
5. Build `timeline[]` if dates/milestones exist
6. Set `theme` string (one-line deck topic)

## Rules

- No new facts not in document JSON
- Merge synonyms (e.g. 浙大二院 / 附属第二医院)
