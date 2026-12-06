"""Find seats about to go empty, and curated offices with nobody listed today."""

from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta

from state_officeholders.models import Holder, HoldersFrom, StateFile

ONE_DAY = timedelta(days=1)


@dataclass(frozen=True)
class Gap:
    """A day when fewer people serve in an office (or one district) than the day before."""

    office: str
    title: str
    district: str | None
    day: date
    leaving: tuple[str, ...]
    serving_before: int
    serving_after: int


@dataclass(frozen=True)
class Empty:
    """A curated office with nobody serving today."""

    office: str
    title: str


def serving(holders: list[Holder], day: date) -> int:
    """Return how many of the holders serve on the given day."""
    return sum(holder.serving_on(day) for holder in holders)


def find_gaps(state_file: StateFile, today: date, window_days: int) -> list[Gap]:
    """Return each day in the window when a curated seat loses its holder.

    A term ending is a gap only when nobody takes over: the count of people
    serving drops from one day to the next. That also works for offices whose
    seats carry no labels, such as Ohio's associate justices.
    """
    last_day = today + timedelta(days=window_days)
    curated = {
        office.slug: office
        for office in state_file.offices
        if office.holders_from is HoldersFrom.CURATED
    }
    groups: defaultdict[tuple[str, str | None], list[Holder]] = defaultdict(list)
    for holder in state_file.holders:
        if holder.office in curated:
            groups[(holder.office, holder.district)].append(holder)

    gaps = []
    for (slug, district), holders in sorted(
        groups.items(), key=lambda item: (item[0][0], item[0][1] or "")
    ):
        ends = {end for holder in holders for _, end in holder.spans()}
        for day in sorted(end for end in ends if today < end <= last_day):
            before = serving(holders, day - ONE_DAY)
            after = serving(holders, day)
            if after < before:
                leaving = tuple(
                    sorted(
                        holder.name
                        for holder in holders
                        if holder.serving_on(day - ONE_DAY)
                        and not holder.serving_on(day)
                    )
                )
                gaps.append(
                    Gap(
                        slug, curated[slug].title, district, day, leaving, before, after
                    )
                )
    return gaps


def find_empty(state_file: StateFile, today: date) -> list[Empty]:
    """Return each curated office with no holder serving today."""
    found = []
    for office in state_file.offices:
        if office.holders_from is not HoldersFrom.CURATED:
            continue
        holders = [h for h in state_file.holders if h.office == office.slug]
        if serving(holders, today) == 0:
            found.append(Empty(office.slug, office.title))
    return found
