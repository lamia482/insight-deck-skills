---
name: insight-deck-review
description: Internal worker for insight-deck. QA deck plan and prompts before handoff.
---

# insight-deck-review (Step 8)

## Input

- `stages/06_deck_plan.json`
- `stages/03_architecture.json` (module checklist)
- `pages/page_NNN/image_prompt.md`
- `stages/01_document.json` (KPI source check)

## Output

`stages/07_review.json` — schema: `schemas/review.schema.json`

## Checks

| Check | Fail condition |
|-------|----------------|
| modules_complete | primary_module missing from deck pages |
| kpi_sourced | KPI without source_span |
| one_topic_per_page | multiple unrelated themes on one page |
| compression_ok | title/body exceeds compression-rules |
| expand_rules | secondary module has own page |
| prompts_clean | image_prompt contains long verbatim quotes |

## On fail

- `status: fail`
- `issues[]` with `repair_target` worker name
- Orchestrator re-runs from repair_target only

## On pass

- `status: pass`
- Proceed to structure gate (Mode C/B) or stop (Mode A)
