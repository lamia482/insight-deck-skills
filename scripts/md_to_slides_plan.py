#!/usr/bin/env python3
"""Convert insight-deck slides_plan.md to gpt-image2-ppt slides_plan.json.

Merges per-page slide_spec from pages/page_NNN/page_spec.json when present.
Falls back to gpt-image2-ppt's md_to_plan if on PYTHONPATH.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SEMANTIC_TO_GPT = {
  "cover": "cover",
  "toc": "content",
  "overview": "content",
  "module": "content",
  "summary": "content",
  "qa": "content",
}

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
HEADING_RE = re.compile(
  r"^##\s+"
  r"(?:(?P<num>\d+)\s*[.)]\s*)?"
  r"(?:\[(?P<directive>[^\]]*)\]\s*)?"
  r"(?P<title>.*?)\s*$"
)
VALID_PAGE_TYPES = {"cover", "content", "data"}


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
  m = FRONTMATTER_RE.match(text)
  if not m:
    return {}, text
  fm: dict[str, Any] = {}
  for line in m.group(1).splitlines():
    line = line.strip()
    if not line or ":" not in line:
      continue
    key, _, value = line.partition(":")
    fm[key.strip()] = value.strip().strip('"').strip("'")
  return fm, text[m.end():]


def parse_directive(directive: str) -> tuple[str, str | None]:
  page_type = "content"
  layout_id = None
  if not directive:
    return page_type, layout_id
  for part in [p.strip() for p in directive.split(",") if p.strip()]:
    if "=" in part:
      k, _, v = part.partition("=")
      if k.strip().lower() == "layout":
        layout_id = v.strip() or None
    elif part.lower() in VALID_PAGE_TYPES:
      page_type = part.lower()
    else:
      layout_id = part
  return page_type, layout_id


def parse_slides(body: str) -> list[dict[str, Any]]:
  lines = body.splitlines()
  slides: list[dict[str, Any]] = []
  current: dict[str, Any] | None = None
  buffer: list[str] = []

  def flush() -> None:
    nonlocal current, buffer
    if current is None:
      return
    body_lines = buffer[:]
    while body_lines and not body_lines[0].strip():
      body_lines.pop(0)
    while body_lines and not body_lines[-1].strip():
      body_lines.pop()
    title_line = current.pop("_title_line", "").strip()
    body_text = "\n".join(body_lines).rstrip()
    if title_line and body_text:
      current["content"] = f"{title_line}\n\n{body_text}"
    elif title_line:
      current["content"] = title_line
    else:
      current["content"] = body_text
    slides.append(current)
    current = None
    buffer = []

  for raw in lines:
    if raw.startswith("## "):
      flush()
      m = HEADING_RE.match(raw)
      if not m:
        title, num, directive = raw[3:].strip(), None, ""
      else:
        title = m.group("title") or ""
        num = m.group("num")
        directive = m.group("directive") or ""
      page_type, layout_id = parse_directive(directive)
      current = {
        "slide_number": int(num) if num else len(slides) + 1,
        "page_type": page_type,
        "_title_line": title,
      }
      if layout_id:
        current["layout_id"] = layout_id
      buffer = []
    elif current is not None:
      buffer.append(raw)
  flush()

  seen: set[int] = set()
  for i, s in enumerate(slides, start=1):
    n = s.get("slide_number")
    if n in seen or n is None:
      n = i
    seen.add(n)
    s["slide_number"] = n
  return slides


def merge_slide_specs(run_dir: Path | None, slides: list[dict[str, Any]]) -> None:
  if run_dir is None:
    return
  pages_dir = run_dir / "pages"
  if not pages_dir.is_dir():
    return
  for slide in slides:
    n = slide["slide_number"]
    spec_path = pages_dir / f"page_{n:03d}" / "page_spec.json"
    if not spec_path.exists():
      continue
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    if "slide_spec" in spec:
      slide["slide_spec"] = spec["slide_spec"]
    elif "layout" in spec or "elements" in spec:
      slide["slide_spec"] = spec


def md_to_plan(md_text: str, run_dir: Path | None = None) -> dict[str, Any]:
  fm, body = parse_frontmatter(md_text)
  slides = parse_slides(body)
  merge_slide_specs(run_dir, slides)
  plan: dict[str, Any] = {
    "title": fm.get("title", "Untitled Presentation"),
    "total_slides": len(slides),
    "slides": slides,
  }
  for k, v in fm.items():
    if k not in plan and k != "title":
      plan[k] = v
  return plan


def deck_plan_to_slides_md(deck_plan_path: Path, theme_style: str = "") -> str:
  """Generate slides_plan.md from 06_deck_plan.json (adapter helper)."""
  deck = json.loads(deck_plan_path.read_text(encoding="utf-8"))
  lines = ["---", f"title: {deck.get('title', 'Untitled')}"]
  if theme_style:
    lines.append(f"gpt_image_style: {theme_style}")
  lines.extend(["---", ""])

  for i, page in enumerate(deck.get("pages", []), start=1):
    sem = page.get("semantic_type", "module")
    gpt_type = SEMANTIC_TO_GPT.get(sem, "content")
    if sem == "module" and sum(1 for b in page.get("content_blocks", []) if b.get("emphasis")) >= 2:
      gpt_type = "data"
    title = page.get("title", f"Slide {i}")
    layout = page.get("layout_id", "")
    directive = f"[{gpt_type}"
    if layout:
      directive += f", layout={layout}"
    directive += "]"
    lines.append(f"## {i}. {directive} {title}")
    lines.append("")
    for block in page.get("content_blocks", []):
      lines.append(block.get("text", ""))
    lines.append("")
  return "\n".join(lines).rstrip() + "\n"


def main() -> None:
  parser = argparse.ArgumentParser(description="insight-deck slides_plan adapter")
  parser.add_argument("input", nargs="?", help="slides_plan.md path")
  parser.add_argument("-o", "--output", help="Output JSON path")
  parser.add_argument("--from-deck-plan", help="Generate MD from 06_deck_plan.json")
  parser.add_argument("--run-dir", help="Run dir for page_spec merge")
  parser.add_argument("--theme-style", default="", help="gpt_image_style for frontmatter")
  args = parser.parse_args()

  run_dir = Path(args.run_dir) if args.run_dir else None

  if args.from_deck_plan:
    deck_path = Path(args.from_deck_plan)
    md_text = deck_plan_to_slides_md(deck_path, args.theme_style)
    out_md = Path(args.output) if args.output else deck_path.parent.parent / "slides_plan.md"
    out_md.write_text(md_text, encoding="utf-8")
    print(f"[OK] {deck_path} -> {out_md}")
    if run_dir:
      plan = md_to_plan(md_text, run_dir)
      json_path = run_dir / "slides_plan.json"
      json_path.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
      print(f"[OK] {json_path} ({plan['total_slides']} slides)")
    return

  if not args.input:
    parser.error("input or --from-deck-plan required")

  src = Path(args.input)
  if not src.exists():
    print(f"Error: {src} not found", file=sys.stderr)
    sys.exit(1)

  if run_dir is None and src.parent.name != "input":
    candidate = src.parent
    if (candidate / "run_manifest.json").exists():
      run_dir = candidate

  dst = Path(args.output) if args.output else src.with_suffix(".json")
  plan = md_to_plan(src.read_text(encoding="utf-8"), run_dir)
  dst.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
  print(f"[OK] {src} -> {dst} ({plan['total_slides']} slides)")


if __name__ == "__main__":
  main()
