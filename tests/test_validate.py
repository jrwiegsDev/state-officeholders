"""Tests for the validator: the real state files, and how problems are reported."""

from pathlib import Path

import pytest

from state_officeholders import validate

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

GOOD = """\
state: IL
offices:
  - slug: comptroller
    title: Comptroller
    category: statewide
    seats: 1
    ballot: party-nominated
    selection: contested
    term_years: 4
    holders_from: curated
    sources:
      - https://example.gov/comptroller
"""


@pytest.mark.parametrize("path", sorted(DATA_DIR.glob("*.yaml")), ids=lambda p: p.name)
def test_every_state_file_follows_the_rules(path):
    assert validate.problems(path) == []


def test_a_good_file_has_no_problems(tmp_path):
    path = tmp_path / "il.yaml"
    path.write_text(GOOD)

    assert validate.problems(path) == []


def test_a_problem_names_the_file_and_the_field(tmp_path):
    path = tmp_path / "il.yaml"
    path.write_text(GOOD.replace("seats: 1", "seats: 0"))

    (found,) = validate.problems(path)

    assert found.startswith(f"{path}: offices.0.seats: ")


def test_the_file_name_must_match_the_state(tmp_path):
    path = tmp_path / "tx.yaml"
    path.write_text(GOOD)

    assert validate.problems(path) == [f"{path}: a file for IL must be named il.yaml"]


def test_a_file_that_is_not_yaml_is_reported(tmp_path):
    path = tmp_path / "il.yaml"
    path.write_text("state: IL\noffices: [unclosed\n")

    (found,) = validate.problems(path)

    assert "not valid YAML" in found


def test_an_empty_file_is_reported(tmp_path):
    path = tmp_path / "il.yaml"
    path.write_text("")

    (found,) = validate.problems(path)

    assert found.startswith(f"{path}: whole file: ")


def test_the_published_schema_matches_the_models():
    assert validate.schema_problems() == []


def test_a_stale_schema_is_reported(monkeypatch, tmp_path):
    stale = tmp_path / "state.schema.json"
    stale.write_text("{}\n")
    monkeypatch.setattr(validate, "SCHEMA_PATH", stale)

    assert validate.schema_problems() == [
        f"{stale}: out of date; run with --write-schema"
    ]
