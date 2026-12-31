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
        "ballot": "party-nominated",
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
        "terms": [{"began_on": "2023-01-09"}],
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


def test_a_holder_needs_an_office_in_the_file():
    assert "no office treasurer" in refusal(
        state([office()], [holder(office="treasurer")])
    )


def test_holders_of_an_open_states_office_are_not_listed_here():
    assert "comes from Open States" in refusal(
        state([office(holders_from="openstates")], [holder()])
    )


def test_a_nonpartisan_office_has_no_party_on_its_holders():
    assert "nonpartisan" in refusal(state([office(ballot="nonpartisan")], [holder()]))


def test_a_majority_top_two_holder_can_show_a_party():
    StateFile.model_validate(state([office(ballot="majority-top-two")], [holder()]))


def test_a_top_two_holder_can_show_a_party_preference():
    StateFile.model_validate(state([office(ballot="top-two")], [holder()]))


def test_an_unknown_ballot_is_refused():
    assert "ballot" in refusal(state([office(ballot="partisan")]))


def term(began=None, ends=None):
    """One term, with only the dates given."""
    return {
        key: value for key, value in (("began_on", began), ("ends_on", ends)) if value
    }


def test_a_holder_needs_no_dates():
    StateFile.model_validate(state([office()], [holder(terms=[])]))


def test_a_term_ends_after_it_begins():
    backwards = holder(terms=[term("2027-01-18", "2023-01-16")])

    assert "must end after it" in refusal(state([office()], [backwards]))


def test_a_re_elected_holder_lists_both_terms_on_one_row():
    both = holder(
        terms=[term("2023-01-16", "2027-01-18"), term("2027-01-18", "2031-01-20")]
    )

    loaded = StateFile.model_validate(state([office()], [both]))

    assert len(loaded.holders[0].terms) == 2


def test_terms_on_one_row_cannot_overlap():
    overlapping = holder(
        terms=[term("2023-01-16", "2027-01-18"), term("2027-01-04", "2031-01-20")]
    )

    assert "terms overlap at 2027-01-04" in refusal(state([office()], [overlapping]))


def test_only_the_first_term_may_leave_out_its_start():
    gap = holder(terms=[term("2023-01-16", "2027-01-18"), term(ends="2031-01-20")])

    assert "only the first term may leave out began_on" in refusal(
        state([office()], [gap])
    )


def test_an_appointee_s_term_begins_on_their_first_day():
    appointed = holder(
        took_office_on="2025-07-21", terms=[term("2025-07-21", "2027-01-05")]
    )

    StateFile.model_validate(state([office()], [appointed]))


def test_a_holder_took_office_by_the_first_term():
    late = holder(took_office_on="2023-02-01", terms=[term("2023-01-09")])

    assert "took_office_on is after the first term" in refusal(
        state([office()], [late])
    )


def test_a_holder_elect_can_follow_the_holder_in_one_seat():
    current = holder(terms=[term("2023-01-16", "2027-01-18")])
    elect = holder(name="B. Person", terms=[term("2027-01-18")])

    StateFile.model_validate(state([office()], [current, elect]))


def test_terms_in_one_seat_cannot_overlap():
    current = holder(terms=[term("2023-01-16", "2027-01-18")])
    early = holder(name="B. Person", terms=[term("2027-01-04")])

    assert "comptroller: 2 holders serving on 2027-01-04 for 1 seats" in refusal(
        state([office()], [current, early])
    )


def test_an_undated_holder_counts_as_serving_now():
    undated = holder(terms=[])
    dated = holder(name="B. Person")

    assert "2 holders serving on 2023-01-09 for 1 seats" in refusal(
        state([office()], [undated, dated])
    )


def test_one_person_keeps_one_id_across_offices():
    same = str(uuid.uuid4())
    now = holder(id=same, terms=[term("2023-01-10", "2027-01-12")])
    next_office = holder(
        id=same, office="treasurer", terms=[term("2027-01-12", "2031-01-14")]
    )

    StateFile.model_validate(
        state([office(), office(slug="treasurer")], [now, next_office])
    )


def test_two_people_cannot_share_an_id():
    same = str(uuid.uuid4())
    holders = [holder(id=same), holder(id=same, name="B. Person", office="treasurer")]

    assert "share an id" in refusal(
        state([office(), office(slug="treasurer")], holders)
    )


def test_one_person_has_one_row_per_office():
    same = str(uuid.uuid4())
    holders = [holder(id=same), holder(id=same)]

    assert "one row per office" in refusal(state([office(seats=2)], holders))


def test_one_person_cannot_hold_two_offices_at_once():
    same = str(uuid.uuid4())
    holders = [holder(id=same), holder(id=same, office="treasurer")]

    assert "holds two offices on 2023-01-09" in refusal(
        state([office(), office(slug="treasurer")], holders)
    )


def test_a_district_is_given_exactly_when_the_office_has_districts():
    message = refusal(state([court()], [holder(office="supreme-court")]))

    assert "give a district" in message


