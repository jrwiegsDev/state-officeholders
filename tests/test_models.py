"""Tests for the rules in models.py, using small made-up state files."""

import uuid

import pytest
from pydantic import ValidationError

from state_officeholders.models import StateFile


def office(**changes):
    """A valid statewide office, with any field replaced by the arguments."""
    return {
        "slug": "comptroller",
        "title": "Comptroller",
        "category": "statewide",
        "seats": 1,
        "partisan": True,
        "selection": "contested",
        "term_years": 4,
        "holders_from": "curated",
        "sources": ["https://example.gov/comptroller"],
    } | changes


def court(**changes):
    """A court elected by district: one seat each, three in District 1."""
    court_fields = {
        "slug": "supreme-court",
        "title": "Justice of the Supreme Court",
        "category": "court",
        "districts": "supreme-court",
        "seats_by_district": {"1": 3},
        "term_years": 10,
    }
    return office(**(court_fields | changes))


def holder(**changes):
    """A valid holder of the comptroller's office."""
    return {
        "id": str(uuid.uuid4()),
        "office": "comptroller",
        "name": "A. Person",
        "party": "Democratic",
        "started_on": "2023-01-09",
        "sources": ["https://example.gov/comptroller"],
    } | changes


def state(offices, holders=()):
    return {"state": "IL", "offices": list(offices), "holders": list(holders)}


def refusal(data) -> str:
    """Return the message of the one rule the data breaks."""
    with pytest.raises(ValidationError) as caught:
        StateFile.model_validate(data)
    return str(caught.value)


def test_a_valid_file_loads():
    loaded = StateFile.model_validate(state([office()], [holder()]))

    assert loaded.offices[0].title == "Comptroller"
    assert loaded.holders[0].name == "A. Person"


def test_a_misspelled_field_is_refused():
    misspelled = office()
    misspelled["seat"] = misspelled.pop("seats")

    assert "seat" in refusal(state([misspelled]))


def test_a_link_must_use_https():
    assert "https" in refusal(state([office(sources=["http://example.gov"])]))


def test_an_unknown_category_is_refused():
    assert "category" in refusal(state([office(category="comission")]))


def test_two_offices_cannot_share_a_slug():
    assert "share a slug: comptroller" in refusal(state([office(), office()]))


def test_two_holders_cannot_share_an_id():
    same = str(uuid.uuid4())
    holders = [holder(id=same), holder(id=same, name="B. Person")]

    assert "share an id" in refusal(state([office(seats=2)], holders))


def test_a_holder_needs_an_office_in_the_file():
    assert "no office treasurer" in refusal(
        state([office()], [holder(office="treasurer")])
    )


def test_holders_of_an_open_states_office_are_not_listed_here():
    assert "comes from Open States" in refusal(
        state([office(holders_from="openstates")], [holder()])
    )


def test_a_nonpartisan_office_has_no_party_on_its_holders():
    assert "nonpartisan" in refusal(state([office(partisan=False)], [holder()]))


def test_a_district_is_given_exactly_when_the_office_has_districts():
    message = refusal(state([court()], [holder(office="supreme-court")]))

    assert "give a district" in message


def test_a_district_can_have_more_seats_than_the_rest():
    holders = [holder(office="supreme-court", district="1") for _ in range(3)]
    holders.append(holder(office="supreme-court", district="2"))

    StateFile.model_validate(state([court()], holders))


def test_no_district_holds_more_people_than_seats():
    holders = [holder(office="supreme-court", district="2") for _ in range(2)]

    assert "district 2: 2 holders for 1 seats" in refusal(state([court()], holders))


def test_seats_by_district_needs_districts():
    statewide = office(seats_by_district={"1": 3})

    assert "seats_by_district needs districts" in refusal(state([statewide]))


def test_a_retention_vote_needs_its_date():
    retained = holder(next_election_kind="retention")

    assert "needs a date" in refusal(state([office()], [retained]))
