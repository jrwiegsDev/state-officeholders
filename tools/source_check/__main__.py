"""Run the source check over every state file.

uv run python -m tools.source_check --dry-run     # print, touch nothing
uv run python -m tools.source_check               # open, edit, close issues
"""

import argparse
import sys
from datetime import UTC, date, datetime

from state_officeholders.validate import DATA_DIR, load
from tools.source_check import issues
from tools.source_check.gaps import find_empty, find_gaps
from tools.source_check.known import apply_known, known_problems, load_known
from tools.source_check.report import issue_body, issue_title

WINDOW_DAYS = 45  # Joe, 2026-12-06: a month's warning plus a week's slack


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="print, touch nothing")
    parser.add_argument("--today", type=date.fromisoformat, help="default: today, UTC")
    parser.add_argument("--window", type=int, default=WINDOW_DAYS, help="days ahead")
    args = parser.parse_args()
    today = args.today or datetime.now(UTC).date()

    state_files = {}
    for path in sorted(DATA_DIR.glob("*.yaml")):
        state_file = load(path)
        state_files[state_file.state] = state_file
    known = load_known()
    problems = known_problems(known, state_files)
    if problems:
        sys.exit("\n".join(problems))

    bodies, muted = {}, 0
    for state, state_file in state_files.items():
        found = apply_known(
            state,
            find_gaps(state_file, today, args.window),
            find_empty(state_file, today),
            known,
            today,
        )
        muted += len(found.muted)
        if found.gaps or found.empty or found.to_remove:
            bodies[state] = issue_body(
                state,
                found.gaps,
                found.empty,
                today,
                args.window,
                found.muted,
                found.to_remove,
            )
    print(f"{muted} findings muted by tools/source_check/known.yaml")

    if args.dry_run:
        for state, body in bodies.items():
            print(f"# {issue_title(state)}\n\n{body}")
        print(f"{len(bodies)} states with findings (dry run: no issues touched)")
        return

    actions = issues.plan(issues.open_issues(), bodies)
    issues.apply(actions)
    for action in actions:
        print(f"{action.kind}: {action.title}")


if __name__ == "__main__":
    main()
