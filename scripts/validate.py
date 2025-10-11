#!/usr/bin/env python3
import sys, json, pathlib
import yaml
from jsonschema import validate, ValidationError

ROOT = pathlib.Path(__file__).resolve().parents[1]
schemas = {
    "threat": json.loads((ROOT / "schemas" / "threat.schema.json").read_text()),
}

def validate_file(path: pathlib.Path, schema):
    data = yaml.safe_load(path.read_text())
    items = data.get("threats") or data.get("privacy_threats") or []
    ok = True
    for item in items:
        try:
            validate(instance=item, schema=schema)
        except ValidationError as e:
            print(f"[FAIL] {path} -> {item.get('id','<no id>')}: {e.message}")
            ok = False
    return ok

def main():
    ok = True
    for y in ROOT.glob("models/**/*.yml"):
        if "threats" in y.name:
            ok &= validate_file(y, schemas["threat"])
    print("\nValidation:", "PASSED" if ok else "FAILED")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
