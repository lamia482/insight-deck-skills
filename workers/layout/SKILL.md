---
name: insight-deck-layout
description: Internal worker for insight-deck. Assign layout template per page.
---

# insight-deck-layout (Step 5)

## Input

- `stages/04_story.json`
- `knowledge/layouts.md`
- `stages/00_theme.json` → `layout_preferences`

## Output

`stages/05_layout.json` — schema: `schemas/layout.schema.json`

## Procedure

1. For each page in story, assign `layout_id` from layouts.md rules
2. Define `reading_order[]` element ids per page
3. Reference `templates/<layout_id>.md` for skeleton
4. Add `notes` if mixed layouts on overview

## Rules

- overview → usually `dashboard` or `hub-spoke`
- single center product → `hub-spoke`
- tech stack → `layer-architecture`
- end-to-end flow → `pipeline`
