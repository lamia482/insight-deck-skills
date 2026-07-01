---
name: insight-deck-document
description: Internal worker for insight-deck. Parse raw input into document JSON.
---

# insight-deck-document (Step 1)

## Input

`runs/<id>/input/*` — PDF, Word, MD, TXT, or pasted text in `input/source.md`

## Output

`stages/01_document.json` — schema: `schemas/document.schema.json`

## Procedure

1. Read all input files; merge into one structure
2. Extract `title`, `sections[]` with `heading`, `body`, `source_span`
3. Extract `metrics[]` with `label`, `value`, `source_span` (quote or section ref)
4. Set `source_type`: pdf | word | markdown | txt | web | paste
5. Preserve tables in `tables[]` if present

## Rules

- Do not summarize away numbers
- Every metric needs `source_span`
- Phase 2: prefer `scripts/prepare_deck_run.py` for file normalization