def test_a_district_can_have_more_seats_than_the_rest():
    holders = [holder(office="supreme-court", district="1") for _ in range(3)]
    holders.append(holder(office="supreme-court", district="2"))

    StateFile.model_validate(state([court()], holders))


def test_no_district_holds_more_people_than_seats():
    holders = [holder(office="supreme-court", district="2") for _ in range(2)]

    message = refusal(state([court()], holders))

    assert "district 2: 2 holders serving on 2023-01-09 for 1 seats" in message


def test_a_district_office_can_hold_a_statewide_seat():
    holders = [holder(office="supreme-court", district="2")]
    holders.append(holder(office="supreme-court", seat="Chief Justice"))

    StateFile.model_validate(state([court(statewide_seats=1)], holders))


def test_no_statewide_seat_holds_more_people_than_seats():
    holders = [holder(office="supreme-court") for _ in range(2)]

    message = refusal(state([court(statewide_seats=1)], holders))

    assert "statewide: 2 holders serving on 2023-01-09 for 1 seats" in message


def test_statewide_seats_needs_districts():
    statewide = office(statewide_seats=1)

    assert "statewide_seats needs districts" in refusal(state([statewide]))


def test_a_statewide_office_s_holder_gives_no_district():
    message = refusal(state([office()], [holder(district="1")]))

    assert "give a district" in message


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


OPEN_STATES_ID = "ocd-person/1fcc4f8d-90c5-4e7c-aa4c-3b58a3a87ba5"


def contact(**changes):
    """A valid contact for whoever holds the comptroller's office."""
    return {
        "office": "comptroller",
        "contact_form": "https://example.gov/contact",
        "sources": ["https://example.gov/contact"],
    } | changes


def with_contacts(contacts, offices=None, holders=()):
    data = state(offices if offices is not None else [office()], holders)
    data["contacts"] = list(contacts)
    return data


def test_an_office_contact_loads():
    loaded = StateFile.model_validate(with_contacts([contact()]))

    assert loaded.contacts[0].contact_form == "https://example.gov/contact"


def test_a_contact_gives_at_least_one_way_to_reach_the_office():
    empty = contact()
    del empty["contact_form"]

    assert "give an email, phone, website or contact_form" in refusal(
        with_contacts([empty])
    )


def test_a_contact_email_must_be_an_address():
    assert "email" in refusal(with_contacts([contact(email="not-an-address")]))


def test_a_contact_website_must_use_https():
    assert "website" in refusal(with_contacts([contact(website="http://x.gov")]))


def test_a_contact_needs_an_office_in_the_file():
    assert "no office treasurer" in refusal(
        with_contacts([contact(office="treasurer")])
    )


def test_an_open_states_person_is_named_by_their_ocd_person_id():
    person = contact(person=OPEN_STATES_ID, name="A. Member", email="a@ilga.gov")

    loaded = StateFile.model_validate(
        with_contacts([person], offices=[office(holders_from="openstates")])
    )

    assert loaded.contacts[0].person == OPEN_STATES_ID


def test_a_person_needs_a_name():
    assert "give the name of person" in refusal(
        with_contacts(
            [contact(person=OPEN_STATES_ID)], [office(holders_from="openstates")]
        )
    )


def test_a_curated_holder_is_named_by_their_id_here():
    held = holder()

    loaded = StateFile.model_validate(
        with_contacts([contact(person=held["id"], name="A. Person")], holders=[held])
    )

    assert str(loaded.contacts[0].person) == held["id"]


def test_a_holder_id_must_match_a_holder_of_that_office():
    stranger = str(uuid.uuid4())

    assert "no comptroller holder" in refusal(
        with_contacts([contact(person=stranger, name="A. Person")])
    )


def test_an_open_states_office_takes_no_holder_id():
    assert "name the person by their ocd-person id" in refusal(
        with_contacts(
            [contact(person=str(uuid.uuid4()), name="A. Person")],
            [office(holders_from="openstates")],
        )
    )


def test_a_curated_office_takes_no_open_states_id():
    assert "name the person by their holder id here" in refusal(
        with_contacts([contact(person=OPEN_STATES_ID, name="A. Person")])
    )


def test_an_office_has_one_contact_for_whoever_holds_it():
    assert "comptroller has more than one contact" in refusal(
        with_contacts([contact(), contact(phone="217-555-0100")])
    )


def test_a_person_has_one_contact_per_office():
    person = contact(person=OPEN_STATES_ID, name="A. Member")

    assert "more than one contact for A. Member" in refusal(
        with_contacts([person, person], [office(holders_from="openstates")])
    )


def test_a_person_contact_sits_beside_the_office_contact():
    person = contact(person=OPEN_STATES_ID, name="A. Member", email="a@ilga.gov")

    StateFile.model_validate(
        with_contacts([contact(), person], [office(holders_from="openstates")])
    )


