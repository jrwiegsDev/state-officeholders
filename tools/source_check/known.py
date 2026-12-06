"""Findings Joe has accepted, muted until a day each entry names.

The entries live in known.yaml beside this file and change only through a
reviewed pull request, each with a reason and a source. A muted finding
comes back on its `until` day, and an entry that no longer matches any
finding is reported so it can be removed.
"""

from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

from state_officeholders.models import HttpsUrl, Postal, Slug, StateFile, Text
from tools.source_check.gaps import Empty, Gap

KNOWN_PATH = Path(__file__).with_name("known.yaml")


class KnownFinding(BaseModel):
    """One accepted finding."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    state: Postal
    office: Slug
    kind: Literal["gap", "empty"]
    # Only for an office elected by district, to mute one district's gap.
    district: Text | None = None
    # Muted up to, not including, this day.
    until: date
    reason: Text
    source: HttpsUrl = Field(description="the page that shows why it is expected")


@dataclass
class Sorted:
    """One state's findings after the known entries are applied."""

    gaps: list[Gap] = field(default_factory=list)
    empty: list[Empty] = field(default_factory=list)
    muted: list[KnownFinding] = field(default_factory=list)
    # Entries to remove or renew, each with the reason.
    to_remove: list[tuple[KnownFinding, str]] = field(default_factory=list)


def load_known(path: Path = KNOWN_PATH) -> list[KnownFinding]:
    """Read the known findings; an empty file means none."""
    with path.open(encoding="utf-8") as file:
        data = yaml.safe_load(file) or []
    return [KnownFinding.model_validate(entry) for entry in data]


def known_problems(
    known: list[KnownFinding], state_files: dict[str, StateFile]
) -> list[str]:
    """Return each entry that names a state or office that does not exist."""
    found = []
    for entry in known:
        state_file = state_files.get(entry.state)
        if state_file is None:
            found.append(f"known.yaml: no state file for {entry.state}")
            continue
        offices = {office.slug: office for office in state_file.offices}
        office = offices.get(entry.office)
        if office is None:
            found.append(f"known.yaml: {entry.state} has no office {entry.office}")
        elif entry.district is not None and office.districts is None:
            found.append(
                f"known.yaml: {entry.state} {entry.office} is not elected by district"
            )
    return found


def _matches(entry: KnownFinding, finding: Gap | Empty) -> bool:
    if isinstance(finding, Gap):
        return (
            entry.kind == "gap"
            and entry.office == finding.office
            and entry.district == finding.district
        )
    return entry.kind == "empty" and entry.office == finding.office


def apply_known(
    state: str,
    gaps: list[Gap],
    empty: list[Empty],
    known: list[KnownFinding],
    today: date,
) -> Sorted:
    """Split a state's findings into shown and muted, and list stale entries."""
    result = Sorted()
    entries = [entry for entry in known if entry.state == state]
    active = [entry for entry in entries if today < entry.until]
    for entry in entries:
        if entry not in active:
            result.to_remove.append(
                (entry, f"expired on {entry.until}: remove or renew")
            )

    used: set[KnownFinding] = set()
    for gap in gaps:
        match = next((e for e in active if _matches(e, gap)), None)
        if match is None:
            result.gaps.append(gap)
        else:
            used.add(match)
    for item in empty:
        match = next((e for e in active if _matches(e, item)), None)
        if match is None:
            result.empty.append(item)
        else:
            used.add(match)

    result.muted = [entry for entry in active if entry in used]
    for entry in active:
        if entry not in used:
            result.to_remove.append((entry, "matches no finding now: remove it"))
    return result
