"""The shape of a state file: offices, holders and contacts, district names, photos.

Every file in data/ is read into a StateFile. A file that breaks a rule fails
validation, and the error names the file, the field and the reason.
"""

import re
from collections import Counter, defaultdict
from collections.abc import Iterable
from datetime import date
from enum import StrEnum
from functools import cache
from importlib.resources import files
from itertools import pairwise
from typing import Annotated, Self
from urllib.parse import urlsplit
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

# Text that must match a pattern.
Postal = Annotated[str, Field(pattern=r"^[A-Z]{2}$")]
Slug = Annotated[str, Field(pattern=r"^[a-z][a-z0-9-]*$")]
HttpsUrl = Annotated[str, Field(pattern=r"^https://\S+$")]
Text = Annotated[str, Field(min_length=1)]
# A person's id in Open States, as its files write it.
OpenStatesId = Annotated[str, Field(pattern=r"^ocd-person/[0-9a-f-]{36}$")]
# A host name as it appears in a URL, lowercase: "www.gov.ca.gov".
Host = Annotated[
    str,
    Field(pattern=r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)+$"),
]
# A county's Census GEOID: 2-digit state FIPS and 3-digit county FIPS.
CountyCode = Annotated[str, Field(pattern=r"^[0-9]{5}$")]

# Each state's 2-digit Census FIPS code, the start of its counties' codes.
STATE_FIPS = {
    "AL": "01", "AK": "02", "AZ": "04", "AR": "05", "CA": "06", "CO": "08",
    "CT": "09", "DE": "10", "FL": "12", "GA": "13", "HI": "15", "ID": "16",
    "IL": "17", "IN": "18", "IA": "19", "KS": "20", "KY": "21", "LA": "22",
    "ME": "23", "MD": "24", "MA": "25", "MI": "26", "MN": "27", "MS": "28",
    "MO": "29", "MT": "30", "NE": "31", "NV": "32", "NH": "33", "NJ": "34",
    "NM": "35", "NY": "36", "NC": "37", "ND": "38", "OH": "39", "OK": "40",
    "OR": "41", "PA": "42", "RI": "44", "SC": "45", "SD": "46", "TN": "47",
    "TX": "48", "UT": "49", "VT": "50", "VA": "51", "WA": "53", "WV": "54",
    "WI": "55", "WY": "56",
}  # fmt: skip


@cache
def county_codes() -> frozenset[str]:
    """Return the Census county codes listed in counties.txt."""
    text = files("state_officeholders").joinpath("counties.txt").read_text()
    lines = (line for line in text.splitlines() if line and line[0] != "#")
    return frozenset(line.split("\t", 1)[0] for line in lines)


class Category(StrEnum):
    """Which section of the officials tile an office appears in."""

    LEGISLATURE = "legislature"
    STATEWIDE = "statewide"
    COMMISSION = "commission"
    COURT = "court"
    BOARD = "board"


class Ballot(StrEnum):
    """How candidates reach the ballot, and what it says beside their names."""

    # Parties choose their nominees, in a primary or at a convention, and the
    # ballot names the party.
    PARTY_NOMINATED = "party-nominated"
    # Every candidate runs in one primary with a party preference beside the
    # name, and the top two go on to the general election (California).
    TOP_TWO = "top-two"
    # As top-two, but four go on, to a ranked-choice general election (Alaska).
    TOP_FOUR = "top-four"
    # Every candidate runs in one open primary with a party label; a majority
    # wins the office outright, and only otherwise do the top two meet in a
    # runoff (Louisiana's executives and legislature).
    MAJORITY_TOP_TWO = "majority-top-two"
    # No party appears on the ballot (Nebraska's legislature, most courts).
    NONPARTISAN = "nonpartisan"


class Selection(StrEnum):
    """How voters choose who holds the office."""

    CONTESTED = "contested"  # candidates run against each other
    RETENTION = "retention"  # voters say yes or no to keeping the person


class HoldersFrom(StrEnum):
    """Where DoPolitics gets the people who hold the office."""

    OPENSTATES = "openstates"
    CURATED = "curated"  # listed in this file


class MemberKind(StrEnum):
    """How a board member who is not elected by voters gets the seat."""

    APPOINTED = "appointed"  # named by an official, such as the Governor
    EX_OFFICIO = "ex_officio"  # holds the seat by holding another office
    STUDENT = "student"  # a student seat, chosen by students or their board
    OTHER = "other"  # chosen some other way; say how in by


# Maps Census publishes and DoPolitics already loads; no district_parts.
CENSUS_MAPS = ("upper", "lower", "congressional")


class Strict(BaseModel):
    """A misspelled or unknown field is an error instead of being ignored."""

    model_config = ConfigDict(extra="forbid", frozen=True)


class ActionLink(Strict):
    """An official page where a resident can do something about the office."""

    label: Text
    url: HttpsUrl


