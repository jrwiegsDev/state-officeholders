"""The shape of a state file: its elected offices, and who holds the ones Open States lacks.

Every file in data/ is read into a StateFile. A file that breaks a rule fails
validation, and the error names the file, the field and the reason.
"""

from collections import Counter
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
    partisan: bool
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
    started_on: date
    term_ends_on: date | None = None
    next_election: date | None = None
    # A sitting judge may face a yes-or-no retention vote where an open seat
    # would be contested, so the kind belongs to the person, not the office.
    next_election_kind: Selection | None = None
    sources: list[HttpsUrl] = Field(min_length=1)


class StateFile(Strict):
    """Everything in one state's file."""

    state: Postal
    offices: list[Office] = Field(min_length=1)
    holders: list[Holder] = []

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
            if holder.party is not None and not office.partisan:
                raise ValueError(f"{holder.name}: {office.slug} is nonpartisan")
            if (holder.district is None) != (office.districts is None):
                raise ValueError(
                    f"{holder.name}: give a district exactly when {office.slug}"
                    " is elected by district"
                )
            if holder.next_election_kind is not None and holder.next_election is None:
                raise ValueError(f"{holder.name}: next_election_kind needs a date")

        filled = Counter((holder.office, holder.district) for holder in self.holders)
        for (slug, district), count in filled.items():
            office = offices[slug]
            seats = office.seats_by_district.get(district or "", office.seats)
            if count > seats:
                where = f" district {district}" if district else ""
                raise ValueError(f"{slug}{where}: {count} holders for {seats} seats")
        return self
