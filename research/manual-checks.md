# Facts to check by hand

Some official pages refuse automated requests, fail to load for software, or ask tools not to fetch them in their `robots.txt`. Those facts are not skipped: each one is listed here, a person opens the page in a browser, and the fact goes into the data with that page as its source and a note of who checked it and when.

How to use this list:

1. Open the page in a browser (or find the same fact on another official page of the same office).
2. Copy the sentence that states the fact, or take a screenshot.
3. Record the fact in the state's file in `data/`, with the page as its source, and move the row below to **Checked by hand**, with the date, who checked it, and the quoted sentence.

Only official sources count: the office's own site, the legislature, the secretary of state or election authority, the state's courts, or the state constitution and statutes.

## To check

| Added | State | What is needed | Page that refused | How it refused |
|---|---|---|---|---|
| 2026-12-03 | IL | General Assembly (State Senate, State House): elected on a partisan ballot (party primaries), from the Election Code or the State Board of Elections; then add both offices to `data/il.yaml` (59 Senate districts, 4-4-2 terms; 118 House districts, 2-year terms, per Constitution Art. IV, already read) | https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=001000050K7-1 | HTTP 404 since the site's redesign (find the Election Code's new address); the State Board of Elections site is closed to tools (row below) |
| 2026-12-03 | IL | Secretary of State: official site, what the office does, a resident action link (such as driver or vehicle services) | https://www.ilsos.gov/ | HTTP 403 (refused) |
| 2026-12-03 | TX | Attorney General: elected, term length, official site, consumer complaint link | https://www.texasattorneygeneral.gov/ | HTTP 402 (refused) |
| 2026-12-03 | TX | Constitution: Article IV (executive offices, terms) and Article V (courts) | https://statutes.capitol.texas.gov/Docs/CN/htm/CN.4.htm and https://statutes.capitol.texas.gov/Docs/CN/htm/CN.5.htm | The page loads only its menus for software; the text appears only in a browser |
| 2026-12-03 | TX | State Board of Education: 15 districts, partisan, term length, official page | https://tea.texas.gov/about-tea/governance/state-board-of-education | HTTP 404 (page moved; find its current address) |
| 2026-12-03 | IL | Every elected office's term length, partisan ballot and retention rules, from the election authority's candidate guide or offices list | https://www.elections.il.gov/ | `robots.txt` asks all automated tools not to fetch any page (`Disallow: /`), so it was not fetched |
| 2026-12-03 | TX | Comptroller of Public Accounts: an official page describing what the office does | https://comptroller.texas.gov/ | `robots.txt` asks tools not to fetch any page below the home page (`Disallow: /*/`) |
| 2026-12-03 | TX | Secretary of State is appointed, not elected (so it is left out of the elected offices); the 2026 candidate guide calls the office "the chief election officer" but does not say how it is filled | https://statutes.capitol.texas.gov/Docs/CN/htm/CN.4.htm | Same menu-only page as the constitution row above |
| 2026-12-03 | TX | Senate: number of districts (31 expected) stated on an official Texas page | https://www.sos.texas.gov/elections/candidates-guide-2026 | Not a refusal: the guide lists the 16 seats up in 2026, not the total |

## Settled another way

| Settled | State | Question | How |
|---|---|---|---|
| 2026-12-03 | IL | Constitution text (legislature, executive, courts), first tried at ilga.gov | The automated tool hit a certificate error, but the page loads normally; the constitution now lives at https://lrb.ilga.gov/Commission/lrb/conmain.htm and was read there |
| 2026-12-03 | TX | Which unclaimed property site is official | https://claimittexas.org/ redirects to https://www.claimittexas.gov/ |

## Checked by hand

| Checked | State | Fact | Source | Checked by | Quoted text |
|---|---|---|---|---|---|
