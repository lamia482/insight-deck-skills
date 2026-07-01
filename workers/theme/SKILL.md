---
name: insight-deck-theme
description: Internal worker for insight-deck. Select industry theme and gpt-image2-ppt style.
---

# insight-deck-theme (Step 0)

## Input

- User preference or material keywords
- Optional: `runs/<id>/input/*` skim

## Output

`stages/00_theme.json` — schema: `schemas/theme.schema.json`

## Procedure

1. Infer theme: `consulting` | `medical` | `government` | `research`
2. Load `knowledge/themes.md` for `gpt_image_style` and layout preferences
3. Load `knowledge/colors.md` for color tokens
4. Write JSON; do not run later workers

## Rules

- Medical keywords (医院, 临床, HIS, 病历) → `medical` unless user overrides
- Default → `consulting`