class OtherMember(Strict):
    """Seats on an elected body that voters do not fill.

    DoPolitics shows one sentence per entry on the office tile, such as "The
    board also has 3 members appointed by the Governor." Elected seats stay
    counted in Office.seats.
    """

    count: int = Field(ge=1)
    how: MemberKind
    # Who chooses them, ready to show: "the Governor". Needed unless ex officio.
    by: Text | None = None
    # For ex officio seats, the office's title ready to show ("the Lieutenant
    # Governor"), and its slug when that office is in this file.
    title: Text | None = None
    office: Slug | None = None
    voting: bool
    sources: list[HttpsUrl] = Field(min_length=1)

    @model_validator(mode="after")
    def check_kind(self) -> Self:
        """Check that each kind of seat says who fills it."""
        if self.how is MemberKind.EX_OFFICIO:
            if self.title is None:
                raise ValueError("ex officio members need the office's title")
        else:
            if self.by is None:
                raise ValueError(f"{self.how} members need by: who chooses them")
            if self.title is not None or self.office is not None:
                raise ValueError("title and office are only for ex officio members")
        return self


class Office(Strict):
    """One elected office in the state."""

    slug: Slug
    title: Text
    category: Category
    # Seats in each district, or in total when the office is statewide.
    seats: int = Field(ge=1)
    # The map that splits the office into districts; None means statewide.
    # "upper" and "lower" are the legislature's Census maps, and
    # "congressional" the state's current U.S. House districts (holders give
    # the district number, "1"); district_parts never describe these.
    districts: Slug | None = None
    # Districts that elect a different number of seats, by district code.
    seats_by_district: dict[Text, Annotated[int, Field(ge=1)]] = {}
    # Seats elected statewide beside the district seats, such as Nebraska's
    # Chief Justice on a court otherwise retained by district. Their holders
    # give no district.
    statewide_seats: int = Field(default=0, ge=0)
    ballot: Ballot
    selection: Selection
    term_years: int = Field(ge=1, le=15)
    holders_from: HoldersFrom
    sources: list[HttpsUrl] = Field(min_length=1)
    actions: list[ActionLink] = []
    # Appointed, ex officio and student seats on a body whose other seats
    # voters elect.
    other_members: list[OtherMember] = []


class Photo(Strict):
    """A holder's official portrait, on a site whose photo_terms cover the office.

    Only a portrait the office itself offers as its official portrait counts,
    with no credit to anyone else: a bio page photo or a "download high-res
    photo" link, not an event photo.
    """

    # The image file. Its host must be listed in photo_terms for the office.
    url: HttpsUrl
    # The official page that offers it as the official portrait.
    page: HttpsUrl
    # The credit line shown on or beside the photo, if any.
    credit: Text | None = None


class Term(Strict):
    """One term a person serves in an office.

    For someone appointed or elected to finish another's term, began_on is
    their own first day in it. A term serves from began_on up to, not
    including, ends_on, so one term can end on the day the next begins.
    Leave a date out when no official source gives it.
    """

    began_on: date | None = None
    ends_on: date | None = None

    @model_validator(mode="after")
    def check_order(self) -> Self:
        """Check that the term begins before it ends."""
        if self.began_on and self.ends_on and self.began_on >= self.ends_on:
            raise ValueError(f"a term beginning {self.began_on} must end after it")
        return self

    def span(self) -> tuple[date, date]:
        """Return the days served, with a missing start long ago, an end far off."""
        return (self.began_on or date.min, self.ends_on or date.max)


class Holder(Strict):
    """A person holding an office whose holders are listed in this file."""

    id: UUID
    office: Slug
    district: Text | None = None
    # Where one district's seats are numbered, such as "Place 2".
    seat: Text | None = None
    name: Text
    party: Text | None = None
    # The first day of the person's unbroken stretch in this office, shown as
    # "In office since": Kay Ivey took office in 2017, before her 2023 term.
    took_office_on: date | None = None
    # The terms the person serves, in order: the current one, and the next
    # once a re-election is certified. A row whose first term has not begun is
    # a holder-elect, shown only from that day. With no terms, the row is
    # taken as serving now.
    terms: list[Term] = []
    next_election: date | None = None
    # A sitting judge may face a yes-or-no retention vote where an open seat
    # would be contested, so the kind belongs to the person, not the office.
    next_election_kind: Selection | None = None
    photo: Photo | None = None
    sources: list[HttpsUrl] = Field(min_length=1)

    @model_validator(mode="after")
    def check_terms_in_order(self) -> Self:
        """Check that the terms follow one another and start after taking office."""
        for earlier, later in zip(self.terms, self.terms[1:], strict=False):
            if earlier.ends_on is None or later.began_on is None:
                raise ValueError(
                    f"{self.name}: only the first term may leave out began_on,"
                    " and only the last may leave out ends_on"
                )
            if later.began_on < earlier.ends_on:
                raise ValueError(f"{self.name}: terms overlap at {later.began_on}")
        took = self.took_office_on
        if took and self.terms:
            began, ends = self.terms[0].began_on, self.terms[-1].ends_on
            if began and took > began:
                raise ValueError(f"{self.name}: took_office_on is after the first term")
            if ends and took >= ends:
                raise ValueError(f"{self.name}: took_office_on is after the last term")
        return self

    def spans(self) -> list[tuple[date, date]]:
        """Return the days the person serves, as one span per term."""
        return [term.span() for term in self.terms] or [(date.min, date.max)]

    def serving_on(self, day: date) -> bool:
        """Return whether the person serves on the given day."""
        return any(began <= day < ends for began, ends in self.spans())


