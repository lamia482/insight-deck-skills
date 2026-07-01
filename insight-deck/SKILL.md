---
name: insight-deck
description: >-
  Transforms meeting notes, Word/PDF/Markdown, or pasted text into consulting-style
  infographic decks. Runs a 9-step internal pipeline (theme→document→knowledge→
  architecture→story→layout→expand→visual→review), default Mode C full_deck with
  gpt-image2-ppt handoff. Use for 信息图, 结构图, 会议材料做PPT, 模块分页,
  McKinsey dashboard, 咨询风汇报—not academic paper slides (use nature-paper2ppt).
---

# insight-deck

Orchestrator for document → structured deck → image prompts → `.pptx` (via gpt-image2-ppt).

**Repo root**: resolve paths relative to this skill's parent directory (`insight-deck-skills/`).

## Hard constraints

1. **Orchestrate only** — do not substitute for worker logic; read each worker's `SKILL.md` under `workers/`.
2. **JSON file handoff** — stages pass data via `runs/<id>/stages/*.json` only; no oral structured transfer.
3. **Completion = files on disk** — never mark a step done without the expected artifact.
4. **Workers are internal** — only `insight-deck` is installed; load workers from `../workers/<name>/SKILL.md`.

## Delivery modes

| Mode | Flag | Stops after |
|------|------|-------------|
| C (default) | `full_deck` | `final/deck.pptx` via gpt-image2-ppt |
| B | `prompt_pack` | `slides_plan.md` + `image_prompt.md` |
| A | `structure_only` | `06_deck_plan.json` + Mermaid overview |

Parse user intent or `--mode`; default `full_deck`.

## Visible progress checklist

Keep one active step; advance only when artifacts exist:

1. **Prepare run** — `runs/<timestamp>_<slug>/input/`, `run_manifest.json`
2. **Pipeline workers** — `00_theme` … `07_review`
3. **Structure gate** — show Mermaid + `06_deck_plan.json`; **wait for user OK** (Mode C/B)
4. **Adapter** — `slides_plan.md` → `slides_plan.json` (see `knowledge/gpt-image2-ppt-adapter.md`)
5. **Cover gate** — gpt-image2-ppt `--slides 1`; **wait for user OK** (Mode C only)
6. **Full render** — gpt-image2-ppt full run → `final/`

Mode A stops after step 2 (no adapter/render).

## Run directory

```
runs/<timestamp>_<slug>/
├── run_manifest.json
├── input/
├── stages/00_theme.json … 07_review.json
├── pages/page_NNN/{page_spec.json,image_prompt.md}
├── overview.md
├── slides_plan.md
├── slides_plan.json
└── final/{deck.pptx,validation.json}
```

## Pipeline order

Read [manifest.yaml](../manifest.yaml) for paths. Execute in order:

| Step | Worker | Output |
|------|--------|--------|
| 0 | theme | `stages/00_theme.json` |
| 1 | document | `stages/01_document.json` |
| 2 | knowledge | `stages/02_knowledge.json` |
| 3 | architecture | `stages/03_architecture.json` |
| 4 | story | `stages/04_story.json` |
| 5 | layout | `stages/05_layout.json` |
| 6 | expand | `stages/06_deck_plan.json` |
| 7 | visual | `pages/page_NNN/*` |
| 8 | review | `stages/07_review.json` |

After each worker: validate against `schemas/<stage>.schema.json` if available.

## Incremental optimization

When user says "optimize page 3" or "fix module X":

1. Open existing `runs/<id>/run_manifest.json`
2. Apply edit to the relevant stage JSON
3. Re-run workers **downstream only** (see plan table in README)
4. Re-run adapter + gates as needed

Do **not** re-parse document unless user provides new source material.

## Mode C handoff (gpt-image2-ppt)

After review pass and structure gate:

1. Build `slides_plan.md` per `knowledge/gpt-image2-ppt-adapter.md`
2. `python3 <repo>/scripts/md_to_slides_plan.py runs/<id>/slides_plan.md -o runs/<id>/slides_plan.json`
3. Read gpt-image2-ppt skill (`gpt-image2-ppt-skills/SKILL.md`)
4. Style from `00_theme.json` → `gpt_image_style`
5. Cover: `python3 .../generate_ppt.py --plan slides_plan.json --style styles/<style>.md --slides 1`
6. User confirms → full generate → copy to `final/`

## Structure gate output

Write `overview.md` with Mermaid flowchart of primary modules + page list table.

## Failure handling

If `07_review.json` → `status: fail`, read `repair_target`, re-run from that worker only.

## References (load on demand)

- `../knowledge/compression-rules.md`
- `../knowledge/layouts.md`
- `../knowledge/gpt-image2-ppt-adapter.md`
- `../manifest.yaml`