def parts(district="1", counties=("17031",), **changes):
    """A district list on Illinois's supreme-court map."""
    return {
        "district": district,
        "counties": list(counties),
        "sources": ["https://example.gov/districts"],
    } | changes


def with_parts(entries, holders=()):
    data = state([court()], holders)
    data["district_parts"] = {"supreme-court": entries}
    return data


def test_a_map_lists_the_counties_each_district_is_made_of():
    holders = [holder(office="supreme-court", district="1")]
    entries = [parts(name="First Judicial District"), parts("2", ["17043", "17089"])]

    StateFile.model_validate(with_parts(entries, holders))


def test_district_parts_need_an_office_elected_from_that_map():
    data = state([office()])
    data["district_parts"] = {"supreme-court": [parts()]}

    assert "no office here is elected from supreme-court" in refusal(data)


def test_the_legislature_s_maps_take_no_district_parts():
    data = with_parts([parts()])
    data["district_parts"] = {"upper": [parts()]}

    assert "Census draws this map" in refusal(data)


def test_the_congressional_map_takes_no_district_parts():
    board = office(slug="board", category="board", districts="congressional")
    data = state([board])
    data["district_parts"] = {"congressional": [parts()]}

    assert "Census draws this map" in refusal(data)


def test_an_office_can_be_elected_by_congressional_district():
    board = office(slug="board", category="board", districts="congressional")
    seated = holder(office="board", district="3")

    StateFile.model_validate(state([board], [seated]))


def test_a_district_gives_counties_or_house_districts_not_both():
    both = parts(house_districts=["1"])

    assert "one of counties, house_districts" in refusal(with_parts([both]))


def test_a_district_cannot_mix_counties_and_senate_districts():
    both = parts(upper_districts=["001"])

    assert "one of counties, house_districts" in refusal(with_parts([both]))


def test_a_district_lists_each_part_once():
    twice = parts(counties=["17031", "17031"])

    assert "lists a part more than once" in refusal(with_parts([twice]))


def test_a_county_belongs_to_the_state():
    indiana = parts(counties=["18097"])

    assert "county 18097 is not in IL" in refusal(with_parts([indiana]))


def test_a_county_code_is_a_census_code():
    made_up = parts(counties=["17999"])

    assert "17999 is not a Census county code" in refusal(with_parts([made_up]))


def test_a_county_sits_in_one_district_at_a_time():
    entries = [parts("1", ["17031"]), parts("2", ["17031", "17043"])]

    assert "17031 is in districts 1 and 2" in refusal(with_parts(entries))


def test_a_redistricting_adds_a_dated_list():
    entries = [
        parts("1", ["17031"]),
        parts("2", ["17043"]),
        parts("1", ["17043"], takes_effect_on="2027-01-01"),
        parts("2", ["17031"], takes_effect_on="2027-01-01"),
    ]

    StateFile.model_validate(with_parts(entries))


def test_a_new_list_cannot_overlap_an_old_one_still_in_effect():
    entries = [
        parts("1", ["17031"]),
        parts("2", ["17043"]),
        parts("2", ["17031"], takes_effect_on="2027-01-01"),
    ]

    message = refusal(with_parts(entries))

    assert "17031 is in districts 1 and 2 on 2027-01-01" in message


def test_a_district_is_listed_once_per_day():
    entries = [parts(), parts(counties=["17043"])]

    assert "lists district 1 twice" in refusal(with_parts(entries))


def test_every_holder_s_district_has_a_list():
    holders = [holder(office="supreme-court", district="2")]

    message = refusal(with_parts([parts()], holders))

    assert "no list for district 2" in message


def test_a_district_can_be_made_of_house_districts():
    entries = [parts(counties=[], house_districts=["1", "2"])]

    StateFile.model_validate(with_parts(entries))


def test_a_district_can_be_made_of_senate_districts():
    entries = [parts(counties=[], upper_districts=["001", "002", "003", "004"])]

    StateFile.model_validate(with_parts(entries))


def test_two_districts_cannot_share_a_senate_district():
    entries = [
        parts(counties=[], upper_districts=["001", "002"]),
        parts(district="2", counties=[], upper_districts=["002", "003"]),
    ]

    assert "002 is in districts 1 and 2" in refusal(with_parts(entries))


def member(**changes):
    """Valid appointed seats: three members named by the Governor."""
    return {
        "count": 3,
        "how": "appointed",
        "by": "the Governor",
        "voting": True,
        "sources": ["https://example.gov/board"],
    } | changes


def test_an_office_can_list_appointed_and_ex_officio_members():
    governor = office(slug="governor", title="Governor")
    board = office(
        slug="board",
        category="board",
        other_members=[
            member(),
            member(
                count=1,
                how="ex_officio",
                by=None,
                title="the Governor",
                office="governor",
                voting=False,
            ),
        ],
    )

    StateFile.model_validate(state([governor, board]))


def test_appointed_members_say_who_appoints_them():
    board = office(other_members=[member(by=None)])

    assert "need by: who chooses them" in refusal(state([board]))


