"""The shape of a state file: its offices, the holders Open States lacks, and district names.

Every file in data/ is read into a StateFile. A file that breaks a rule fails
validation, and the error names the file, the field and the reason.
"""

from collections import Counter, defaultdict
from collections.abc import Iterable
from datetime import date
from enum import StrEnum
from typing import Annotated, Self
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator

# Text that must match a pattern.
Postal = Annotated[str, Field(pattern=r"^[A-Z]{2}$")]
Slug = Annotated[str, Field(pattern=r"^[a-z][a-z0-9-]*$")]
HttpsUrl = Annotated[str, Field(pattern=r"^https://\S+$")]
Text = Annotated[str, Field(min_length=1)]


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


class Strict(BaseModel):
    """A misspelled or unknown field is an error instead of being ignored."""

    model_config = ConfigDict(extra="forbid", frozen=True)


class ActionLink(Strict):
    """An official page where a resident can do something about the office."""

    label: Text
    url: HttpsUrl


class Office(Strict):
    """One elected office in the state."""

    slug: Slug
    title: Text
    category: Category
    # Seats in each district, or in total when the office is statewide.
    seats: int = Field(ge=1)
    # The map that splits the office into districts; None means statewide.
    districts: Slug | None = None
    # Districts that elect a different number of seats, by district code.
    seats_by_district: dict[Text, Annotated[int, Field(ge=1)]] = {}
    ballot: Ballot
    selection: Selection
    term_years: int = Field(ge=1, le=15)
    holders_from: HoldersFrom
    sources: list[HttpsUrl] = Field(min_length=1)
    actions: list[ActionLink] = []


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
    # The first day of the term this row covers. A row whose term has not
    # begun is a holder-elect, shown only from this day. Leave it out when no
    # official source gives it; the row is then taken as already serving.
    term_began_on: date | None = None
    term_ends_on: date | None = None
    next_election: date | None = None
    # A sitting judge may face a yes-or-no retention vote where an open seat
    # would be contested, so the kind belongs to the person, not the office.
    next_election_kind: Selection | None = None
    sources: list[HttpsUrl] = Field(min_length=1)

    @model_validator(mode="after")
    def check_dates_in_order(self) -> Self:
        """Check that the person took office, began the term and ends it in order."""
        took, began, ends = self.took_office_on, self.term_began_on, self.term_ends_on
        if took and began and took > began:
            raise ValueError(f"{self.name}: took_office_on is after term_began_on")
        if began and ends and began >= ends:
            raise ValueError(f"{self.name}: term_began_on is not before term_ends_on")
        if took and ends and took >= ends:
            raise ValueError(f"{self.name}: took_office_on is not before term_ends_on")
        return self


def most_serving_at_once(holders: Iterable[Holder]) -> tuple[int, date]:
    """Return the most holders serving on one day, and the first such day.

    A holder serves from term_began_on up to, not including, term_ends_on, so
    one term can end on the day the next begins. A missing start counts as
    long ago and a missing end as far off. The most people serve at once on
    the day some term begins, so only those days need counting.
    """
    terms = [
        (holder.term_began_on or date.min, holder.term_ends_on or date.max)
        for holder in holders
    ]
    most, first_day = 0, date.min
    for day in sorted({began for began, _ in terms}):
        serving = sum(began <= day < ends for began, ends in terms)
        if serving > most:
            most, first_day = serving, day
    return most, first_day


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


class StateFile(Strict):
    """Everything in one state's file."""

    state: Postal
    offices: list[Office] = Field(min_length=1)
    holders: list[Holder] = []
    # Districts whose names are not plain numbers, by map ("upper", "lower").
    district_names: dict[Slug, list[DistrictName]] = {}

    @model_validator(mode="after")
    def check_across_fields(self) -> Self:
        """Check the rules that involve more than one field."""
        slugs = Counter(office.slug for office in self.offices)
        repeated = sorted(slug for slug, count in slugs.items() if count > 1)
        if repeated:
            raise ValueError(f"offices share a slug: {', '.join(repeated)}")

        ids = Counter(holder.id for holder in self.holders)
        repeated_ids = sorted(str(id_) for id_, count in ids.items() if count > 1)
        if repeated_ids:
            raise ValueError(f"holders share an id: {', '.join(repeated_ids)}")

        for office in self.offices:
            if office.seats_by_district and office.districts is None:
                raise ValueError(f"{office.slug}: seats_by_district needs districts")

        offices = {office.slug: office for office in self.offices}
        for holder in self.holders:
            office = offices.get(holder.office)
            if office is None:
                raise ValueError(f"{holder.name}: no office {holder.office} here")
            if office.holders_from is not HoldersFrom.CURATED:
                raise ValueError(f"{holder.name}: {office.slug} comes from Open States")
            if holder.party is not None and office.ballot is Ballot.NONPARTISAN:
                raise ValueError(f"{holder.name}: {office.slug} is nonpartisan")
            if (holder.district is None) != (office.districts is None):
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
            seats = office.seats_by_district.get(district or "", office.seats)
            count, day = most_serving_at_once(holders)
            if count > seats:
                where = f" district {district}" if district else ""
                when = "" if day == date.min else f" on {day}"
                raise ValueError(
                    f"{slug}{where}: {count} holders serving{when} for {seats} seats"
                )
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
