# state-officeholders

Every elected state office in the United States, how it is chosen, and who holds it. One file per state, each fact tied to an official source, in the public domain.

[![CI](https://github.com/jrwiegsDev/state-officeholders/actions/workflows/ci.yml/badge.svg)](https://github.com/jrwiegsDev/state-officeholders/actions/workflows/ci.yml)

## Why

The same title carries very different power from one state to the next, and some of the most powerful offices have names that hide what they do. Texas elects a Railroad Commission that oversees its oil and natural gas industry and pipelines, and no longer any railroads; Illinois elects its Supreme Court justices by district. Data on state legislators is easy to find ([Open States](https://open.pluralpolicy.com/) publishes it for every state). The rest of the elected state offices, such as treasurers, comptrollers, commissions, courts and boards, is scattered across hundreds of official sites, some of which turn away automated tools. This repository gathers it by hand, with a source for every fact.

It is built for [DoPolitics](https://dopolitics.org), which shows a person their elected officials from their street address, and is open for anyone to use.

## What is in it

`data/<state>.yaml` holds one state, named by its postal code (`al.yaml`, `ca.yaml`). Each file lists:

- **Offices:** every elected office, with its title, its category (`legislature`, `statewide`, `commission`, `court` or `board`), its number of seats, whether it is elected statewide or by district, how candidates reach the ballot (`party-nominated`, a `top-two` or `top-four` primary, an open `majority-top-two` primary whose runoff is needed only without a majority, or `nonpartisan`), whether voters choose in a contested election or a yes-or-no retention vote, its term length, and official pages where a resident can act (file a complaint, find unclaimed money).
- **Holders:** the people in the offices that Open States does not cover, each with an id that stands for the person (kept across terms and offices), the day they took office, the terms they serve (the current one, and the next once a re-election is certified), their next election, and sources. A certified winner who has not yet taken office is listed beside the person they replace, as a row whose first term begins on a later day; a site using the data shows each row only while one of its terms is running.
- **Contacts:** official government contacts (email, phone, website or contact form) that correct or fill in Open States', for whoever holds an office or for one person, each shown on the official page it cites. A site uses a person's entry first, then the office's, then Open States, field by field. Personal, campaign and party caucus addresses are left out; where a person has no government contact, nothing is listed and Open States' stands.
- **District names:** where Open States names a legislative district with something other than a plain number, which Census map districts the name stands for. Massachusetts writes "First Essex"; a New Hampshire floterial district sits over several base districts; an Idaho seat letter such as `10A` means District 10, Seat A; a seat with no district on the map, such as a nonvoting tribal seat, says why.
- **District parts:** for a court or commission elected by district, the counties each district is made of (by Census county code, checked against the Census Bureau's 2026 county list in `state_officeholders/counties.txt`), or the state House districts for Montana's Public Service Commission, with the state's name for the district and the day each list takes effect, so a map can be built without a shapefile. A map that splits a county has no lists.
- **District maps:** for a body elected from its own map that splits counties (so district parts cannot describe it), the official map file: a zipped shapefile on a state host, the attribute holding each district's number, the shapefile's name inside the zip when there are several, the day the map takes effect (a redistricting adds a dated entry), the state's names for the districts where the law gives them, and the official page that offers the file, with the quoted sentence.
- **Photo terms and photos:** the official sites whose own terms let a public website show their officeholder photos (stated public domain, a named open license, or a permission whose conditions a free civic website meets), each with the hosts its photos are served from, the offices covered, the license or conditions, flags for noncommercial-only and no-alterations terms, any required credit, any email address the terms ask reusers to show, and the terms page with the granting sentence. A site that reserves its rights or says nothing is left out. Where the terms name photos outright, any image on those hosts for those offices counts; otherwise each official portrait is listed: on a holder (`photo`) or, for a person in an Open States office, in `photos` by `ocd-person` id. Research notes for every state are kept outside the repository; the states with entries so far are listed under Status.
- **Open States overrides:** legislature seats where Open States lags or is wrong, each marked `vacant` or naming the person who holds it (with an Open States id where the person has a file, and any phone, office address, email, website or contact form the official roster prints), from a `since` day up to an optional `until` day, with the official page and the quoted sentence that settles it. A site applies them on top of Open States: in force, an override replaces whoever Open States lists in that seat. Where a district has several seats, `replaces` gives the Open States id of the member whose seat it is, and the district's other members stay. A member who moved from one seat to another needs an override in each.
- **Notices:** contact details known to be out of date that no official source corrects yet, for one person, one seat, or an office with a single seat, each with the day it was last checked, the day to look again, and the official page and quoted sentence that shows the detail is wrong. A site uses one to tell its readers so beside the detail, in its own words. A notice stays until the detail is corrected. No file has one yet.

Legislators and governors, and in most states the lieutenant governor and attorney general, are marked `holders_from: openstates`: their holders come from Open States, so they are not repeated here. Where Open States has no current holder for an office (it lists no Illinois Secretary of State), or lags behind a change of holder (it ends Alaska's Governor's term on 2026-12-07 with no successor), the office is marked `holders_from: curated` and its holders are listed in the file, so the data here stays current.

## Sources

Every office and every holder lists at least one source, and only official sources count: the office's own site, the legislature, the secretary of state or election authority, the state's courts, or the state's constitution and statutes. The files quote the sentence that states each fact in a comment beside it.

Some official sites refuse automated requests or ask tools not to fetch them in their `robots.txt`. Those facts are not skipped: they are listed in [research/manual-checks.md](research/manual-checks.md), checked by a person in a browser, and recorded with the page as the source and a note of who checked it and when.

[research/patterns.md](research/patterns.md) collects what each state has taught: a checklist to run for every state, where facts are usually found, how official sites behave, and the edge cases the data has to capture.

## The rules a file must follow

The rules live in `state_officeholders/models.py` ([Pydantic](https://docs.pydantic.dev/) models). Among them: no unknown or misspelled fields, `https` links only, no two offices with the same slug, a district on a holder exactly when the office is elected by district (except in a seat the office lists under `statewide_seats`, such as Nebraska's Chief Justice beside six district judges), no more holders serving on any one day than a district, or the statewide seats, have seats, terms in order without overlaps, starting on or after the day the person took office, an id shared only by one person's rows in different offices, held one after another, no party on a holder of an office with a nonpartisan ballot, a contact for an office in the file with at least one way to reach it, a valid email address, an Open States id (`ocd-person/...`) for a person in an Open States office and a holder id for one in a curated office, with a name, one contact per office or person, district names only for a map an office in the file is elected from, each name listed once, a note on any seat with no district, district parts only for a court's or commission's map, made of counties of that state with real Census codes or of House districts, with no county in two districts on the same day and a list for every district a holder sits in, photo terms only for offices in the file (each host listed once per office, an open license with its name, a permission with its conditions), and a holder's photo, or a `photos` entry for a person in an Open States office (by `ocd-person` id, one per office and person), only when the image file's own host is listed in photo terms for that office, district maps only for a map an office in the file is elected from, never a Census map or one with district parts, one per map and day, with holders on such a body giving whole-number districts written unpadded, and overrides only for legislature seats of offices whose holders come from Open States, a holder override with its person and a vacant one with none, never two overrides of one seat on the same day, the member replaced named exactly where a district has several seats, and one person in one seat at a time, and a notice only for a person or a seat of an office in the file, never both (neither only for an office with one seat and no districts, a person where a district has several seats, and for a curated office a district one of its holders sits in), looked at again after the day it was checked, checked no earlier than its sources were read, and one per person or seat.

The same rules are published as a JSON Schema in [`schema/state.schema.json`](schema/state.schema.json), for checking the files from any language.

## Checking the files

Requires [uv](https://docs.astral.sh/uv/).

```
uv sync
uv run python -m state_officeholders.validate
```

The validator prints each problem with its file, field and reason, and exits with an error if there is one. After changing `models.py`, regenerate the schema:

```
uv run python -m state_officeholders.validate --write-schema
```

Tests, the linter, the formatter check and the type checker:

```
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run ty check
```

`uv run pre-commit install` runs the checks and the validator before each commit. CI runs all of them on every pull request.

## Source check

A GitHub Actions workflow (`.github/workflows/source-check.yml`, run by hand from the Actions tab) reads every state file and reports what a person should look at: a curated seat whose term ends in the next 45 days with nobody taking over, and a curated office with nobody serving today. It keeps one issue per state with findings (label `source-check`), rewrites it on each run and closes it when the state comes back clean. It never edits a state file. Its token can only read the code and manage issues. Expected findings can be muted in `tools/source_check/known.yaml` (changed only by a reviewed pull request), each with a reason, an official source and an `until` day when it comes back; an entry that no longer matches any finding is reported for removal. Comparisons with Open States and Wikidata come next.

```sh
uv run python -m tools.source_check --dry-run   # print the findings, touch no issues
```

## Status

Started in December 2026. All 50 states have their statewide executive offices and both chambers of each legislature (pass 1), and their elected commissions and courts of last resort (pass 2); the winners of Texas's governor and lieutenant governor races follow once its Legislature canvasses them in January 2027. Elected boards (pass 3) have been researched in every state: 14 states elect some, and Colorado's two are in so far. 68 legislature seats in ten states are corrected where Open States lags. Photo terms are in for California, Connecticut, Michigan, New Jersey, New York, North Carolina, North Dakota, South Dakota, Utah and Washington; in the other states, the official photo sites reserve their rights, say nothing, or are closed to tools. The facts still waiting on a hand check are listed in [research/manual-checks.md](research/manual-checks.md).

## What's next

Known issues and planned work are tracked as GitHub Issues: [known issues](https://github.com/jrwiegsDev/state-officeholders/issues?q=is%3Aopen+label%3Aknown-issue) and the [v2.0 milestone](https://github.com/jrwiegsDev/state-officeholders/milestone/1). Next up: [elected boards in Kansas, Massachusetts, Michigan and Hawaii](https://github.com/jrwiegsDev/state-officeholders/issues/79), then [the boards elected from their own maps](https://github.com/jrwiegsDev/state-officeholders/issues/80), and [a comparison of the data with Open States and Wikidata](https://github.com/jrwiegsDev/state-officeholders/issues/82).

## License

Public domain under [CC0 1.0](LICENSE): copy, change and use the data for any purpose, without asking.
