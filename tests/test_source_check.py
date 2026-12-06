"""Tests for the source check, using small made-up state files and no network."""

import uuid
from datetime import date

import pytest
from pydantic import ValidationError

from state_officeholders.models import StateFile
from state_officeholders.validate import DATA_DIR, load
from tools.source_check.gaps import find_empty, find_gaps
from tools.source_check.issues import Action, plan
from tools.source_check.known import (
    KnownFinding,
    apply_known,
    known_problems,
    load_known,
)
from tools.source_check.report import issue_body

TODAY = date(2026, 12, 6)


def office(**changes):
    return {
        "slug": "treasurer",
        "title": "Treasurer",
        "category": "statewide",
        "seats": 1,
        "ballot": "party-nominated",
        "selection": "contested",
        "term_years": 4,
        "holders_from": "curated",
        "sources": ["https://example.gov/treasurer"],
    } | changes


def holder(name, began, ends=None, **changes):
    term = {"began_on": began} | ({"ends_on": ends} if ends else {})
    return {
        "id": str(uuid.uuid4()),
        "office": "treasurer",
        "name": name,
        "terms": [term],
        "sources": ["https://example.gov/treasurer"],
    } | changes


def state(offices, holders=()):
    return StateFile.model_validate(
        {"state": "IL", "offices": list(offices), "holders": list(holders)}
    )


def test_a_term_ending_with_nobody_after_is_a_gap():
    file = state([office()], [holder("A. Person", "2023-01-09", "2027-01-11")])

    (gap,) = find_gaps(file, TODAY, 45)

    assert (gap.office, gap.day, gap.leaving) == (
        "treasurer",
        date(2027, 1, 11),
        ("A. Person",),
    )


def test_a_successor_starting_that_day_closes_the_gap():
    holders = [
        holder("A. Person", "2023-01-09", "2027-01-11"),
        holder("B. Person", "2027-01-11", "2031-01-13"),
    ]

    assert find_gaps(state([office()], holders), TODAY, 45) == []


def test_a_term_ending_after_the_window_is_not_reported_yet():
    file = state([office()], [holder("A. Person", "2023-01-09", "2027-03-01")])

    assert find_gaps(file, TODAY, 45) == []


def test_one_unlabeled_seat_of_several_going_empty_is_a_gap():
    court = office(slug="supreme-court", title="Justice", category="court", seats=2)
    holders = [
        holder("A. Judge", "2021-01-01", "2027-01-01", office="supreme-court"),
        holder("B. Judge", "2025-01-01", "2031-01-01", office="supreme-court"),
    ]

    (gap,) = find_gaps(state([court], holders), TODAY, 45)

    assert (gap.serving_before, gap.serving_after) == (2, 1)


def test_offices_from_open_states_are_not_checked_here():
    governor = office(slug="governor", title="Governor", holders_from="openstates")

    assert find_gaps(state([governor]), TODAY, 45) == []
    assert find_empty(state([governor]), TODAY) == []


def test_a_curated_office_with_nobody_serving_today_is_reported():
    (empty,) = find_empty(state([office()]), TODAY)

    assert empty.office == "treasurer"


def test_a_holder_elect_alone_leaves_the_office_empty_today():
    file = state([office()], [holder("B. Person", "2027-01-04", "2031-01-06")])

    assert [item.office for item in find_empty(file, TODAY)] == ["treasurer"]


def test_the_issue_body_names_the_office_and_the_people_leaving():
    file = state([office()], [holder("A. Person", "2023-01-09", "2027-01-11")])

    body = issue_body("IL", find_gaps(file, TODAY, 45), [], TODAY, 45)

    assert "**Treasurer** (`treasurer`) on 2027-01-11: A. Person leaves" in body
    assert "data/il.yaml" in body


def test_open_issues_are_edited_new_states_created_and_clean_states_closed():
    existing = {"Source check: IL": 4, "Source check: TX": 7}
    bodies = {"IL": "still a gap", "OH": "new gap"}

    assert plan(existing, bodies) == [
        Action("edit", "Source check: IL", 4, "still a gap"),
        Action("create", "Source check: OH", body="new gap"),
        Action("close", "Source check: TX", 7),
    ]


# Known findings (tools/source_check/known.yaml)


def known(**changes):
    return KnownFinding.model_validate(
        {
            "state": "IL",
            "office": "treasurer",
            "kind": "gap",
            "until": "2027-02-01",
            "reason": "Expected.",
            "source": "https://example.gov/why",
        }
        | changes
    )


def il_gap():
    file = state([office()], [holder("A. Person", "2023-01-09", "2027-01-11")])
    return find_gaps(file, TODAY, 45)


def test_a_known_entry_mutes_its_finding_until_its_day():
    found = apply_known("IL", il_gap(), [], [known()], TODAY)

    assert (found.gaps, found.muted, found.to_remove) == ([], [known()], [])


def test_an_expired_entry_mutes_nothing_and_asks_to_be_removed():
    entry = known(until="2026-12-01")

    found = apply_known("IL", il_gap(), [], [entry], TODAY)

    assert len(found.gaps) == 1
    assert found.to_remove == [(entry, "expired on 2026-12-01: remove or renew")]


def test_an_entry_matching_no_finding_asks_to_be_removed():
    entry = known(office="comptroller")

    found = apply_known("IL", il_gap(), [], [entry], TODAY)

    assert found.to_remove == [(entry, "matches no finding now: remove it")]


def test_an_empty_entry_does_not_mute_a_gap():
    found = apply_known("IL", il_gap(), [], [known(kind="empty")], TODAY)

    assert len(found.gaps) == 1


def test_an_entry_mutes_only_its_own_state():
    found = apply_known("IL", il_gap(), [], [known(state="OH")], TODAY)

    assert len(found.gaps) == 1 and found.to_remove == []


def test_an_entry_must_give_a_reason_and_an_https_source():
    with pytest.raises(ValidationError):
        known(source="http://example.gov/why")
    with pytest.raises(ValidationError):
        known(reason="")
    with pytest.raises(ValidationError):
        known(note="a misspelled field")


def test_an_entry_must_name_a_state_and_office_that_exist():
    files = {"IL": state([office()])}

    problems = known_problems(
        [known(state="OH"), known(office="comptroller"), known(district="3")], files
    )

    assert problems == [
        "known.yaml: no state file for OH",
        "known.yaml: IL has no office comptroller",
        "known.yaml: IL treasurer is not elected by district",
    ]


def test_the_issue_body_lists_muted_findings_and_entries_to_fix():
    entry = known(until="2026-12-01")

    body = issue_body("IL", [], [], TODAY, 45, [known()], [(entry, "expired")])

    assert "## Muted as known" in body
    assert "## Entries in tools/source_check/known.yaml to fix" in body


def test_the_known_file_in_the_repo_names_real_states_and_offices():
    files = {}
    for path in DATA_DIR.glob("*.yaml"):
        state_file = load(path)
        files[state_file.state] = state_file

    assert known_problems(load_known(), files) == []
