#!/usr/bin/env python3
"""Build three standalone locale files and the legacy Chinese download."""
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DICT_DIR = ROOT / "dictionaries"
DESCRIPTIONS = {
    "zh": "Setvar Studio 简体中文车辆词典",
    "en": "Setvar Studio English vehicle dictionary",
    "de": "Deutsches Fahrzeugwörterbuch für Setvar Studio",
}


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


def build(lang: str) -> str:
    folder = DICT_DIR / lang
    vehicles_dir = folder / "vehicles"
    global_data = json.loads((folder / "global.json").read_text(encoding="utf-8"))
    vehicles = {}
    if vehicles_dir.is_dir():
        for p in sorted(vehicles_dir.glob("*.json"), key=lambda x: x.stem.lower()):
            vehicles[p.stem] = sort_entries(json.loads(p.read_text(encoding="utf-8")))
    merged = {
        "version": 1,
        "description": DESCRIPTIONS[lang] + " · https://github.com/aolie454-png/Setvar-Dictionaries",
        "global": sort_entries(global_data),
        "vehicles": vehicles,
    }
    return json.dumps(merged, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Exit non-zero if any generated dictionary is out of date")
    args = parser.parse_args()

    outputs = {f"setvar-dictionary.{lang}.json": build(lang) for lang in DESCRIPTIONS}
    outputs["setvar-dictionary.json"] = outputs["setvar-dictionary.zh.json"]
    for name, rendered in outputs.items():
        out = ROOT / "dist" / name
        if args.check:
            if not out.is_file() or out.read_text(encoding="utf-8") != rendered:
                print(f"{name} is out of date. Run python scripts/merge.py")
                return 1
            print(f"{name} is up to date.")
        else:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(rendered, encoding="utf-8", newline="\n")
            print(f"Wrote {name} ({len(rendered)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