def test_ex_officio_members_need_the_office_title():
    board = office(other_members=[member(how="ex_officio", by=None)])

    assert "need the office's title" in refusal(state([board]))


def test_only_ex_officio_members_name_an_office():
    board = office(other_members=[member(title="the Governor")])

    assert "only for ex officio members" in refusal(state([board]))


def test_an_ex_officio_office_must_be_in_the_file():
    seat = member(how="ex_officio", by=None, title="the Governor", office="governor")

    assert "is not in this file" in refusal(state([office(other_members=[seat])]))


def terms(**changes):
    """Valid photo terms: a public-domain site covering the comptroller."""
    return {
        "hosts": ["www.comptroller.example.gov"],
        "offices": ["comptroller"],
        "classification": "public-domain",
        "terms_url": "https://www.comptroller.example.gov/terms",
        "quote": "Content on this site is in the public domain.",
        "read_on": "2026-12-06",
    } | changes


def photo(**changes):
    """A valid official portrait on the comptroller's site."""
    return {
        "url": "https://www.comptroller.example.gov/portrait.jpg",
        "page": "https://www.comptroller.example.gov/about",
    } | changes


def with_photos(photo_terms, holders=()):
    return state([office()], holders) | {"photo_terms": list(photo_terms)}


def test_a_holder_s_photo_sits_on_a_covered_host():
    loaded = StateFile.model_validate(with_photos([terms()], [holder(photo=photo())]))

    portrait = loaded.holders[0].photo
    assert portrait is not None
    assert portrait.page.endswith("/about")
    assert loaded.photo_terms[0].covers_all_photos is False


def test_a_photo_on_an_image_service_counts_when_that_host_is_listed():
    on_cdn = photo(url="https://cdn.example.net/portrait.jpg")
    both = terms(hosts=["www.comptroller.example.gov", "cdn.example.net"])

    StateFile.model_validate(with_photos([both], [holder(photo=on_cdn)]))


def test_a_covered_page_does_not_cover_an_image_hosted_elsewhere():
    on_news_site = photo(url="https://news.example.com/portrait.jpg")

    message = refusal(with_photos([terms()], [holder(photo=on_news_site)]))

    assert "no photo_terms for comptroller cover news.example.com" in message


def test_a_photo_needs_terms_covering_its_host():
    elsewhere = photo(
        url="https://comptroller.example.gov/portrait.jpg",
        page="https://comptroller.example.gov/about",
    )

    message = refusal(with_photos([terms()], [holder(photo=elsewhere)]))

    assert "no photo_terms for comptroller cover comptroller.example.gov" in message


def test_a_photo_needs_terms_covering_the_holder_s_office():
    other_office = terms(offices=["treasurer"])
    treasurer = office(slug="treasurer", title="Treasurer")
    data = state([office(), treasurer], [holder(photo=photo())])

    message = refusal(data | {"photo_terms": [other_office]})

    assert "no photo_terms for comptroller cover" in message


def test_photo_terms_name_an_office_in_the_file():
    message = refusal(with_photos([terms(offices=["governor"])]))

    assert "photo_terms: no office governor here" in message


def test_an_open_license_needs_its_name():
    message = refusal(with_photos([terms(classification="open-license")]))

    assert "an open license needs its name" in message


def test_an_open_license_records_its_conditions():
    licensed = terms(
        classification="open-license",
        license="CC BY-NC-ND 3.0 US",
        license_url="https://creativecommons.org/licenses/by-nc-nd/3.0/us/",
        noncommercial_only=True,
        no_alterations=True,
        credit="New York State Senate",
        covers_all_photos=True,
    )

    loaded = StateFile.model_validate(with_photos([licensed]))

    assert loaded.photo_terms[0].no_alterations is True


def test_a_license_only_on_an_open_license_entry():
    message = refusal(with_photos([terms(license="CC BY 4.0")]))

    assert "license only for an open-license entry" in message


def test_a_permission_gives_its_conditions():
    permission = terms(classification="permission-with-conditions")

    assert "give the conditions" in refusal(with_photos([permission]))


def test_a_host_is_covered_once_per_office():
    message = refusal(with_photos([terms(), terms()]))

    assert "www.comptroller.example.gov is listed twice for comptroller" in message


def test_a_host_is_written_as_in_the_url():
    message = refusal(with_photos([terms(hosts=["https://WWW.example.gov/"])]))

    assert "hosts" in message


def senate(**changes):
    """A state senate elected by district, its holders from Open States."""
    senate_fields = {
        "slug": "state-senate",
        "title": "State Senator",
        "category": "legislature",
        "districts": "upper",
        "holders_from": "openstates",
        "term_years": 4,
    }
    return office(**(senate_fields | changes))


PERSON = "ocd-person/12345678-1234-1234-1234-123456789abc"


def person_photo(**changes):
    """A valid portrait of an Open States senator on the senate's site."""
    return {
        "office": "state-senate",
        "person": PERSON,
        "url": "https://www.senate.example.gov/photos/1.jpg",
        "page": "https://www.senate.example.gov/members/1",
    } | changes


