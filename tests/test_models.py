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


def house(**changes):
    """A state house elected by district, its holders from Open States."""
    house_fields = {
        "slug": "state-house",
        "title": "State Representative",
        "category": "legislature",
        "districts": "lower",
        "holders_from": "openstates",
        "term_years": 2,
    }
    return office(**(house_fields | changes))


def with_names(district_names, offices=None):
    """A state file with a house and the given district names."""
    data = state(offices if offices is not None else [house()])
    data["district_names"] = district_names
    return data


def test_district_names_say_which_map_districts_a_name_stands_for():
    names = {
        "lower": [
            {"name": "First Essex", "codes": ["D01"]},
            # A floterial district sits over several base districts.
            {"name": "Belknap 7", "codes": ["001", "002"]},
            {"name": "10A", "codes": ["010"], "seat": "Seat A"},
        ]
    }

    loaded = StateFile.model_validate(with_names(names))

    essex, floterial, seat_a = loaded.district_names["lower"]
    assert essex.codes == ["D01"]
    assert floterial.codes == ["001", "002"]
    assert seat_a.seat == "Seat A"


def test_a_file_needs_no_district_names():
    assert StateFile.model_validate(state([house()])).district_names == {}


def test_district_names_need_an_office_elected_from_that_map():
    names = {"upper": [{"name": "First Essex", "codes": ["D01"]}]}

    assert "no office here is elected from upper" in refusal(with_names(names))


def test_a_name_is_listed_once_per_map():
    names = {
        "lower": [
            {"name": "First Essex", "codes": ["D01"]},
            {"name": "First Essex", "codes": ["D02"]},
        ]
    }

    assert "lower lists First Essex more than once" in refusal(with_names(names))


def test_a_seat_with_no_district_says_why():
    names = {"lower": [{"name": "Passamaquoddy Tribe", "codes": []}]}

    assert "Passamaquoddy Tribe: no district, so give a note" in refusal(
        with_names(names)
    )


def test_a_seat_with_no_district_and_a_note_loads():
    note = "A nonvoting tribal seat, not elected from a district on the map."
    names = {"lower": [{"name": "Passamaquoddy Tribe", "codes": [], "note": note}]}

    loaded = StateFile.model_validate(with_names(names))

    assert loaded.district_names["lower"][0].note == note


def test_a_name_lists_each_code_once():
    names = {"lower": [{"name": "Belknap 7", "codes": ["001", "001"]}]}

    assert "Belknap 7 lists a code more than once" in refusal(with_names(names))
