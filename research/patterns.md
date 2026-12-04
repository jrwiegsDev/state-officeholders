# Research patterns and edge cases

What researching each state has taught so far: where facts are found, how sites behave, and the ways states differ that the data has to capture. Read it before starting a state, and add to it after finishing one. Each entry names the state it came from.

## Checklist for each state

1. **Offices.** List every elected statewide office from the constitution's executive article, then compare with the election authority's list of offices on the ballot. They can differ (offices added by statute, offices that became appointed).
2. **Who is appointed.** Confirm which familiar titles are appointed there (the Secretary of State is appointed in Texas). An appointed office is left out, with a comment saying so.
3. **Chief election official.** Note who runs elections when it is not an elected Secretary of State (a Lieutenant Governor, an appointed official, or a board).
4. **Joint tickets.** Governor and Lieutenant Governor elected on one vote, or separately (joint in Illinois: Const. Art. V, Sec. 4; separate in Texas).
5. **Partisan ballot.** Confirm from an election source, never from party labels beside members' names (see Edge cases).
6. **Terms.** Term length per office, and whether a chamber staggers or mixes term lengths (Illinois senators serve 4-4-2).
7. **Courts.** Contested election, retention vote, or both; statewide or by district; seats per district.
8. **Commissions and boards.** Elected utility or energy regulators, boards of education, university regents, executive councils; statewide or by district.
9. **Districts.** For anything elected by district: how many districts, seats in each, and whether the districts are whole counties (then they can be built from county maps) or need their own map.
10. **Action links.** For each office, one official page where a resident can do something, checked to load.
11. **Next to the files.** Anything refused goes on [manual-checks.md](manual-checks.md); anything new learned goes here.

## Where facts are found

- **The secretary of state's candidate guide** is the best single source for terms and how each office is nominated. Texas's 2026 guide lists every office with its term ("Railroad Commissioner ... 6 years") and says party candidates are nominated in primaries. (TX)
- **The constitution's executive and judicial articles** give the elected executive offices, their terms, court sizes and districts. (IL Art. IV-VI)
- **The courts' own pages** state court size and term plainly ("Composed of the chief justice and eight justices"; "elected to staggered six-year terms in statewide elections"). (TX, IL)
- **The secretary of state's list of elected officers** shows how many seats a commission has, even when no sentence states it (three Railroad Commissioners). (TX)
- **An office's "About" page** says what it really does, which can differ from its name. (TX Railroad Commission)
- **Some totals are never stated in one sentence.** The Texas candidate guide lists the Senate seats up in 2026, not the total. Look for the total in the constitution or the legislature's own site.
- **The election code proves a partisan ballot when the election authority can't be read.** Illinois's Election Code, Article 7 (primaries): Sec. 7-1 covers "all elective State ... officers" nominated "by all political parties", and Sec. 7-56.1 names "State Senator and Representative in the General Assembly" among candidates on "the primary ballot". Reached from https://ilga.gov/Legislation/ILCS/Chapters, then Chapter 10 (Elections), Election Code, Article 7. (IL)
- **Open States has gaps in statewide offices.** On 2026-12-03 it listed a current Secretary of State in only 26 states, and none for Illinois. An office whose holder Open States lacks is `holders_from: curated` and its holder is listed here. Check Open States' `executive/` folder for the state before choosing `openstates`. (IL; all states)

## How sites behave

- **Constitutions and statutes move when a legislature redesigns its site.** The old address may answer with an error page dressed as a normal page. Illinois's constitution moved from `ilga.gov/constitution/...` to `lrb.ilga.gov/Commission/lrb/con1.htm`-`con14.htm`, and its statute pages return 404 at their old addresses. Follow the site's own "Constitution" link instead of an old bookmark. (IL)
- **Election authorities may close their whole site to tools.** The Illinois State Board of Elections' `robots.txt` says `Disallow: /`. Those facts go on the manual list. (IL)
- **Some sites allow only their home page.** The Texas Comptroller's `robots.txt` says `Disallow: /*/`, which covers every page below the home page. (TX)
- **Domains change; old ones redirect.** `sos.state.tx.us` now redirects to `sos.texas.gov`; `claimittexas.org` redirects to `claimittexas.gov`. Read the redirect target before deciding which address is official, and check the new host's `robots.txt` too. (TX)
- **Some pages show their text only in a browser.** The Texas constitution on `statutes.capitol.texas.gov` returns only its menus to software. (TX)
- **A research tool's error is not always the site's.** One tool reported a certificate error for `ilga.gov`, but the site loads normally; check with a plain request before listing a page as refused. (IL)
- **Refusals can arrive as a normal page.** After many quick requests, a site may answer with a "Request Rejected" web page and a success status instead of the file. Pace requests (a second or more apart) and check that the answer is what was asked for. (Census, while loading district maps)
- **Some sites ask for a delay between requests.** `ilga.gov`'s `robots.txt` sets `Crawl-delay: 10` for all tools and closes `/search`, so its pages are read ten seconds apart and found by following links. (IL)
- **Sites refuse in different ways:** HTTP 402 or 403, an empty answer, or a page that never finishes. All go on the manual list with how they failed. (IL Secretary of State 403, Texas Attorney General 402)

## Edge cases the data has to capture

- **A party label is not a partisan ballot.** Members can be listed with (D) and (R) while the ballot itself has no parties; Nebraska's legislators have parties but run on a nonpartisan ballot. Confirm the ballot from the election code or authority. (IL, NE)
- **Seats can differ between districts of one office.** Illinois elects three Supreme Court justices from the First District (Cook County) and one from each of the other four: `seats: 1` with `seats_by_district: {"1": 3}`. Expect the same in states with multi-member legislative districts. (IL)
- **One office, two kinds of election.** Illinois justices win a partisan election first, then face yes-or-no retention votes for later terms, so a sitting justice's next election is a retention vote while an open seat is contested: the office says `selection: contested`, the holder says `next_election_kind: retention`. (IL)
- **Mixed term lengths in one chamber.** Illinois senators serve terms of four, four and two years in a ten-year cycle around redistricting. `term_years` holds the usual length; the comment explains the pattern. (IL)
- **Names that hide the job.** The Texas Railroad Commission oversees oil, natural gas and pipelines and "no longer has any jurisdiction or authority over railroads in Texas". The office's "why it matters" text must lead with what it does now. (TX)
- **Familiar titles that are appointed.** The Texas Secretary of State is the "chief election officer" but is not elected. (TX)
- **Courts split by subject.** Texas has two courts of last resort: the Supreme Court for civil cases and the Court of Criminal Appeals for criminal cases, both elected statewide. (TX)
- **New offices.** Arizona elects its first Lieutenant Governor in 2026, taking office in January 2027; an office can exist before anyone holds it. (AZ, from earlier research; to confirm when Arizona is researched)
- **District names that are not plain numbers.** Open States usually writes a district as a number that matches the Census code once padded to three characters (`7` is `007`, `4A` is `04A`; the Census draws North Dakota's 4A/4B and South Dakota's 26A/B and 28A/B as their own districts). Five states need `district_names`: Massachusetts and Vermont (names such as "First Essex", "Addison-1"), New Hampshire (floterial districts drawn over several base districts), Idaho (seat letters: `10A` is district 10, Seat A) and Maine (two nonvoting tribal seats with no district). (All states, checked 2026-12-03)
- **Districts made of whole counties.** Illinois's Judicial Districts are "composed of contiguous counties", with Cook County alone as the First, so the map can be built from county boundaries. (IL)