def most_serving_at_once(holders: Iterable[Holder]) -> tuple[int, date]:
    """Return the most holders serving on one day, and the first such day.

    The most people serve at once on the day some term begins, so only those
    days need counting.
    """
    holders = list(holders)
    days = sorted({began for holder in holders for began, _ in holder.spans()})
    most, first_day = 0, date.min
    for day in days:
        serving = sum(holder.serving_on(day) for holder in holders)
        if serving > most:
            most, first_day = serving, day
    return most, first_day


class Contact(Strict):
    """An official contact that takes the place of Open States' for an office.

    Without a person it applies to whoever holds the office; with one, to that
    person only. A site uses the person's entry first, then the office's, then
    Open States, field by field. Only government contacts belong here (an
    address or page on a domain the state or its legislature runs), each shown
    on the official page cited in sources.
    """

    office: Slug
    # An Open States person ("ocd-person/<uuid>") for an office whose holders
    # come from Open States, or a holder's id in this file for a curated one.
    person: OpenStatesId | UUID | None = None
    # Who the person is, for readers of the file; needed with a person.
    name: Text | None = None
    email: EmailStr | None = None
    phone: Text | None = None
    website: HttpsUrl | None = None
    contact_form: HttpsUrl | None = None
    sources: list[HttpsUrl] = Field(min_length=1)

    @model_validator(mode="after")
    def check_contact(self) -> Self:
        """Check that the entry gives a contact and names whom it is for."""
        given = (self.email, self.phone, self.website, self.contact_form)
        if all(field is None for field in given):
            raise ValueError(
                f"{self.office}: give an email, phone, website or contact_form"
            )
        if self.person is not None and self.name is None:
            raise ValueError(f"{self.office}: give the name of person {self.person}")
        return self


class Quote(Strict):
    """An official page and the sentence on it that states a fact."""

    url: HttpsUrl
    quote: Text
    read_on: date


class OverrideKind(StrEnum):
    """What an override says about a seat Open States fills wrongly."""

    VACANT = "vacant"  # nobody holds the seat
    HOLDER = "holder"  # the person named holds it


class OverrideContacts(Strict):
    """How to reach an override's person, as an official roster prints it.

    Only government contacts shown on a page in the override's sources; leave
    out any the roster does not print.
    """

    phone: Text | None = None
    office_address: Text | None = None
    email: EmailStr | None = None
    website: HttpsUrl | None = None
    contact_form: HttpsUrl | None = None

    @model_validator(mode="after")
    def check_given(self) -> Self:
        """Check that at least one contact is given."""
        given = (
            self.phone,
            self.office_address,
            self.email,
            self.website,
            self.contact_form,
        )
        if all(field is None for field in given):
            raise ValueError(
                "contacts: give a phone, office_address, email, website or"
                " contact_form, or leave contacts out"
            )
        return self


class OverridePerson(Strict):
    """The person who holds a seat, where Open States lists someone else."""

    # The Open States person's uuid (from their file name) if they have a file,
    # otherwise a new one from uuid4. Never change it afterwards.
    id: UUID
    name: Text
    # In Open States' words: "Democratic", "Republican", "Independent".
    party: Text | None = None
    contacts: OverrideContacts | None = None


class OpenStatesOverride(Strict):
    """A legislature seat where Open States lags or is wrong, fixed for a time.

    DoPolitics applies it on top of Open States: in force from since up to,
    not including, until, it replaces every Open States role in the seat. In
    a district with several seats it replaces only the role of the person in
    replaces, so the district's other members stay. A vacant seat shows as
    vacant; a holder seat shows the person named. A person who left one seat
    for another needs an override in each seat.
    """

    # An office here whose holders come from Open States.
    office: Slug
    # The district exactly as Open States writes it: "12", not "012" or "AD12".
    district: Text
    kind: OverrideKind
    # The first day the seat is vacant or the person holds it.
    since: date
    # The day the override stops applying, when known.
    until: date | None = None
    # The person, for a holder override only.
    person: OverridePerson | None = None
    # The Open States uuid (from their file name) of the member whose seat this
    # is about. Needed where the district has several seats, and only there.
    replaces: UUID | None = None
    sources: list[Quote] = Field(min_length=1)

    @model_validator(mode="after")
    def check_kind(self) -> Self:
        """Check that a holder override names a person, a vacancy none, and the dates."""
        where = f"{self.office} district {self.district}"
        if self.kind is OverrideKind.HOLDER and self.person is None:
            raise ValueError(f"override {where}: a holder override needs a person")
        if self.kind is OverrideKind.VACANT and self.person is not None:
            raise ValueError(f"override {where}: a vacant seat names no person")
        if self.person is not None and self.replaces == self.person.id:
            raise ValueError(f"override {where}: {self.person.name} replaces themself")
        if self.until is not None and self.until <= self.since:
            raise ValueError(f"override {where}: until must come after since")
        return self

    def span(self) -> tuple[date, date]:
        """Return the days the override applies, with no until far off."""
        return (self.since, self.until or date.max)


