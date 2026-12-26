#!/usr/bin/env python3
"""Merge dictionaries/global.json and dictionaries/vehicles/*.json into dist/setvar-dictionary.json."""
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DICT_DIR = ROOT / "dictionaries"
VEHICLES_DIR = DICT_DIR / "vehicles"
OUT_FILE = ROOT / "dist" / "setvar-dictionary.json"

DESCRIPTION = (
    "Community Setvar dictionary for openOMSI Setvar Studio "
    "(https://github.com/aolie454-png/openOMSI-Setvar-Dictionaries). "
    "Place at %USERPROFILE%\\.openomsi\\setvar-dictionary.json."
)


def sort_entries(raw: dict) -> dict:
    out = {}
    for key in sorted(raw.keys(), key=lambda s: s.lower()):
        entry = {}
        src = raw[key]
        for field in ("label", "description", "category", "side"):
            if field in src and isinstance(src[field], str) and src[field].strip():
                entry[field] = src[field].strip()
        if "options" in src and isinstance(src["options"], dict) and src["options"]:
            entry["options"] = {
                k.strip(): v.strip()
                for k, v in sorted(src["options"].items(), key=lambda kv: float(kv[0]))
                if v.strip()
            }
        out[key] = entry
    return out


def build() -> str:
    global_data = json.loads((DICT_DIR / "global.json").read_text(encoding="utf-8"))
    vehicles = {}
    if VEHICLES_DIR.is_dir():
        for p in sorted(VEHICLES_DIR.glob("*.json"), key=lambda x: x.stem.lower()):
            vehicles[p.stem] = sort_entries(json.loads(p.read_text(encoding="utf-8")))
    merged = {
        "version": 1,
        "description": DESCRIPTION,
        "global": sort_entries(global_data),
        "vehicles": vehicles,
    }
    return json.dumps(merged, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Exit non-zero if dist/setvar-dictionary.json is out of date")
    args = parser.parse_args()

    rendered = build()
    if args.check:
        if not OUT_FILE.is_file() or OUT_FILE.read_text(encoding="utf-8") != rendered:
            print("dist/setvar-dictionary.json is out of date. Run: python scripts/merge.py")
            return 1
        print("dist/setvar-dictionary.json is up to date.")
        return 0

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(rendered, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT_FILE.relative_to(ROOT).as_posix()} ({len(rendered)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
