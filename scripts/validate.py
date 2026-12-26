#!/usr/bin/env python3
"""Validate all community Setvar dictionary files under dictionaries/."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DICT_DIR = ROOT / "dictionaries"
LANGUAGES = ("zh", "en", "de")

ALLOWED_FIELDS = {"label", "description", "category", "side", "options"}
ALLOWED_CATEGORIES = {
    "engine",
    "gearbox",
    "transmission",
    "fuel",
    "parts",
    "引擎",
    "变速箱",
    "燃料",
    "配件",
}
ALLOWED_SIDES = {"exterior", "interior", "外观", "内饰"}
MAX_FILE_BYTES = 512 * 1024
MAX_VARS_PER_FILE = 1000
SAFE_VAR_RE = re.compile(r"^[^\r\n\0,=]{1,120}$")
NUMERIC_OPT_RE = re.compile(r"^[+-]?\d+(?:\.\d+)?$")


def validate_file(path: pathlib.Path) -> list[str]:
    errors: list[str] = []
    rel = path.relative_to(ROOT).as_posix()
    raw = path.read_bytes()
    if len(raw) > MAX_FILE_BYTES:
        return [f"{rel}: file exceeds {MAX_FILE_BYTES} bytes"]
    try:
        data = json.loads(raw.decode("utf-8"))
    except Exception as exc:
        return [f"{rel}: invalid UTF-8 JSON ({exc})"]

    if not isinstance(data, dict):
        return [f"{rel}: top-level JSON must be an object"]
    if len(data) > MAX_VARS_PER_FILE:
        errors.append(f"{rel}: too many variables ({len(data)} > {MAX_VARS_PER_FILE})")

    seen_ci: dict[str, str] = {}
    for var_name, entry in data.items():
        if not isinstance(var_name, str) or not SAFE_VAR_RE.match(var_name):
            errors.append(f"{rel}: invalid variable name {var_name!r}")
            continue
        low = var_name.lower()
        if low in seen_ci:
            errors.append(f"{rel}: duplicate variable (case-insensitive): {seen_ci[low]} vs {var_name}")
        seen_ci[low] = var_name

        if not isinstance(entry, dict):
            errors.append(f"{rel}[{var_name}]: entry must be an object")
            continue
        unknown = set(entry.keys()) - ALLOWED_FIELDS
        if unknown:
            errors.append(f"{rel}[{var_name}]: unknown fields {sorted(unknown)}")
        has_content = False

        if "label" in entry:
            val = entry["label"]
            if not isinstance(val, str) or len(val.strip()) > 80:
                errors.append(f"{rel}[{var_name}].label: must be string <= 80 chars")
            elif val.strip():
                has_content = True

        if "description" in entry:
            val = entry["description"]
            if not isinstance(val, str) or len(val.strip()) > 240:
                errors.append(f"{rel}[{var_name}].description: must be string <= 240 chars")
            elif val.strip():
                has_content = True

        if "category" in entry:
            val = entry["category"]
            if not isinstance(val, str) or val.strip().lower() not in ALLOWED_CATEGORIES:
                errors.append(f"{rel}[{var_name}].category: invalid value {val!r}")
            else:
                has_content = True

        if "side" in entry:
            val = entry["side"]
            if not isinstance(val, str) or val.strip().lower() not in ALLOWED_SIDES:
                errors.append(f"{rel}[{var_name}].side: invalid value {val!r}")
            else:
                has_content = True

        if "options" in entry:
            opts = entry["options"]
            if not isinstance(opts, dict):
                errors.append(f"{rel}[{var_name}].options: must be an object")
            else:
                if opts:
                    has_content = True
                for ok, ov in opts.items():
                    if not isinstance(ok, str) or not NUMERIC_OPT_RE.match(ok.strip()):
                        errors.append(f"{rel}[{var_name}].options: non-numeric key {ok!r}")
                    if not isinstance(ov, str) or not ov.strip() or len(ov.strip()) > 80:
                        errors.append(f"{rel}[{var_name}].options[{ok!r}]: must be non-empty string <= 80 chars")

        if not has_content:
            errors.append(f"{rel}[{var_name}]: empty entry has no label/description/category/side/options")

    return errors


def main() -> int:
    errors: list[str] = []
    files: list[pathlib.Path] = []
    for lang in LANGUAGES:
        folder = DICT_DIR / lang
        global_file = folder / "global.json"
        if global_file.is_file():
            files.append(global_file)
        else:
            errors.append(f"dictionaries/{lang}/global.json is missing")

        vehicles = folder / "vehicles"
        if not vehicles.is_dir():
            continue
        for p in sorted(vehicles.iterdir()):
            if not p.is_file() or p.suffix.lower() != ".json":
                errors.append(f"Unexpected non-json item in {vehicles}: {p.name}")
                continue
            if ".." in p.name or any(c in p.name for c in '<>:"/\\|?*'):
                errors.append(f"Unsafe filename: {p.name}")
                continue
            files.append(p)

    total_vars = 0
    for f in files:
        errs = validate_file(f)
        errors.extend(errs)
        if not errs:
            total_vars += len(json.loads(f.read_text(encoding="utf-8")))

    if errors:
        print("Validation FAILED:")
        for e in errors:
            print("  -", e)
        return 1

    print(f"Validation OK: {len(files)} file(s), {total_vars} variable entries.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
