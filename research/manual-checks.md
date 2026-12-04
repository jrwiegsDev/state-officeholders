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
| 2026-12-03 | IL | Secretary of State: who holds the office (expected: Alexi Giannoulias), the date the term began and the date it ends, the official site, what the office does, and a resident action link (such as driver or vehicle services). Open States lists no current holder, so the office is now `holders_from: curated` | https://www.ilsos.gov/ | HTTP 403 (refused); a second try timed out with no answer. The state portal https://www.illinois.gov/ allows tools but has no sitemap to find an officers page |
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
| 2026-12-03 | IL | General Assembly elected on a partisan ballot, first tried at the Election Code's old address (HTTP 404) | Found at its new address through https://ilga.gov/Legislation/ILCS/Chapters (Chapter 10, Elections; Election Code; Article 7): Sec. 7-1 puts the nomination of "all elective State ... officers ... by all political parties" under the primary article, and Sec. 7-56.1 names "any candidate for State office, including State Senator and Representative in the General Assembly, whose name appeared upon the primary ballot". Both offices added to `data/il.yaml` |

## Checked by hand

| Checked | State | Fact | Source | Checked by | Quoted text |
|---|---|---|---|---|---|