def first_overlap(overrides: Iterable[OpenStatesOverride]) -> date | None:
    """Return the first day two of the overrides both apply, or None.

    Sorted by start, spans that never overlap each end by the next one's
    start, so checking neighbors checks every pair.
    """
    spans = sorted(override.span() for override in overrides)
    for (_, ends), (began, _) in pairwise(spans):
        if began < ends:
            return began
    return None


class NoticeAbout(StrEnum):
    """Which detail a notice says is out of date."""

    # The email, phone, office address, website or contact form.
    CONTACT = "contact"


class Notice(Strict):
    """A detail known to be out of date, with no official correction found yet.

    DoPolitics shows its own sentence beside the detail, with checked_on as
    "Last checked", and lists the source links with the office's others. The
    quotes and the rest never appear on the page. A notice stays, even past
    recheck_by, until the change that corrects the detail removes it. Where
    an official page gives the correct detail, add that instead.
    """

    office: Slug
    # Whose detail it is: an Open States person ("ocd-person/<uuid>"), or a
    # holder's id in this file for a curated office, as contacts name people.
    person: OpenStatesId | UUID | None = None
    # Or the seat it belongs to: the district exactly as Open States writes it,
    # or, for a curated office, as its holder's row here does.
    district: Text | None = None
    about: NoticeAbout
    # The day an official source was last checked.
    checked_on: date
    # The day to look again.
    recheck_by: date
    # What shows that the detail is out of date.
    sources: list[Quote] = Field(min_length=1)

    @model_validator(mode="after")
    def check_notice(self) -> Self:
        """Check that the notice is for a person or a seat, and its dates' order.

        No date is compared with today's, or a file would start failing by
        itself once a notice fell due.
        """
        where = f"notice {self.office}"
        if self.person is not None and self.district is not None:
            raise ValueError(f"{where}: give a person or a district, not both")
        if self.recheck_by <= self.checked_on:
            raise ValueError(f"{where}: recheck_by must come after checked_on")
        if any(source.read_on > self.checked_on for source in self.sources):
            raise ValueError(f"{where}: checked_on is before a source was read")
        return self


class DistrictName(Strict):
    """How Open States names a district, and the map districts it stands for."""

    # The district as Open States writes it, such as "First Essex".
    name: Text
    # The Census codes of the map districts it covers, as DoPolitics stores
    # them: one for most, several for a district drawn over others (New
    # Hampshire's floterial districts), none for a seat with no district.
    codes: list[Text] = []
    # Shown beside the person where a district's seats are named: "Seat A".
    seat: Text | None = None
    # Why a seat has no district on the map; needed when codes is empty.
    note: Text | None = None


class DistrictParts(Strict):
    """What one district of a map is made of, from a given day.

    DoPolitics builds the district's shape by joining these parts, so the
    map needs no shapefile. A map that splits a county gets no lists.
    """

    # The district as holders write it, such as "1".
    district: Text
    # The district's name as the state writes it, such as "First Supreme
    # Court District"; without one, DoPolitics shows "District 1".
    name: Text | None = None
    # The first day this list applies. None means it was in effect before
    # any day the file tracks; a redistricting adds a dated entry.
    takes_effect_on: date | None = None
    # The counties the district is made of, by Census code ("17031").
    counties: list[CountyCode] = []
    # Or the state House districts it is made of (Montana's Public Service
    # Commission), as the lower chamber's map writes them.
    house_districts: list[Text] = []
    # Or the state Senate districts (Kansas's State Board of Education), as
    # the upper chamber's map writes them.
    upper_districts: list[Text] = []
    sources: list[HttpsUrl] = Field(min_length=1)

    @model_validator(mode="after")
    def check_parts(self) -> Self:
        """Check that the district is made of one kind of part, each once."""
        kinds = [self.counties, self.house_districts, self.upper_districts]
        if sum(bool(kind) for kind in kinds) != 1:
            raise ValueError(
                f"district {self.district}: give one of counties, house_districts"
                " or upper_districts"
            )
        parts = self.counties or self.house_districts or self.upper_districts
        if len(set(parts)) != len(parts):
            raise ValueError(f"district {self.district} lists a part more than once")
        return self


class MapFormat(StrEnum):
    """The kind of file an official district map comes in."""

    SHAPEFILE_ZIP = "shapefile-zip"  # a zip holding a shapefile and its .prj


# A district code a map file can hold: a whole number, written unpadded.
MapCode = Annotated[str, Field(pattern=r"^[1-9][0-9]*$")]


class DistrictMap(Strict):
    """An official map file for a body's districts, from a given day.

    For a map that splits counties, so district_parts cannot describe it.
    DoPolitics loads the file and draws each district from its shape.
    """

    # The file, on an official state host.
    url: HttpsUrl
    format: MapFormat
    # The .shp file's name without extension; needed when the zip holds
    # more than one.
    layer: Text | None = None
    # The attribute holding each district's number as holders write it.
    code_field: Text
    # The first day the map applies. None means it was in effect before any
    # day the file tracks; a redistricting adds a dated entry.
    takes_effect_on: date | None = None
    # The state's name for each district, by number, where the law gives one
    # ("First Equalization District"); otherwise DoPolitics shows "District 1".
    names: dict[MapCode, Text] = {}
    # The official page that offers the file as the map.
    source: Quote


