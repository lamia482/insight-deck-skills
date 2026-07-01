---
name: insight-deck-visual
description: Internal worker for insight-deck. Generate image prompts and slide_spec per page.
---

# insight-deck-visual (Step 7)

## Input

- `stages/06_deck_plan.json`
- `stages/00_theme.json`
- `knowledge/colors.md`, `knowledge/icons.md`

## Output

Per page in `pages/page_NNN/`:

- `page_spec.json` — page metadata + layout
- `image_prompt.md` — visual prompt for image model
- `slide_spec` elements inside `page_spec.json`

## image_prompt.md template

```
Corporate infographic, minimal, flat SVG vector, white background,
16:9 presentation slide, McKinsey style, corporate blue,
large whitespace, consistent outline icons, high readability,
no photorealistic, no watermark, no decorative background.

Layout: <layout_id>
Page role: <semantic_type>
Title: <compressed title>
Elements: <bullet list of visual blocks only — NO raw meeting text>
```

## slide_spec

Minimum elements: `title`, `subtitle` or `card_1..N`, optional `metric_1`.

## Rules

- **Never paste source document text** into prompts
- Use semantic labels + compressed keywords only
- Icons from `knowledge/icons.md`
