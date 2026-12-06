"""Write one state's findings as the body of its GitHub issue."""

from datetime import date

from tools.source_check.gaps import Empty, Gap
from tools.source_check.known import KnownFinding

LABEL = "source-check"


def issue_title(state: str) -> str:
    """Return the title of a state's issue, which is also how runs find it again."""
    return f"Source check: {state}"


def issue_body(
    state: str,
    gaps: list[Gap],
    empty: list[Empty],
    today: date,
    window_days: int,
    muted: list[KnownFinding] | None = None,
    to_remove: list[tuple[KnownFinding, str]] | None = None,
) -> str:
    """Return the issue body: what to look at, with the file to fix."""
    lines = [
        f"Findings for {state} from the source check run on {today}.",
        (
            "Each one is a lead: confirm it on an official source before changing"
            f" `data/{state.lower()}.yaml`. This issue is rewritten on every run"
            " and closes itself once the state comes back clean."
        ),
        "",
    ]
    if gaps:
        lines += [f"## Seats going empty in the next {window_days} days", ""]
        for gap in gaps:
            where = f", district {gap.district}" if gap.district else ""
            people = " and ".join(gap.leaving)
            verb = "leaves" if len(gap.leaving) == 1 else "leave"
            lines.append(
                f"- **{gap.title}** (`{gap.office}`{where}) on {gap.day}: {people}"
                f" {verb} and nobody takes over ({gap.serving_before} serving"
                f" the day before, {gap.serving_after} that day)."
            )
        lines.append("")
    if empty:
        lines += ["## Curated offices with nobody serving today", ""]
        lines += [f"- **{item.title}** (`{item.office}`)" for item in empty]
        lines.append("")
    if to_remove:
        lines += ["## Entries in tools/source_check/known.yaml to fix", ""]
        for entry, why in to_remove:
            lines.append(
                f"- `{entry.office}` ({entry.kind}, until {entry.until}): {why}"
            )
        lines.append("")
    if muted:
        lines += ["## Muted as known", ""]
        for entry in muted:
            lines.append(
                f"- `{entry.office}` ({entry.kind}) until {entry.until}: {entry.reason}"
            )
        lines.append("")
    return "\n".join(lines)