def senate_photos(photos, **terms_changes):
    covering = terms(
        hosts=["www.senate.example.gov"], offices=["state-senate"], **terms_changes
    )
    return state([senate()]) | {"photo_terms": [covering], "photos": list(photos)}


def test_an_open_states_person_s_photo_loads():
    loaded = StateFile.model_validate(senate_photos([person_photo()]))

    assert loaded.photos[0].person == PERSON


def test_a_person_photo_needs_terms_covering_its_host():
    elsewhere = person_photo(url="https://news.example.com/1.jpg")

    message = refusal(senate_photos([elsewhere]))

    assert "no photo_terms for state-senate cover news.example.com" in message


def test_a_person_photo_names_an_office_in_the_file():
    message = refusal(senate_photos([person_photo(office="state-house")]))

    assert "no office state-house here" in message


def test_a_curated_office_s_holder_carries_the_photo_instead():
    data = with_photos([terms()]) | {
        "photos": [
            person_photo(
                office="comptroller",
                url="https://www.comptroller.example.gov/portrait.jpg",
            )
        ]
    }

    assert "comptroller is curated, so give the holder a photo" in refusal(data)


def test_a_person_has_one_photo_per_office():
    message = refusal(senate_photos([person_photo(), person_photo()]))

    assert "listed twice for state-senate" in message


def test_a_person_photo_needs_an_ocd_person_id():
    bare_uuid = person_photo(person=str(uuid.uuid4()))

    assert "person" in refusal(senate_photos([bare_uuid]))


def test_photo_terms_can_name_a_notice_email():
    with_notice = terms(notice_email="information_systems@example.gov")

    loaded = StateFile.model_validate(with_photos([with_notice]))

    assert loaded.photo_terms[0].notice_email == "information_systems@example.gov"


def test_a_notice_email_must_be_an_email_address():
    message = refusal(with_photos([terms(notice_email="not an address")]))

    assert "notice_email" in message


# Overrides for Open States legislature seats.

MOVED_UP = str(uuid.uuid4())  # a member who left the house for the senate


def source(**changes):
    """A valid quoted source for an override."""
    return {
        "url": "https://www.house.example.gov/members",
        "quote": "District 12 Vacant",
        "read_on": "2026-12-07",
    } | changes


def override(**changes):
    """A valid override: house district 12 vacant from 2026-12-07."""
    return {
        "office": "state-house",
        "district": "12",
        "kind": "vacant",
        "since": "2026-12-07",
        "sources": [source()],
    } | changes


def seated(person_id=MOVED_UP, name="B. Member", **changes):
    """A valid holder override naming a person."""
    person = {"id": person_id, "name": name, "party": "Democratic"}
    return override(kind="holder", person=person, **changes)


def with_overrides(overrides, offices=None, holders=()):
    """A state file with a house and the given overrides."""
    data = state(offices if offices is not None else [house()], holders)
    data["openstates_overrides"] = list(overrides)
    return data


def test_a_vacant_seat_loads():
    loaded = StateFile.model_validate(with_overrides([override()]))

    assert loaded.openstates_overrides[0].kind == "vacant"
    assert loaded.openstates_overrides[0].person is None


def test_a_holder_override_loads_with_its_person():
    loaded = StateFile.model_validate(with_overrides([seated()]))
    person = loaded.openstates_overrides[0].person

    assert person is not None
    assert person.name == "B. Member"


def test_a_person_moving_between_chambers_needs_an_override_in_each_seat():
    senate_seat = seated(office="state-senate", district="2")
    house_seat = seated(person_id=str(uuid.uuid4()), name="C. Member")

    loaded = StateFile.model_validate(
        with_overrides([senate_seat, house_seat], offices=[house(), senate()])
    )

    assert len(loaded.openstates_overrides) == 2


def test_a_holder_override_needs_a_person():
    message = refusal(with_overrides([override(kind="holder")]))

    assert "a holder override needs a person" in message


def test_a_vacant_seat_names_no_person():
    vacant_with_person = seated() | {"kind": "vacant"}

    assert "a vacant seat names no person" in refusal(
        with_overrides([vacant_with_person])
    )


def test_an_override_ends_after_it_starts():
    backwards = override(until="2026-12-07")

    assert "until must come after since" in refusal(with_overrides([backwards]))


def test_an_override_needs_a_quoted_source():
    assert "sources" in refusal(with_overrides([override(sources=[])]))
    unquoted = override(sources=[{"url": "https://www.house.example.gov"}])
    assert "quote" in refusal(with_overrides([unquoted]))


def test_an_override_needs_an_office_in_the_file():
    message = refusal(with_overrides([override(office="state-assembly")]))

    assert "no office state-assembly here" in message


def test_an_override_is_only_for_offices_from_open_states():
    curated_house = house(holders_from="curated")

    message = refusal(with_overrides([override()], offices=[curated_house]))

    assert "state-house is curated, so list its holders instead" in message