class PersonPhoto(Strict):
    """An official portrait of a person whose office's holders come from Open States.

    Curated holders carry their portrait in Holder.photo; this list does the
    same for Open States people, keyed by office and ocd-person id as contacts
    are. The same rule applies: an official portrait the office itself offers.
    """

    office: Slug
    person: OpenStatesId
    # The image file. Its host must be listed in photo_terms for the office.
    url: HttpsUrl
    # The official page that offers it as the official portrait.
    page: HttpsUrl
    # The credit line shown on or beside the photo, if any.
    credit: Text | None = None


class PhotoClass(StrEnum):
    """How an official page lets a public website show a site's photos."""

    # The site says its content, photos included, is in the public domain.
    PUBLIC_DOMAIN = "public-domain"
    # The site grants a named open license, such as CC BY-SA 4.0.
    OPEN_LICENSE = "open-license"
    # The site permits reuse on conditions the website meets.
    PERMISSION_WITH_CONDITIONS = "permission-with-conditions"


class PhotoTerms(Strict):
    """An official site whose own terms let a public website show its photos.

    Only sites with such proof are listed; a site that reserves its rights or
    says nothing is left out, and its photos are not shown.
    """

    # The hosts the photos are served from, exactly as the image URLs write
    # them: the site and any image service it links photos from.
    hosts: list[Host] = Field(min_length=1)
    # The offices whose holders' photos these terms cover.
    offices: list[Slug] = Field(min_length=1)
    classification: PhotoClass
    # The license's name and text, for an open license.
    license: Text | None = None
    license_url: HttpsUrl | None = None
    # The conditions in the site's words, for people to read.
    conditions: Text | None = None
    # The same conditions for a website to follow without reading them.
    noncommercial_only: bool = False
    # A photo the terms say may not be altered is shown as published: never
    # cropped, resized or recompressed.
    no_alterations: bool = False
    # The credit line the terms require, if any.
    credit: Text | None = None
    # An email address the terms ask reusers to show with a photo, such as
    # house.mi.gov's "the electronic mail address of the person(s)
    # responsible for maintaining that particular section".
    notice_email: EmailStr | None = None
    # True when the terms name photos outright, so any image on these hosts
    # for these offices counts (Open States' legislator images too). False
    # when they carve photos out ("the State does make use of copyrighted
    # data (e.g., photographs)"), so only holders' own photo entries count.
    covers_all_photos: bool = False
    # The page with the terms, and the sentence that grants reuse.
    terms_url: HttpsUrl
    quote: Text
    read_on: date

    @model_validator(mode="after")
    def check_class_fields(self) -> Self:
        """Check that each kind of terms gives what it rests on, and only that."""
        where = ", ".join(self.hosts)
        if self.classification is PhotoClass.OPEN_LICENSE and self.license is None:
            raise ValueError(f"photo_terms {where}: an open license needs its name")
        if self.classification is not PhotoClass.OPEN_LICENSE and (
            self.license or self.license_url
        ):
            raise ValueError(
                f"photo_terms {where}: license only for an open-license entry"
            )
        if (
            self.classification is PhotoClass.PERMISSION_WITH_CONDITIONS
            and self.conditions is None
        ):
            raise ValueError(f"photo_terms {where}: give the conditions")
        if len(set(self.hosts)) != len(self.hosts):
            raise ValueError(f"photo_terms {where}: a host is listed twice")
        return self


