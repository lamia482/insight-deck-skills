#!/usr/bin/env python3
"""Validate a stage JSON file against insight-deck schemas."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

STAGE_FILES = {
  "00": ("theme", "theme.schema.json"),
  "01": ("document", "document.schema.json"),
  "02": ("knowledge", "knowledge.schema.json"),
  "03": ("architecture", "architecture.schema.json"),
  "04": ("story", "story.schema.json"),
  "05": ("layout", "layout.schema.json"),
  "06": ("deck_plan", "deck_plan.schema.json"),
  "07": ("review", "review.schema.json"),
}


def basic_validate(stage: str, data: dict) -> list[str]:
  errors: list[str] = []
  if stage == "06" and "pages" in data:
    for i, page in enumerate(data["pages"]):
      title = page.get("title", "")
      if len(title) > 24:
        errors.append(f"pages[{i}].title too long ({len(title)} chars)")
  if stage == "07" and data.get("status") not in ("pass", "fail"):
    errors.append("review.status must be pass or fail")
  return errors


def main() -> None:
  parser = argparse.ArgumentParser(description="Validate insight-deck stage JSON")
  parser.add_argument("run_dir", help="Path to runs/<id>/")
  parser.add_argument("--stage", required=True, choices=list(STAGE_FILES.keys()))
  parser.add_argument("--schemas-dir", help="Path to schemas/ (auto-detect from repo)")
  args = parser.parse_args()

  run_dir = Path(args.run_dir)
  name, schema_file = STAGE_FILES[args.stage]
  stage_path = run_dir / "stages" / f"{args.stage}_{name}.json"
  if not stage_path.exists():
    print(f"Error: {stage_path} not found", file=sys.stderr)
    sys.exit(1)

  data = json.loads(stage_path.read_text(encoding="utf-8"))
  errors = basic_validate(args.stage, data)

  schemas_dir = Path(args.schemas_dir) if args.schemas_dir else Path(__file__).resolve().parent.parent / "schemas"
  schema_path = schemas_dir / schema_file
  if schema_path.exists():
    try:
      import jsonschema
      schema = json.loads(schema_path.read_text(encoding="utf-8"))
      jsonschema.validate(instance=data, schema=schema)
    except ImportError:
      print("[warn] jsonschema not installed; basic validation only", file=sys.stderr)
    except jsonschema.ValidationError as e:
      errors.append(str(e.message))

  if errors:
    for err in errors:
      print(f"[FAIL] {err}", file=sys.stderr)
    sys.exit(1)

  print(f"[OK] {stage_path}")
  manifest_path = run_dir / "run_manifest.json"
  if manifest_path.exists():
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    completed = set(manifest.get("completed_stages", []))
    completed.add(args.stage)
    manifest["completed_stages"] = sorted(completed)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

  return None


if __name__ == "__main__":
  main()