def test_an_override_is_only_for_legislature_seats():
    commission = house(category="commission")

    message = refusal(with_overrides([override()], offices=[commission]))

    assert "only legislature seats take overrides" in message


def test_a_nonpartisan_chamber_s_override_names_no_party():
    unicameral = house(ballot="nonpartisan")

    message = refusal(with_overrides([seated()], offices=[unicameral]))

    assert "state-house is nonpartisan" in message


def test_two_overrides_of_one_seat_may_follow_each_other():
    vacant = override(until="2027-01-05")
    filled = seated(since="2027-01-05")

    loaded = StateFile.model_validate(with_overrides([vacant, filled]))

    assert len(loaded.openstates_overrides) == 2


def test_two_overrides_of_one_seat_may_not_overlap():
    vacant = override()  # no until: applies from 2026-12-07 on
    filled = seated(since="2027-01-05")

    message = refusal(with_overrides([vacant, filled]))

    assert "state-house district 12: two overrides apply on 2027-01-05" in message


DEPARTED = str(uuid.uuid4())  # a member of a two-seat district who left
ALSO_DEPARTED = str(uuid.uuid4())  # the district's other member, who left too


def two_seat_house():
    """A state house where district 12 elects two members."""
    return house(seats_by_district={"12": 2})


def test_an_override_in_a_district_with_several_seats_names_who_it_replaces():
    filled = seated(replaces=DEPARTED)
    vacant = override(replaces=ALSO_DEPARTED)

    loaded = StateFile.model_validate(
        with_overrides([filled, vacant], offices=[two_seat_house()])
    )

    assert [str(found.replaces) for found in loaded.openstates_overrides] == [
        DEPARTED,
        ALSO_DEPARTED,
    ]


@pytest.mark.parametrize("unnamed", [override(), seated()])
def test_an_override_may_not_replace_every_member_of_several_seats(unnamed):
    message = refusal(with_overrides([unnamed], offices=[two_seat_house()]))

    assert "district 12: the district has 2 seats, so give replaces" in message


def test_every_district_can_have_several_seats():
    message = refusal(with_overrides([override()], offices=[house(seats=2)]))

    assert "the district has 2 seats, so give replaces" in message


def test_an_override_of_a_district_s_only_seat_leaves_replaces_out():
    named = override(district="14", replaces=DEPARTED)

    message = refusal(with_overrides([named], offices=[two_seat_house()]))

    assert "district 14: the district has one seat, so leave replaces out" in message


def test_a_person_may_not_replace_themself():
    message = refusal(
        with_overrides([seated(replaces=MOVED_UP)], offices=[two_seat_house()])
    )

    assert "B. Member replaces themself" in message


def test_two_overrides_replacing_one_member_may_not_overlap():
    vacant = override(replaces=DEPARTED)
    filled = seated(since="2027-01-05", replaces=DEPARTED)

    message = refusal(with_overrides([vacant, filled], offices=[two_seat_house()]))

    assert "state-house district 12: two overrides apply on 2027-01-05" in message


def test_two_overrides_replacing_one_member_may_follow_each_other():
    vacant = override(until="2027-01-05", replaces=DEPARTED)
    filled = seated(since="2027-01-05", replaces=DEPARTED)

    loaded = StateFile.model_validate(
        with_overrides([vacant, filled], offices=[two_seat_house()])
    )

    assert len(loaded.openstates_overrides) == 2


def test_a_person_holds_one_of_a_district_s_seats_at_a_time():
    one = seated(replaces=DEPARTED)
    other = seated(replaces=ALSO_DEPARTED)

    message = refusal(with_overrides([one, other], offices=[two_seat_house()]))

    assert f"person {MOVED_UP}: holds two seats on 2026-12-07" in message


def test_a_person_holds_one_seat_at_a_time():
    one = seated(district="12")
    other = seated(district="14", since="2026-12-08")

    message = refusal(with_overrides([one, other]))

    assert f"person {MOVED_UP}: holds two seats on 2026-12-08" in message


def test_an_override_person_shares_an_id_only_with_the_same_person():
    curated = holder(id=MOVED_UP, name="Someone Else")

    message = refusal(
        with_overrides([seated()], offices=[office(), house()], holders=[curated])
    )

    assert "B. Member shares an id with Someone Else" in message


def test_an_override_person_can_carry_official_contacts():
    contacts = {"phone": "916-319-2003", "office_address": "1021 O Street, Room 4240"}
    person = {"id": MOVED_UP, "name": "B. Member", "contacts": contacts}

    loaded = StateFile.model_validate(
        with_overrides([override(kind="holder", person=person)])
    )
    found = loaded.openstates_overrides[0].person

    assert found is not None
    assert found.contacts is not None
    assert found.contacts.phone == "916-319-2003"


def test_override_contacts_give_at_least_one_way_to_reach_the_person():
    person = {"id": MOVED_UP, "name": "B. Member", "contacts": {}}

    message = refusal(with_overrides([override(kind="holder", person=person)]))

    assert "give a phone, office_address, email, website or contact_form" in message