class StateFile(Strict):
    """Everything in one state's file."""

    state: Postal
    offices: list[Office] = Field(min_length=1)
    holders: list[Holder] = []
    # Official contacts that correct or fill in Open States'.
    contacts: list[Contact] = []
    # Districts whose names are not plain numbers, by map ("upper", "lower").
    district_names: dict[Slug, list[DistrictName]] = {}
    # What each district of a court's or commission's map is made of, by map.
    district_parts: dict[Slug, list[DistrictParts]] = {}
    # Official map files for a body's own map that splits counties, by map.
    district_maps: dict[Slug, list[DistrictMap]] = {}
    # Official sites whose terms let a public website show their photos.
    photo_terms: list[PhotoTerms] = []
    # Official portraits of people in offices whose holders come from Open
    # States (curated holders use Holder.photo).
    photos: list[PersonPhoto] = []
    # Legislature seats where Open States lags or is wrong: vacant, or held by
    # someone it does not list there.
    openstates_overrides: list[OpenStatesOverride] = []
    # Details known to be out of date that no official source corrects yet.
    notices: list[Notice] = []

    @model_validator(mode="after")
    def check_across_fields(self) -> Self:
        """Check the rules that involve more than one field."""
        slugs = Counter(office.slug for office in self.offices)
        repeated = sorted(slug for slug, count in slugs.items() if count > 1)
        if repeated:
            raise ValueError(f"offices share a slug: {', '.join(repeated)}")

        # An id is the person: it repeats only where the same person holds
        # different offices one after another.
        by_id: defaultdict[UUID, list[Holder]] = defaultdict(list)
        for holder in self.holders:
            by_id[holder.id].append(holder)
        for id_, rows in by_id.items():
            if len(rows) == 1:
                continue
            if len({row.name for row in rows}) > 1:
                raise ValueError(f"holders share an id: {id_}")
            if len({row.office for row in rows}) < len(rows):
                raise ValueError(f"{rows[0].name}: one row per office, so list terms")
            count, day = most_serving_at_once(rows)
            if count > 1:
                raise ValueError(f"{rows[0].name}: holds two offices on {day}")

        for office in self.offices:
            if office.seats_by_district and office.districts is None:
                raise ValueError(f"{office.slug}: seats_by_district needs districts")
            if office.statewide_seats and office.districts is None:
                raise ValueError(f"{office.slug}: statewide_seats needs districts")

        offices = {office.slug: office for office in self.offices}
        for holder in self.holders:
            office = offices.get(holder.office)
            if office is None:
                raise ValueError(f"{holder.name}: no office {holder.office} here")
            if office.holders_from is not HoldersFrom.CURATED:
                raise ValueError(f"{holder.name}: {office.slug} comes from Open States")
            if holder.party is not None and office.ballot is Ballot.NONPARTISAN:
                raise ValueError(f"{holder.name}: {office.slug} is nonpartisan")
            # A by-district office's statewide seats are the one place a
            # holder of it gives no district.
            if (
                holder.district is None
                and office.districts
                and not office.statewide_seats
            ):
                raise ValueError(
                    f"{holder.name}: give a district exactly when {office.slug}"
                    " is elected by district (or give the office statewide_seats)"
                )
            if holder.district is not None and office.districts is None:
                raise ValueError(
                    f"{holder.name}: give a district exactly when {office.slug}"
                    " is elected by district"
                )
            if holder.next_election_kind is not None and holder.next_election is None:
                raise ValueError(f"{holder.name}: next_election_kind needs a date")

        # A seat can list the person in it and the winner who takes over when
        # the term ends, but never more people serving at once than seats.
        by_seat: defaultdict[tuple[str, str | None], list[Holder]] = defaultdict(list)
        for holder in self.holders:
            by_seat[(holder.office, holder.district)].append(holder)
        for (slug, district), holders in by_seat.items():
            office = offices[slug]
            if office.districts is None:
                seats, where = office.seats, ""
            elif district is None:
                seats, where = office.statewide_seats, " statewide"
            else:
                seats = office.seats_by_district.get(district, office.seats)
                where = f" district {district}"
            count, day = most_serving_at_once(holders)
            if count > seats:
                when = "" if day == date.min else f" on {day}"
                raise ValueError(
                    f"{slug}{where}: {count} holders serving{when} for {seats} seats"
                )
        return self

    @model_validator(mode="after")
    def check_contacts(self) -> Self:
        """Check that each contact's office and person exist, and none repeats."""
        offices = {office.slug: office for office in self.offices}
        holder_ids = {(holder.office, holder.id) for holder in self.holders}
        seen: set[tuple[str, str | UUID | None]] = set()
        for contact in self.contacts:
            office = offices.get(contact.office)
            if office is None:
                raise ValueError(f"contact: no office {contact.office} here")
            person = contact.person
            if isinstance(person, UUID):
                if office.holders_from is not HoldersFrom.CURATED:
                    raise ValueError(
                        f"contact {contact.name}: {office.slug} comes from Open"
                        " States, so name the person by their ocd-person id"
                    )
                if (office.slug, person) not in holder_ids:
                    raise ValueError(
                        f"contact {contact.name}: no {office.slug} holder {person}"
                    )
            elif person is not None and office.holders_from is HoldersFrom.CURATED:
                raise ValueError(
                    f"contact {contact.name}: {office.slug} is curated, so name"
                    " the person by their holder id here"
                )
            if (office.slug, person) in seen:
                who = f" for {contact.name}" if person else ""
                raise ValueError(f"{office.slug} has more than one contact{who}")
            seen.add((office.slug, person))
        return self

    @model_validator(mode="after")
    def check_district_names(self) -> Self:
        """Check that each name belongs to a map in use and is listed once."""
        maps = {office.districts for office in self.offices if office.districts}
        for map_slug, entries in self.district_names.items():
            if map_slug not in maps:
                raise ValueError(f"no office here is elected from {map_slug}")

            names = Counter(entry.name for entry in entries)
            repeated = sorted(name for name, count in names.items() if count > 1)
            if repeated:
                listed = ", ".join(repeated)
                raise ValueError(f"{map_slug} lists {listed} more than once")

            for entry in entries:
                if not entry.codes and entry.note is None:
                    raise ValueError(f"{entry.name}: no district, so give a note")
                if len(set(entry.codes)) != len(entry.codes):
                    raise ValueError(f"{entry.name} lists a code more than once")
        return self

    @model_validator(mode="after")
    def check_other_members(self) -> Self:
        """Check that ex officio seats name offices in this file."""
        slugs = {office.slug for office in self.offices}
        for office in self.offices:
            for member in office.other_members:
                if member.office is not None and member.office not in slugs:
                    raise ValueError(
                        f"{office.slug}: ex officio office {member.office} is not"
                        " in this file"
                    )
                if member.office == office.slug:
                    raise ValueError(f"{office.slug} cannot sit on itself ex officio")
        return self

    @model_validator(mode="after")
    def check_district_parts(self) -> Self:
        """Check that each map's lists cover its districts and never overlap."""
        offices = {office.slug: office for office in self.offices}
        maps = {office.districts for office in self.offices if office.districts}
        state_fips = STATE_FIPS.get(self.state)
        for map_slug, entries in self.district_parts.items():
            if map_slug in CENSUS_MAPS:
                raise ValueError(f"district_parts {map_slug}: Census draws this map")
            if map_slug not in maps:
                raise ValueError(f"no office here is elected from {map_slug}")

            keys = Counter((entry.district, entry.takes_effect_on) for entry in entries)
            for (district, day), count in keys.items():
                if count > 1:
                    when = f" from {day}" if day else ""
                    raise ValueError(
                        f"{map_slug} lists district {district}{when} twice"
                    )

            for entry in entries:
                for code in entry.counties:
                    if code[:2] != state_fips:
                        raise ValueError(
                            f"{map_slug} district {entry.district}: county {code}"
                            f" is not in {self.state}"
                        )
                    if code not in county_codes():
                        raise ValueError(
                            f"{map_slug} district {entry.district}: {code} is not"
                            " a Census county code"
                        )

            # The lists in effect change only on the days entries start, so
            # checking each of those days checks every day.
            starts = sorted({entry.takes_effect_on or date.min for entry in entries})
            for day in starts:
                current: dict[str, DistrictParts] = {}
                for entry in entries:
                    start = entry.takes_effect_on or date.min
                    held = current.get(entry.district)
                    if start <= day and (
                        held is None or start > (held.takes_effect_on or date.min)
                    ):
                        current[entry.district] = entry
                owner: dict[str, str] = {}
                for entry in current.values():
                    parts = entry.counties + entry.house_districts
                    for part in parts + entry.upper_districts:
                        if part in owner:
                            when = "" if day == date.min else f" on {day}"
                            raise ValueError(
                                f"{map_slug}: {part} is in districts {owner[part]}"
                                f" and {entry.district}{when}"
                            )
                        owner[part] = entry.district

            used = {
                holder.district
                for holder in self.holders
                if holder.district and offices[holder.office].districts == map_slug
            }
            missing = sorted(used - {entry.district for entry in entries})
            if missing:
                raise ValueError(
                    f"district_parts {map_slug}: no list for district"
                    f" {', '.join(missing)}"
                )
        return self

    @model_validator(mode="after")
    def check_overrides(self) -> Self:
        """Check that overrides fix Open States legislature seats, never two at once."""
        offices = {office.slug: office for office in self.offices}
        holder_names = {holder.id: holder.name for holder in self.holders}
        # In a district with several seats, the member replaced marks the seat.
        by_seat: defaultdict[tuple[str, str, UUID | None], list[OpenStatesOverride]]
        by_seat = defaultdict(list)
        by_person: defaultdict[UUID, list[OpenStatesOverride]] = defaultdict(list)
        for override in self.openstates_overrides:
            where = f"override {override.office} district {override.district}"
            office = offices.get(override.office)
            if office is None:
                raise ValueError(f"{where}: no office {override.office} here")
            if office.holders_from is not HoldersFrom.OPENSTATES:
                raise ValueError(
                    f"{where}: {office.slug} is curated, so list its holders instead"
                )
            if office.category is not Category.LEGISLATURE:
                raise ValueError(f"{where}: only legislature seats take overrides")
            seats = office.seats_by_district.get(override.district, office.seats)
            if seats > 1 and override.replaces is None:
                raise ValueError(
                    f"{where}: the district has {seats} seats, so give replaces,"
                    " the member whose seat this is"
                )
            if seats == 1 and override.replaces is not None:
                raise ValueError(
                    f"{where}: the district has one seat, so leave replaces out"
                )
            person = override.person
            if person is not None:
                if person.party is not None and office.ballot is Ballot.NONPARTISAN:
                    raise ValueError(f"{where}: {office.slug} is nonpartisan")
                named = holder_names.get(person.id)
                if named is not None and named != person.name:
                    raise ValueError(
                        f"{where}: {person.name} shares an id with {named}"
                    )
                by_person[person.id].append(override)
            seat = (override.office, override.district, override.replaces)
            by_seat[seat].append(override)

        for (slug, district, _), overrides in by_seat.items():
            day = first_overlap(overrides)
            if day is not None:
                raise ValueError(
                    f"{slug} district {district}: two overrides apply on {day}"
                )
        for person_id, overrides in by_person.items():
            day = first_overlap(overrides)
            if day is not None:
                raise ValueError(f"person {person_id}: holds two seats on {day}")
        return self

    @model_validator(mode="after")
    def check_notices(self) -> Self:
        """Check that each notice points at one person or seat here, once each."""
        offices = {office.slug: office for office in self.offices}
        holder_ids = {(holder.office, holder.id) for holder in self.holders}
        held = {(holder.office, holder.district) for holder in self.holders}
        seen: set[tuple[str, str | UUID | None, str | None, NoticeAbout]] = set()
        for notice in self.notices:
            where = f"notice {notice.office}"
            office = offices.get(notice.office)
            if office is None:
                raise ValueError(f"{where}: no office {notice.office} here")

            person, district = notice.person, notice.district
            if isinstance(person, UUID):
                if office.holders_from is not HoldersFrom.CURATED:
                    raise ValueError(
                        f"{where}: {office.slug} comes from Open States, so name"
                        " the person by their ocd-person id"
                    )
                if (office.slug, person) not in holder_ids:
                    raise ValueError(f"{where}: no {office.slug} holder {person}")
            elif person is not None:
                if office.holders_from is HoldersFrom.CURATED:
                    raise ValueError(
                        f"{where}: {office.slug} is curated, so name the person"
                        " by their holder id here"
                    )
            elif district is not None:
                if office.districts is None:
                    raise ValueError(
                        f"{where}: {office.slug} is not elected by district"
                    )
                seats = office.seats_by_district.get(district, office.seats)
                if seats > 1:
                    raise ValueError(
                        f"{where}: district {district} has {seats} seats, so name"
                        " the person"
                    )
                # An Open States office's districts can't be checked here.
                curated = office.holders_from is HoldersFrom.CURATED
                if curated and (office.slug, district) not in held:
                    raise ValueError(
                        f"{where}: no {office.slug} holder in district {district}"
                    )
            elif office.districts is not None:
                raise ValueError(f"{where}: give a person or a district")
            elif office.seats > 1:
                raise ValueError(
                    f"{where}: give a person, since the office has {office.seats} seats"
                )

            key = (office.slug, person, district, notice.about)
            if key in seen:
                who = f" district {district}" if district else ""
                who = f" person {person}" if person else who
                raise ValueError(
                    f"{office.slug}{who} has more than one {notice.about} notice"
                )
            seen.add(key)
        return self

    @model_validator(mode="after")
    def check_district_maps(self) -> Self:
        """Check that map files belong to a body's own map, dated once each."""
        offices = {office.slug: office for office in self.offices}
        maps = {office.districts for office in self.offices if office.districts}
        for map_slug, entries in self.district_maps.items():
            if map_slug in CENSUS_MAPS:
                raise ValueError(f"district_maps {map_slug}: Census draws this map")
            if map_slug not in maps:
                raise ValueError(f"no office here is elected from {map_slug}")
            if map_slug in self.district_parts:
                raise ValueError(
                    f"{map_slug}: give district_parts or district_maps, not both"
                )
            days = Counter(entry.takes_effect_on for entry in entries)
            for day, count in days.items():
                if count > 1:
                    when = f" from {day}" if day else ""
                    raise ValueError(
                        f"district_maps {map_slug} lists a map{when} twice"
                    )
            # The file holds whole-number codes, so holders must write them so.
            for holder in self.holders:
                if offices[holder.office].districts != map_slug:
                    continue
                if holder.district is not None and not re.fullmatch(
                    r"[1-9][0-9]*", holder.district
                ):
                    raise ValueError(
                        f"{holder.name}: district {holder.district} is not a whole"
                        f" number written unpadded, as the {map_slug} map file holds"
                    )
        return self

    @model_validator(mode="after")
    def check_photos(self) -> Self:
        """Check that photo terms name offices here, and each photo is covered.

        A photo counts only when its image file's own host is listed for the
        office: a covered page may show an image from elsewhere that its terms
        do not reach.
        """
        slugs = {office.slug for office in self.offices}
        covered: dict[tuple[str, str], PhotoTerms] = {}
        for terms in self.photo_terms:
            for slug in terms.offices:
                if slug not in slugs:
                    raise ValueError(f"photo_terms: no office {slug} here")
                for host in terms.hosts:
                    if (host, slug) in covered:
                        raise ValueError(
                            f"photo_terms: {host} is listed twice for {slug}"
                        )
                    covered[(host, slug)] = terms

        for holder in self.holders:
            if holder.photo is None:
                continue
            # The image file's own host must be covered: a covered page may
            # show an image from elsewhere that its terms do not reach.
            host = urlsplit(holder.photo.url).hostname
            if (host, holder.office) not in covered:
                raise ValueError(
                    f"{holder.name}: no photo_terms for {holder.office} cover {host}"
                )

        offices = {office.slug: office for office in self.offices}
        seen: set[tuple[str, str]] = set()
        for photo in self.photos:
            who = f"photo of {photo.person}"
            office = offices.get(photo.office)
            if office is None:
                raise ValueError(f"{who}: no office {photo.office} here")
            if office.holders_from is HoldersFrom.CURATED:
                raise ValueError(
                    f"{who}: {photo.office} is curated, so give the holder a photo"
                )
            if (photo.office, photo.person) in seen:
                raise ValueError(f"{who}: listed twice for {photo.office}")
            seen.add((photo.office, photo.person))
            host = urlsplit(photo.url).hostname
            if (host, photo.office) not in covered:
                raise ValueError(
                    f"{who}: no photo_terms for {photo.office} cover {host}"
                )
        return self
