"""Check every state file in data/ against the rules in models.py.

Usage:
    uv run python -m state_officeholders.validate
    uv run python -m state_officeholders.validate --write-schema
"""

import argparse
import json
import sys
from pathlib import Path

import yaml
from pydantic import ValidationError

from state_officeholders.models import StateFile

DATA_DIR = Path("data")
SCHEMA_PATH = Path("schema/state.schema.json")


def load(path: Path) -> StateFile:
    """Read one state file, raising an error if it is not YAML or breaks a rule."""
    # safe_load builds only plain data (text, numbers, dates, lists and
    # mappings) and never runs code named in the file.
    with path.open(encoding="utf-8") as file:
        data = yaml.safe_load(file)
    return StateFile.model_validate(data)


def problems(path: Path) -> list[str]:
    """Return each rule the file breaks as 'file: field: reason'; empty if none."""
    try:
        state_file = load(path)
    except yaml.YAMLError as error:
        return [f"{path}: not valid YAML: {error}"]
    except ValidationError as error:
        found = []
        for item in error.errors():
            where = ".".join(str(part) for part in item["loc"]) or "whole file"
            found.append(f"{path}: {where}: {item['msg']}")
        return found

    expected = f"{state_file.state.lower()}.yaml"
    if path.name != expected:
        return [f"{path}: a file for {state_file.state} must be named {expected}"]
    return []


def schema_text() -> str:
    """Return the JSON Schema of a state file, generated from the models."""
    return json.dumps(StateFile.model_json_schema(), indent=2) + "\n"


def schema_problems() -> list[str]:
    """Return a problem if the published schema no longer matches the models."""
    if not SCHEMA_PATH.exists() or SCHEMA_PATH.read_text() != schema_text():
        return [f"{SCHEMA_PATH}: out of date; run with --write-schema"]
    return []


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--write-schema",
        action="store_true",
        help=f"write {SCHEMA_PATH} from the models instead of checking",
    )
    args = parser.parse_args()

    if args.write_schema:
        SCHEMA_PATH.parent.mkdir(exist_ok=True)
        SCHEMA_PATH.write_text(schema_text())
        print(f"wrote {SCHEMA_PATH}")
        return

    files = sorted(DATA_DIR.glob("*.yaml"))
    found = [line for path in files for line in problems(path)]
    found += schema_problems()
    for line in found:
        print(line)
    if found:
        sys.exit(f"{len(found)} problems found in {len(files)} state files")
    print(f"{len(files)} state files checked, no problems")


if __name__ == "__main__":
    main()