def test_override_contacts_check_email_and_links():
    bad_email = {"id": MOVED_UP, "name": "B. Member", "contacts": {"email": "nope"}}
    bad_site = {
        "id": MOVED_UP,
        "name": "B. Member",
        "contacts": {"website": "http://example.gov"},
    }

    assert "email" in refusal(
        with_overrides([override(kind="holder", person=bad_email)])
    )
    assert "website" in refusal(
        with_overrides([override(kind="holder", person=bad_site)])
    )


# Official map files for a body's own map.


def district_map(**changes):
    """A valid map file entry for the court's map."""
    return {
        "url": "https://maps.example.gov/court-districts.zip",
        "format": "shapefile-zip",
        "code_field": "DISTRICT",
        "source": {
            "url": "https://maps.example.gov/court",
            "quote": "Download the official court district shapefile",
            "read_on": "2026-12-08",
        },
    } | changes


def with_maps(entries, holders=(), map_slug="supreme-court"):
    """A state file with the court and the given map entries."""
    data = state([court()], holders)
    data["district_maps"] = {map_slug: list(entries)}
    return data


def justice(district="1", **changes):
    """A holder of a seat on the court."""
    return holder(office="supreme-court", district=district, party=None, **changes)


def test_a_district_map_loads():
    loaded = StateFile.model_validate(with_maps([district_map()]))

    entry = loaded.district_maps["supreme-court"][0]
    assert entry.code_field == "DISTRICT"
    assert entry.layer is None


def test_a_district_map_can_name_its_layer_and_districts():
    named = district_map(
        layer="Court_2021", names={"1": "First Supreme Court District"}
    )

    loaded = StateFile.model_validate(with_maps([named]))

    entry = loaded.district_maps["supreme-court"][0]
    assert entry.layer == "Court_2021"
    assert entry.names["1"] == "First Supreme Court District"


def test_a_redistricting_adds_a_dated_map():
    later = district_map(takes_effect_on="2029-01-02")

    loaded = StateFile.model_validate(with_maps([district_map(), later]))

    assert len(loaded.district_maps["supreme-court"]) == 2


def test_a_map_is_listed_once_per_day():
    message = refusal(with_maps([district_map(), district_map()]))

    assert "district_maps supreme-court lists a map twice" in message


def test_a_district_map_must_be_a_zipped_shapefile():
    assert "format" in refusal(with_maps([district_map(format="geojson")]))


def test_a_district_map_needs_its_code_field_and_source():
    no_field = district_map()
    del no_field["code_field"]
    no_source = district_map()
    del no_source["source"]

    assert "code_field" in refusal(with_maps([no_field]))
    assert "source" in refusal(with_maps([no_source]))


def test_a_district_map_must_use_https():
    plain = district_map(url="http://maps.example.gov/court.zip")

    assert "url" in refusal(with_maps([plain]))


def test_district_map_names_use_whole_number_codes():
    padded = district_map(names={"01": "First District"})

    assert "names" in refusal(with_maps([padded]))


def test_census_maps_take_no_district_map():
    message = refusal(with_maps([district_map()], map_slug="upper"))

    assert "district_maps upper: Census draws this map" in message


def test_a_district_map_needs_an_office_elected_from_it():
    message = refusal(with_maps([district_map()], map_slug="regents"))

    assert "no office here is elected from regents" in message


def test_a_map_has_district_parts_or_a_district_map_not_both():
    data = with_maps([district_map()])
    data["district_parts"] = {"supreme-court": [parts()]}

    message = refusal(data)

    assert "supreme-court: give district_parts or district_maps, not both" in message


def test_holders_on_a_mapped_body_write_whole_number_districts():
    loaded = StateFile.model_validate(with_maps([district_map()], [justice("2")]))

    assert loaded.holders[0].district == "2"


def test_a_mapped_body_refuses_a_lettered_district():
    message = refusal(with_maps([district_map()], [justice("2A")]))

    assert "district 2A is not a whole number written unpadded" in message


def test_a_mapped_body_refuses_a_padded_district():
    message = refusal(with_maps([district_map()], [justice("02")]))

    assert "district 02 is not a whole number written unpadded" in message


# Notices that a detail is known to be out of date.


def notice(**changes):
    """A valid contact notice for house district 12."""
    return {
        "office": "state-house",
        "district": "12",
        "about": "contact",
        "checked_on": "2026-12-29",
        "recheck_by": "2027-01-29",
        "sources": [source(read_on="2026-12-29")],
    } | changes


def with_notices(notices, offices=None, holders=()):
    """A state file with a house, a comptroller and the given notices."""
    data = state(offices if offices is not None else [house(), office()], holders)
    data["notices"] = list(notices)
    return data


def test_a_file_needs_no_notices():
    assert StateFile.model_validate(state([office()])).notices == []


