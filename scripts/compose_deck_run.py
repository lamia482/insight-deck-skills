#!/usr/bin/env python3
"""Compose insight-deck run: validate review, adapter, handoff to gpt-image2-ppt."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def find_gpt_image2_ppt_root() -> Path | None:
  env = os.environ.get("GPT_IMAGE2_PPT_ROOT")
  if env:
    p = Path(env)
    if p.is_dir():
      return p
  here = Path(__file__).resolve().parent.parent
  sibling = here.parent / "gpt-image2-ppt-skills"
  if sibling.is_dir():
    return sibling
  return None


def main() -> None:
  parser = argparse.ArgumentParser(description="Compose deck via gpt-image2-ppt")
  parser.add_argument("run_dir", help="Path to runs/<id>/")
  parser.add_argument("--slides", default="", help="Comma slide numbers (e.g. 1 or 1,3); empty = all")
  parser.add_argument("--skip-generate", action="store_true", help="Only run adapter")
  parser.add_argument("--style", help="Override gpt-image2-ppt style id")
  args = parser.parse_args()

  run_dir = Path(args.run_dir)
  review_path = run_dir / "stages" / "07_review.json"
  if review_path.exists():
    review = json.loads(review_path.read_text(encoding="utf-8"))
    if review.get("status") != "pass":
      print("[FAIL] review not pass; fix issues first", file=sys.stderr)
      sys.exit(1)

  theme_path = run_dir / "stages" / "00_theme.json"
  style = args.style or "data-science-consulting"
  if theme_path.exists():
    theme = json.loads(theme_path.read_text(encoding="utf-8"))
    style = theme.get("gpt_image_style", style)

  deck_plan = run_dir / "stages" / "06_deck_plan.json"
  slides_md = run_dir / "slides_plan.md"
  slides_json = run_dir / "slides_plan.json"

  adapter = Path(__file__).resolve().parent / "md_to_slides_plan.py"
  if deck_plan.exists() and not slides_md.exists():
    subprocess.check_call([
      sys.executable, str(adapter),
      "--from-deck-plan", str(deck_plan),
      "-o", str(slides_md),
      "--run-dir", str(run_dir),
      "--theme-style", style,
    ])
  elif slides_md.exists():
    subprocess.check_call([
      sys.executable, str(adapter),
      str(slides_md),
      "-o", str(slides_json),
      "--run-dir", str(run_dir),
    ])
  else:
    print("[FAIL] need 06_deck_plan.json or slides_plan.md", file=sys.stderr)
    sys.exit(1)

  if args.skip_generate:
    print("[OK] adapter only")
    return

  gpt_root = find_gpt_image2_ppt_root()
  if gpt_root is None:
    print("[FAIL] gpt-image2-ppt-skills not found; set GPT_IMAGE2_PPT_ROOT", file=sys.stderr)
    sys.exit(1)

  gen = gpt_root / "scripts" / "generate_ppt.py"
  style_file = gpt_root / "styles" / f"{style}.md"
  if not style_file.exists():
    print(f"[warn] style {style_file} missing; using data-science-consulting", file=sys.stderr)
    style_file = gpt_root / "styles" / "data-science-consulting.md"

  cmd = [
    sys.executable, str(gen),
    "--plan", str(slides_json),
    "--style", str(style_file),
  ]
  if args.slides:
    cmd.extend(["--slides", args.slides])

  print("[run]", " ".join(cmd))
  subprocess.check_call(cmd, cwd=str(run_dir))

  manifest_path = run_dir / "run_manifest.json"
  if manifest_path.exists():
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["status"] = "composed"
    manifest["gpt_image_style"] = style
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

  print(f"[OK] compose done for {run_dir}")


if __name__ == "__main__":
  main()
