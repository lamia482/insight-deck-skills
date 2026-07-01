#!/usr/bin/env python3
"""Create a new insight-deck run directory."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path


def main() -> None:
  parser = argparse.ArgumentParser(description="Prepare insight-deck run directory")
  parser.add_argument("input", help="Source file or directory to copy into input/")
  parser.add_argument("--slug", default="deck", help="Run slug suffix")
  parser.add_argument("--mode", default="full_deck",
                      choices=["structure_only", "prompt_pack", "full_deck"])
  parser.add_argument("--theme", default="consulting",
                      choices=["consulting", "medical", "government", "research"])
  parser.add_argument("--runs-root", default="runs", help="Runs root relative to cwd")
  args = parser.parse_args()

  src = Path(args.input)
  if not src.exists():
    print(f"Error: {src} not found", file=sys.stderr)
    sys.exit(1)

  ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
  run_dir = Path(args.runs_root) / f"{ts}_{args.slug}"
  input_dir = run_dir / "input"
  stages_dir = run_dir / "stages"
  pages_dir = run_dir / "pages"
  final_dir = run_dir / "final"

  for d in (input_dir, stages_dir, pages_dir, final_dir):
    d.mkdir(parents=True, exist_ok=True)

  if src.is_dir():
    for p in src.iterdir():
      if p.is_file():
        shutil.copy2(p, input_dir / p.name)
  else:
    shutil.copy2(src, input_dir / src.name)

  manifest = {
    "run_id": run_dir.name,
    "created_at": datetime.now(timezone.utc).isoformat(),
    "delivery_mode": args.mode,
    "theme_hint": args.theme,
    "status": "prepared",
    "completed_stages": [],
  }
  (run_dir / "run_manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
  )
  print(f"[OK] {run_dir}")
  print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
  main()
