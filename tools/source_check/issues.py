"""Open, rewrite and close the per-state issues through the gh command."""

import json
import subprocess
from dataclasses import dataclass

from tools.source_check.report import LABEL, issue_title


@dataclass(frozen=True)
class Action:
    """One change to make on GitHub."""

    kind: str  # "create", "edit" or "close"
    title: str
    number: int | None = None
    body: str | None = None


def plan(existing: dict[str, int], bodies: dict[str, str]) -> list[Action]:
    """Return the changes that make the open issues match the findings.

    existing maps each open issue's title to its number; bodies maps each
    state with findings to its issue body.
    """
    actions = []
    for state, body in sorted(bodies.items()):
        title = issue_title(state)
        if title in existing:
            actions.append(Action("edit", title, existing[title], body))
        else:
            actions.append(Action("create", title, body=body))
    wanted = {issue_title(state) for state in bodies}
    for title, number in sorted(existing.items()):
        if title not in wanted:
            actions.append(Action("close", title, number))
    return actions


def gh(*args: str, stdin: str | None = None) -> str:
    """Run gh with the arguments and return what it prints."""
    result = subprocess.run(
        ["gh", *args], input=stdin, capture_output=True, text=True, check=True
    )
    return result.stdout


def open_issues() -> dict[str, int]:
    """Return the open source-check issues, title to number."""
    found = json.loads(
        gh("issue", "list", "--label", LABEL, "--state", "open",
           "--json", "number,title", "--limit", "200")
    )  # fmt: skip
    return {issue["title"]: issue["number"] for issue in found}


def apply(actions: list[Action]) -> None:
    """Make each change on GitHub."""
    for action in actions:
        if action.kind == "create":
            gh("issue", "create", "--title", action.title, "--label", LABEL,
               "--body-file", "-", stdin=action.body)  # fmt: skip
        elif action.kind == "edit":
            gh("issue", "edit", str(action.number), "--body-file", "-",
               stdin=action.body)  # fmt: skip
        else:
            gh("issue", "close", str(action.number), "--comment",
               "The latest source check found nothing for this state.")  # fmt: skip