def test_a_notice_for_one_seat_loads():
    loaded = StateFile.model_validate(with_notices([notice()]))

    assert loaded.notices[0].about == "contact"
    assert loaded.notices[0].district == "12"
    assert loaded.notices[0].person is None


def test_a_notice_for_an_open_states_person_loads():
    loaded = StateFile.model_validate(
        with_notices([notice(district=None, person=OPEN_STATES_ID)])
    )

    assert loaded.notices[0].person == OPEN_STATES_ID


def test_a_notice_for_a_curated_holder_uses_their_id_here():
    held = holder()

    loaded = StateFile.model_validate(
        with_notices(
            [notice(office="comptroller", district=None, person=held["id"])],
            holders=[held],
        )
    )

    assert str(loaded.notices[0].person) == held["id"]


def test_an_office_with_one_seat_needs_no_person_or_district():
    loaded = StateFile.model_validate(
        with_notices([notice(office="comptroller", district=None)])
    )

    assert loaded.notices[0].person is None
    assert loaded.notices[0].district is None


def test_a_notice_is_only_about_contacts():
    assert "about" in refusal(with_notices([notice(about="party")]))


def test_a_notice_names_a_person_or_a_district_not_both():
    assert "give a person or a district, not both" in refusal(
        with_notices([notice(person=OPEN_STATES_ID)])
    )


def test_a_notice_is_rechecked_after_it_was_checked():
    assert "recheck_by must come after checked_on" in refusal(
        with_notices([notice(recheck_by="2026-12-29")])
    )


def test_a_notice_is_not_checked_before_its_sources_were_read():
    sources = [source(read_on="2026-12-29"), source(read_on="2026-12-30")]

    assert "checked_on is before a source was read" in refusal(
        with_notices([notice(sources=sources)])
    )


def test_an_overdue_notice_still_loads():
    old = notice(
        checked_on="2020-01-01",
        recheck_by="2020-02-01",
        sources=[source(read_on="2020-01-01")],
    )

    StateFile.model_validate(with_notices([old]))


def test_a_notice_needs_a_quoted_source():
    message = refusal(with_notices([notice(sources=[])]))

    assert "notices.0.sources" in message
    assert "at least 1 item" in message


def test_a_notice_needs_an_office_in_the_file():
    assert "no office treasurer" in refusal(with_notices([notice(office="treasurer")]))


def test_a_notice_for_a_district_office_says_which_seat():
    assert "give a person or a district" in refusal(
        with_notices([notice(district=None)])
    )


def test_a_notice_for_an_office_with_several_seats_names_the_person():
    assert "give a person" in refusal(
        with_notices([notice(office="comptroller", district=None)], [office(seats=3)])
    )


def test_a_notice_gives_a_district_only_where_the_office_has_them():
    assert "comptroller is not elected by district" in refusal(
        with_notices([notice(office="comptroller")])
    )


def test_a_notice_for_a_district_with_several_seats_names_the_person():
    assert "district 12 has 2 seats, so name the person" in refusal(
        with_notices([notice()], [house(seats=2)])
    )


def test_a_notice_counts_the_seats_of_its_own_district():
    offices = [house(seats=2, seats_by_district={"12": 1})]

    StateFile.model_validate(with_notices([notice()], offices))
    assert "district 7 has 2 seats" in refusal(
        with_notices([notice(district="7")], offices)
    )


def test_a_notice_for_a_curated_person_must_match_a_holder_of_that_office():
    assert "no comptroller holder" in refusal(
        with_notices(
            [notice(office="comptroller", district=None, person=str(uuid.uuid4()))],
            holders=[holder()],
        )
    )


def test_a_notice_for_an_open_states_office_takes_no_holder_id():
    assert "state-house comes from Open States" in refusal(
        with_notices([notice(district=None, person=str(uuid.uuid4()))])
    )


def test_a_notice_for_a_curated_office_takes_no_open_states_id():
    assert "comptroller is curated" in refusal(
        with_notices(
            [notice(office="comptroller", district=None, person=OPEN_STATES_ID)]
        )
    )


def test_a_seat_has_one_notice_about_contacts():
    assert "state-house district 12 has more than one contact notice" in refusal(
        with_notices([notice(), notice(recheck_by="2027-02-28")])
    )


def test_a_person_has_one_notice_about_contacts():
    person = notice(district=None, person=OPEN_STATES_ID)

    assert "has more than one contact notice" in refusal(with_notices([person, person]))


def test_two_seats_can_each_have_a_notice():
    StateFile.model_validate(with_notices([notice(), notice(district="13")]))


def test_a_notice_for_a_curated_seat_loads():
    held = holder(office="supreme-court", district="2")

    StateFile.model_validate(
        with_notices([notice(office="supreme-court", district="2")], [court()], [held])
    )


def test_a_notice_for_a_curated_seat_must_match_a_holder_s_district():
    held = holder(office="supreme-court", district="2")

    assert "no supreme-court holder in district 77" in refusal(
        with_notices([notice(office="supreme-court", district="77")], [court()], [held])
    )
