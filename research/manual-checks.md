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
| 2026-12-04 | AL | Certified 2026 general election results. The statewide figures (including the Agriculture Commissioner's, used in `data/al.yaml`) were read in a rendered page; a person may re-confirm them. The State Board of Education pages (31-34 of 206) are still unread | https://www.sos.alabama.gov/sites/default/files/election-2026/2026StateCertificationofGeneralElectionResults-Canvassing.pdf | Scanned PDF of 220 pages with no text layer; tools read nothing, so it was read page by page in a rendered page |
| 2026-12-04 | AL | A party's certification of its 2026 general election candidates, quoted, to prove that parties nominate | https://www.sos.alabama.gov/sites/default/files/election-2026/2026GeneralElectionStateCertificationofRepublicanCandidates.pdf | Scanned PDF, no text layer |
| 2026-12-04 | AL | Legislature: the URL pattern of a member's page, and where a member's roll-call votes are published | https://alaleg.gov/senate/leaders-and-members/members | Member list and bill pages drawn by script; tools see only menus |
| 2026-12-04 | AL | Treasurer's unclaimed property search: that the search form works | https://unclaimed.alabama.gov/ | Loads with its title, but the body is drawn by script |
| 2026-12-04 | AL | Current holders' parties and the dates they first took office: Governor Kay Ivey (page says only "in 2017"), Lieutenant Governor Will Ainsworth, Secretary of State Wes Allen, Commissioner of Agriculture and Industries Rick Pate; and the dates Treasurer Young Boozer and Auditor Andrew Sorrell first took office | https://governor.alabama.gov/, https://ltgov.alabama.gov/, https://www.sos.alabama.gov/, https://agi.alabama.gov/ | Not a refusal: the offices' pages name the holders without these facts; the 2022 certified results are the likely source for parties |
| 2026-12-04 | AK | Lieutenant Governor Nancy Dahlstrom: her party and the date she first took office (her term ends 2026-12-07) | https://www.elections.alaska.gov/?p=19939 | Not a refusal: no official page read states them |
| 2026-12-04 | AL | Constitution: the ratified 2022 text (the PDF read is headed "PROPOSED") | https://alaleg.gov/constitution | Not a refusal: not read yet |
| 2026-12-04 | AK | Constitution quotes: Art. III, Sec. 7 (the Lieutenant Governor's term) and Art. II, Sec. 1 (forty representatives). Both were read only as summaries | https://akleg.gov/docs/pdf/Alaska_Constitution.pdf | Read once on 2026-12-04; a second fetch the same day returned HTTP 403 |
| 2026-12-04 | AK | Lieutenant Governor: what the office does, in the office's own words | https://ltgov.alaska.gov/ | robots.txt reported unreachable, so the host was not fetched |
| 2026-12-04 | AK | Legislature: where a member's votes are published (URL pattern) | https://www.akleg.gov/vote_search/ | `robots.txt` disallows `/vote_search/` for all tools |
| 2026-12-04 | AK | Legislature: the statute that sets when new legislators' terms begin and the 2027 convening date (the constitution's "fourth Monday of the January" applies "unless otherwise provided by law") | https://www.akleg.gov/basis/statutes.asp | Not a refusal: the statute was not found |
| 2026-12-04 | AR | Certified 2026 results (or the certificate) for all seven statewide offices, and whether the results site's figures are final. Needed before Cole Jester is listed as Commissioner of State Lands-elect | https://arkansas.tally-enr.com/ (linked from https://sos.arkansas.gov/elections/research/election-results) | Results drawn by script; read in a rendered page, where no certification status is shown |
| 2026-12-04 | AR | Constitution: Amendment 63 (four-year terms), the day terms begin (needed for every 2027 holder-elect; Open States, not a source, ends current terms on 2027-01-12), and Art. 5 | https://ssl-sos-site.ark.org/uploads/education/ArkansasConstitution1874.pdf | robots.txt reported unreachable, so the PDF was not fetched |
| 2026-12-04 | AR | Commissioner of State Lands Tommy Land: party, term dates, and an "about" sentence on the office | https://www.cosl.org/ | Not a refusal: the home page names him only as a link |
| 2026-12-04 | AR | Auditor's unclaimed property search: that the search works | https://www.claimitar.gov/ | Loads with the title "AR Unclaimed Property", but the body is drawn by script |
| 2026-12-04 | CA | Re-read the 2026 primary election guide's table of terms and start dates, the main source for `data/ca.yaml` | https://elections.cdn.sos.ca.gov/statewide-elections/2026-primary/election-guide/section-01-general-info.pdf | Read on 2026-12-04, but the host's robots.txt answers HTTP 403, which the brief does not count as "no restrictions" |
| 2026-12-04 | CA | Controller Malia M. Cohen, Treasurer Fiona Ma, Insurance Commissioner Ricardo Lara (party preferences) and Superintendent Tony Thurmond: the dates each took office and began the current term | None yet (the offices' home pages name the holders without these facts) | Not a refusal: no official page read states them; the Secretary of State's 2022 Statement of Vote is the likely source, its address not yet found |
| 2026-12-04 | CA | Latest official count for every statewide race (certified results due by 2026-12-11) | https://electionresults.sos.ca.gov/returns/governor | Bot protection (Incapsula) answers in place of the page |
| 2026-12-04 | CA | Constitution Art. V (terms, start rule) and Art. IV (40 senators, 80 members); where member votes are published | https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=CONS&article=V | HTTP 4xx on the page and on robots.txt |
| 2026-12-04 | CA | Controller's unclaimed property search: that the search works | https://claimit.ca.gov/ | Loads with the title "California Unclaimed Property", but the body is drawn by script |

## Settled another way

| Settled | State | Question | How |
|---|---|---|---|
| 2026-12-03 | IL | Constitution text (legislature, executive, courts), first tried at ilga.gov | The automated tool hit a certificate error, but the page loads normally; the constitution now lives at https://lrb.ilga.gov/Commission/lrb/conmain.htm and was read there |
| 2026-12-03 | TX | Which unclaimed property site is official | https://claimittexas.org/ redirects to https://www.claimittexas.gov/ |
| 2026-12-03 | IL | General Assembly elected on a partisan ballot, first tried at the Election Code's old address (HTTP 404) | Found at its new address through https://ilga.gov/Legislation/ILCS/Chapters (Chapter 10, Elections; Election Code; Article 7): Sec. 7-1 puts the nomination of "all elective State ... officers ... by all political parties" under the primary article, and Sec. 7-56.1 names "any candidate for State office, including State Senator and Representative in the General Assembly, whose name appeared upon the primary ballot". Both offices added to `data/il.yaml` |

## Checked by hand

| Checked | State | Fact | Source | Checked by | Quoted text |
|---|---|---|---|---|---|
| 2026-12-04 | IL | Holders of the curated offices with no rows yet: Secretary of State Alexi Giannoulias, State Comptroller Susana A. Mendoza and State Treasurer Michael Frerichs, each Democrat | https://experience.arcgis.com/experience/b62f98ad44314d18ade2545833aa498a/ (the State Board of Elections' district map) | Joe | "Alexi Giannoulias (D) Illinois", "Susana A. Mendoza (D) Illinois", "Michael Frerichs (D) Illinois" (screenshots); term dates still needed before rows are added |
| 2026-12-04 | IL | Party of Governor JB Pritzker, Lieutenant Governor Juliana Stratton and Attorney General Kwame Raoul: Democrat | https://experience.arcgis.com/experience/b62f98ad44314d18ade2545833aa498a/ (the State Board of Elections' district map, reached from https://www.elections.il.gov/ElectionOperations/DistrictLocator/DistrictOfficialSearchByAddress.aspx) | Joe | Under each name: "JB Pritzker (D) Illinois", "Juliana Stratton (D) Illinois", "Kwame Raoul (D) Illinois" (screenshots) |
