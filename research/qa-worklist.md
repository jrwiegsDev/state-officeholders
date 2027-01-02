# Hand-check worklist

This is a working view of the "To check" table in [manual-checks.md](manual-checks.md): the facts research tools could not read from an official page, sorted by how much they matter. manual-checks.md stays the record. Nothing here changes it; every row stays there until it is moved through a normal PR.

Built on 2026-12-07 from the 618 rows then in "To check". Each row was first checked against `data/<st>.yaml`, offline. Rows the data already settles from another official source are listed under "Settled from the data" rather than as tasks.

How to use it:

1. Pick an item. Open its link in a normal browser. A page that refused tools (robots.txt, script-only, scanned PDF) usually opens fine for a person.
2. Find the fact named under "Look for". "We have now" says what the data holds today, so you know whether you are confirming a value or finding a new one.
3. Tick the box and type what you found after "Found:", with the quoted sentence if possible (or "not on this page", or the page it moved to).
4. Claude reads the answers and moves each row into manual-checks.md ("Checked by hand") and the data through a normal PR.

Items under one state are grouped by website, so one browser visit answers several items. Rows that ask for the same fact on the same page are merged into one item, with both added dates.

Counts:

| Section | Items | Rows |
|---|---|---|
| Tier 1, must do | 108 | 120 |
| Tier 2, should do | 223 | 231 |
| Tier 3, nice to have | 103 | 103 |
| Settled from the data | 31 | 31 |
| Settled in the second pass | 10 | 10 |
| Appendix: photo terms (optional) | 123 | 123 |
| Total | 598 | 618 |

**Refreshed 2026-12-21 (Tier 1 only, offline, against the data, manual-checks.md and the research notes):** of the 85 open Tier 1 items, 3 were already settled (ticked, with "Found: (Claude, 2026-12-21, settled in the data ...)": skip them), 17 are partly settled (each has a "Status 2026-12-21" line ending in **Still needed:**, so look only for that part), and 65 are still fully open. Tiers 2 and 3 were not refreshed.

**Reviewed 2026-12-22:** Joe worked through AL to GA. Of the 22 items open there, 4 closed, 7 are partly settled and 11 are unchanged; each has a "Review 2026-12-22" line where something was found. Tier 1 now has 78 open items.

**Reviewed 2026-12-28:** Joe saved files for IA to NJ. 13 items closed; the other 14 reviewed items have a "Review 2026-12-28" line saying what is left. Four of the seven visits below are done (MN, ME, NH, IL); AR, WI and OK are left. Tier 1 now has 65 open items.

**Reviewed 2026-12-31 (Claude, no visits):** 14 more Tier 1 items closed from the data and from pages that open to tools; 50 are open (49 since 2027-01-02, when Arizona's Corporation Commission was settled). The deadline list below marks every settled item.

Tiers: **Tier 1** changes who holds an office, a party, term dates, a 2026 result or a seat count, or has a deadline. **Tier 2** confirms a value the data already uses, or a term length, ballot type, district or statute rule. **Tier 3** is action links, duty text, member-page and roll-call URL patterns, and other cosmetic facts. Photo terms are optional: a photo shows only with proof, so skipping them makes nothing wrong.

Second pass, 2026-12-07: Tier 1 now keeps only items without which DoPolitics would show a wrong or missing holder, party or term date by 2027-01-18, or which gate a result marked certified. 146 items moved to Tier 2 (vote totals whose winner is already sourced, primary results, first days and oath days that set no term date, chief-justice notes, spellings, rules the data already applies, and second sources for a fact another Tier 1 item asks for); each carries a "Second pass:" line saying why. 10 items were settled (1 by Open States, 9 by a readable official page) and are listed under "Settled in the second pass". Items that stay may also carry a "Second pass:" line with what Open States or a re-read showed. Item text is otherwise unchanged.

## Most time-sensitive now (written 2026-12-31)

What is left after batch 2, soonest first. This replaces working down the list. Each visit is one page to open and save into `research/incoming/hand-checks/<state>/`; Claude reads the file. "If skipped" says what the site shows without it.

1. **Arizona, from Monday 2027-01-04 (State Mine Inspector).** An official page saying Brian Matlock took office: <https://asmi.az.gov/>. Matlock is listed from January 4, but on an event page that is not a state office's. If skipped: probably right, with a weak source.
2. **South Dakota, by Friday 2027-01-08 (Secretary of State, Auditor, Treasurer).** When Heather Baxter, Catherine Barranco and Melissa Hull take their oaths, from <https://news.sd.gov/> or <https://sdsos.gov/>. The official ceremonies are January 9. The Attorney General is done (Lance Russell, January 4). If skipped: the three departing officers stay listed.
3. **North Carolina, now (House 62).** The State Board's supplemental canvass of December 4: <https://dl.ncsbe.gov/?prefix=State_Board_Meeting_Docs/2026-12-04/>. If skipped: Shelly Headen shows from January 1 without a certified result behind her.
4. **West Virginia, now (both chambers, seated December 1).** The official 2026 results: <https://results.enr.clarityelections.com/WV/127496/web.345435/#/summary>. Open States lists 44 new members, but the Legislature's own rosters still showed the old ones on 2026-12-31, so nothing official confirms them. If skipped: probably right, not confirmed.
5. **Tennessee, by 2027-01-15 (Governor).** The certified November 3 result: <https://sos.tn.gov/elections/results>. If skipped: the office shows nobody once Bill Lee's term ends.
6. **Wyoming, any day (38 new members).** The canvass, only as a second check: <https://sos.wyo.gov/Elections/Docs/2026/Results/General/2026_General_State_Canvassing_Board_Minutes.pdf>.
7. **Pennsylvania, by 2027-01-19 (Governor and Lieutenant Governor).** The official returns: <https://www.electionreturns.pa.gov/>. Save the Governor page and, if it is easy, the House and Senate pages. If skipped: both offices show nobody once the terms end.
8. **Tennessee, from Sunday 2027-01-03 (Senate District 31).** The Senate's page for the district: <https://wapp.capitol.tn.gov/apps/LegislatorInfo/Member?district=S31>. News says Brent Taylor resigned from January 2 to join Congress. If skipped: Taylor stays listed in the state Senate.

Claude's part, no visit needed:

- **From 2027-01-06:** Vermont's 2027-2028 roster (<https://legislature.vermont.gov/people/all/2028/House>, still empty on 2027-01-02), to confirm the 63 members added for January 6.
- **From 2027-01-02:** Arkansas Supreme Court Position 6; Washington Supreme Court Position 3 (an early oath for Jaime Michelle Hawk) and House District 15.
- **About 2027-01-07:** Vermont's Joint Assembly, which declares the six statewide winners.
- **By 2027-01-11 to 01-13:** the batch 3 legislatures (GA, KS, OR, WA, SD, MD), and Iowa's joint canvass on 01-11.
- **By 2027-01-12:** an official start day for Arkansas's executives; Texas's canvass for Governor from 01-12.
- **Each session:** Indiana's certification, still "Certified":"F" on 2026-12-31.


## Earlier priority visits, all done

Written 2026-12-22 as seven visits, when Joe stopped at Georgia; refreshed 2026-12-29. These replace working down the list. All are done (Louisiana was added on 2026-12-29). Everything else in Tier 1 can wait. Claude found the pages by search and could not open them (the sites refuse tools), so only you can confirm each one.

For each visit: open the page, save the file into `research/incoming/hand-checks/<state>/` (every state has a folder now), tick the box. No need to read or copy anything out of it; Claude does that.

Done, nothing left to do:

- [x] **Arkansas** (by 2027-01-01, 2 court seats). **Done 2026-12-29: Joe saved the March 3, 2026 primary results.**
- [x] **Louisiana** (by 2027-01-01, 2 Public Service Commission seats). **Done 2026-12-29: Joe saved the page headed "Official Results".**
- [x] **Wisconsin** (by 2027-01-04, 5 offices). **Done 2026-12-29: Joe saved the signed canvass.**
- [x] **Oklahoma** (by 2027-01-11, 4 offices). **Done 2026-12-29: Joe saved the official results, from <https://oklahoma.gov/elections/elections-results/election-results.html> (the results.okelections.us link answered 403).**
- [x] **Minnesota** (by 2027-01-04, 4 offices). Save the canvassing report from <https://www.sos.mn.gov/elections-voting/election-results/2026/2026-general-election-results/2026-state-canvassing-board-general/>. The signed certificate is document 20263751: <https://officialdocuments.sos.mn.gov/Document/Details/160996>. **Done 2026-12-28: Joe saved the canvassing page and county results.**
- [x] **Maine** (by 2027-01-06, Governor). Save the November 3, 2026 Governor tabulation from <https://www.maine.gov/sos/cec/elec/results/>. News says it was certified 2026-11-23. **Done 2026-12-28: Joe saved the FINAL tabulation.**
- [x] **New Hampshire** (by 2027-01-06, Governor). From <https://www.sos.nh.gov/>, find the 2026 general election results and save the Governor file. No exact page was found. **Done 2026-12-28: Joe saved the Governor summary.**
- [x] **Illinois** (by 2027-01-11, 6 offices). From <https://www.elections.il.gov/>, find the vote totals page for the 2026 general election and save the statewide offices. No exact page was found. **Done 2026-12-28: Joe saved the official canvass.**

Claude's part, no visit needed: Indiana's certification (the 3 winners are listed from the final count since 2026-12-30; re-check it each session until it is certified), and an official start date for Arkansas's executives.

## Deadlines first

Every Tier 1 item tied to a date, soonest first (84 items). The box to tick is in the item under Tier 1, in its state's section. Dates before 2026-12-07 have already passed: the fact is still needed, but the change it unblocks is late.

- **2026-09-01**: TN, Certified 2026-08-06 retention results (Hixson, Wagner); 2014 Amendment 2 result (retained term would begin 2026-09-01 (lead)). Open: <https://sos.tn.gov/elections/results>
- **2026-12-01**: PA, Constitution Art. II, Secs. 2-4 and Art. IV term rules; Election Code certification (legislators' terms likely began 2026-12-01; Governor's 2027-01-19). Open: <https://www.palegis.us/>
- **2026-12-01**: WV, 2026 general results (House, Senate, unexpired 3 and 17) and 2024 executive results (2026 class took office 2026-12-01). Open: <https://results.enr.clarityelections.com/WV/127496/web.345435/#/summary>
- **2026-12-01**: WV, Names of delegates and senators seated 2026-12-01 (2026 class took office 2026-12-01). Open: <https://www.wvlegislature.gov/House/roster.cfm>
- **2026-12-07**: CA, 2026 election guide table of terms and start dates (main term source) (legislators' terms began 2026-12-07). Open: <https://elections.cdn.sos.ca.gov/statewide-elections/2026-primary/election-guide/section-01-general-info.pdf> **Settled: skip.**
- **2026-12-07**: VA, House District 20: certification of Sonia Ruth Vasquez Luna (State Board certifies 2026-12-07). Open: <https://enr.elections.virginia.gov/results/public/virginia/2026-November-General> **Settled 2026-12-21 from the data: skip.**
- **2026-12-11**: CA, Latest official count for every 2026 statewide race, then certified results (SOS certifies results by 2026-12-11). Open: <https://electionresults.sos.ca.gov/returns/governor> **Settled: skip.**
- **2026-12-15**: NY, State Board of Canvassers' certification of the 2026 statewide results (Election Law 9-216(2) deadline). Open: <https://www.elections.ny.gov/> **Settled: skip.**
- **2026-12-15**: OK, Both chambers: the 2026 class (took office 2026-11-18) is missing from Open States (curate both chambers if Open States has not listed the 2026 class by mid-December). Open: <https://www.okhouse.gov/> **Settled: skip.**
- **2026-12-15**: PA, Legislature: rosters with members elected 2026, 2027 session start, roll-call URL pattern (chambers turn curated if Open States lags by about 2026-12-15). Open: <https://www.palegis.us/> **Settled: skip.**
- **2026-12-15**: TN, House District 84 holder or vacancy; the 2026 legislative class (curate both chambers if Open States lags past mid-December). Open: <https://www.capitol.tn.gov/> **Settled: skip.**
- **2026-12-15**: VA, District 20: after certification, does Open States list Vasquez Luna? (mid-December Open States check). Open: <https://www.elections.virginia.gov/> **Settled 2026-12-21 from the data: skip.**
- **2027-01-01**: AR, 2026 Supreme Court results (Positions 3, 6) and 2016-2024 judicial results (Hiland's and Bronni's terms end 2027-01-01). Open: <https://arkansas.tally-enr.com/>
- **2027-01-01**: AR, 2026 Supreme Court filings for Positions 3 and 6 (Bronni's term ends 2027-01-01). Open: <https://candidates.arkansas.gov/> **Settled: skip.**
- **2027-01-01**: AR, Amendment 80: when justices' terms begin; majority and runoff rule (winners of Positions 3, 6 start 2027-01-01 (inferred)). Open: <https://ssl-sos-site.ark.org/uploads/education/ArkansasConstitution1874.pdf>
- **2027-01-01**: IA, Board of Canvassers' 2026-11-24 adoption and signed certificates for five offices (Pate's, Smith's and Wettach's terms begin 2027-01-01). Open: <https://sos.iowa.gov/elections/results/index.html> **Settled 2026-12-28: skip.**
- **2027-01-01**: IA, Minutes of the 2026-11-24 Board of Canvass meeting; 2027-01-11 joint canvass of Governor (certified terms begin 2027-01-01; joint canvass 2027-01-11). Open: <https://state-treasury-ia.municodemeetings.com/bc-bc/page/board-canvass-meeting-17>
- **2027-01-01**: IN, Certification of 2026 Secretary of State, Comptroller and Treasurer results (Morales, Nieshalla, Elliott terms end 2027-01-01). Open: <https://enr.indianavoters.in.gov/site/index.html>
- **2027-01-01**: LA, Certified 2026-11-03 results for PSC District 1 and District 5, with promulgation date (Skrmetta's and Campbell's terms end; winners start 2027-01-01). Open: <https://www.sos.la.gov/> **Settled: skip.**
- **2027-01-01**: LA, Proof Cole (Dist. 3), McCallum (Dist. 4) and Burris (Dist. 1) were declared elected (Cole's and McCallum's new terms begin 2027-01-01). Open: <https://www.sos.la.gov/>
- **2027-01-01**: MI, 2026 winners for Governor/Lt. Governor, Secretary of State, Attorney General; Proposals 1-2 (Whitmer, Gilchrist, Benson and Nessel leave office 2027-01-01). Open: <https://www.michigan.gov/sos> **Settled: skip.**
- **2027-01-01**: MI, Senate District 35: vacant or Chedrick Greene (D) since 2026-05-21 (Current Senate terms end 2027-01-01). Open: <https://senate.michigan.gov/> **Settled: skip.**
- **2027-01-01**: MI, Certified 2026 Supreme Court winners (two seats) with statewide totals (Cavanagh's and Hood's terms end 2027-01-01). Open: <https://www.michigan.gov/sos> **Settled: skip.**
- **2027-01-01**: MO, Supreme Court Judge Paul C. Wilson's 2026 retention: statewide totals and Board statement (Wilson's term ends 2026-12-31 (Board statement due 2026-12-08)). Open: <https://enr.sos.mo.gov/> **Settled: skip.**
- **2027-01-01**: NC, State Board canvass folders: signed certificate, and 2026-12-04 supplemental canvass (House District 62 seat taken 2027-01-01). Open: <https://dl.ncsbe.gov/?prefix=State_Board_Meeting_Docs/2026-11-24/Canvass/>
- **2027-01-01**: NC, House District 62 recount result and who takes the seat on 2027-01-01 (new House term begins 2027-01-01). Open: <https://www.ncsbe.gov/>
- **2027-01-01**: NY, Latest official statewide 2026 count for the four statewide offices (new terms begin 2027-01-01). Open: <https://nyenr.elections.ny.gov/> **Settled: skip.**
- **2027-01-01**: OH, Senate District 13 and House District 89: vacant, and since when (new legislative terms begin 2027-01-01). Open: <https://www.legislature.ohio.gov/> **Settled: skip.**
- **2027-01-01**: OH, Official canvass of the 2026 Supreme Court races (Zayas v. Hawkins, Brunner v. O'Donnell) (Hawkins's term ends 2026-12-31). Open: <https://liveresults.ohiosos.gov/> **Settled: skip.**
- **2027-01-01**: OK, Supreme Court roster and oath dates; Art. 7B, Art. 9 Sec. 15; 20 O.S. 2, 3, 35; CCA term start (Lumpkin's term ends January 1, 2027 per the court). Open: <https://www.oscn.net/>
- **2027-01-01**: TX, State canvass of 2026 Comptroller, Land and Agriculture races (totals, date) (current terms end 2027-01-01). Open: <https://www.sos.texas.gov/elections/research-election-data> **Settled: skip.**
- **2027-01-01**: UT, Both chambers' 2027 members; House District 16 possible vacancy (Members elected 2026 take office 2027-01-01). Open: <https://le.utah.gov/> **Settled: skip.**
- **2027-01-01**: WA, Position 3: Montoya-Lewis's last day and Hawk's first day (Montoya-Lewis's last day 2026-12-31 per the court). Open: <https://www.courts.wa.gov/newsinfo/?fa=newsinfo.pressdetail&newsid=53929>
- **2027-01-03**: SD, Governor's 2027 inauguration date; Noem's resignation / Rhoden's succession date (Jackley's U.S. House term begins 2027-01-03). Open: <https://news.sd.gov/>
- **2027-01-04**: AZ, Signed 2026 Official Canvass: certification and statewide totals for six offices (holders-elect take office 2027-01-04). Open: <https://azsos.gov/elections/election-information/2026-election-info> **Settled: skip.**
- **2027-01-04**: AZ, Art. XIX: Mine Inspector term rule, 2027 term start day, end of Presmyk's term (other AZ executive terms begin 2027-01-04). Open: <https://www.azleg.gov/constitution/>
- **2027-01-04**: AZ, Superintendent Tom Horne: holds office, party, date took office; duties; action link (Horne's term ends 2027-01-04). Open: <https://www.azed.gov/>
- **2027-01-04**: AZ, Tom Horne's party from Clean Elections historical candidate data (Horne's term ends 2027-01-04). Open: <https://www.azcleanelections.gov/arizona-elections/historical-candidate-data> **Settled: skip.**
- **2027-01-04**: CA, Cohen, Ma, Lara party preferences; Cohen, Ma, Lara, Thurmond start dates (current terms end 2027-01-04). Open: <https://www.sos.ca.gov/elections/prior-elections/statewide-election-results> **Settled: skip.**
- **2027-01-04**: CA, Supreme Court term ends (Corrigan, Kruger, Liu) and terms sought in 2026 (Groban's and Evans's new terms begin 2027-01-04). Open: <http://elections.cdn.sos.ca.gov/statewide-elections/2026-primary/election-guide/section-05-supreme-appellate-courts.pdf> **Settled: skip.**
- **2027-01-04**: CA, Const. Art. VI Secs. 16 and 2, Art. II Sec. 6; does a 2035 term end 01-01 or 01-08 (new justice terms begin 2027-01-04). Open: <https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=CONS&article=VI>
- **2027-01-04**: CA, 2026 Voter Guide: Supreme Court retention section (which justices, what term) (Groban's and Evans's new terms begin 2027-01-04). Open: <https://voterguide.sos.ca.gov/> **Settled: skip.**
- **2027-01-04**: KY, Supreme Court District 3 2026 result and certification (Lambert); 2026 primary certification (Lambert's current term would end 2027-01-04). Open: <https://elect.ky.gov/> **Settled 2026-12-28: skip.**
- **2027-01-04**: KY, Lambert's 2026 candidate filing and any other 2026 Supreme Court filers (Lambert's current term would end 2027-01-04). Open: <https://web.sos.ky.gov/CandidateFilings/Default.aspx?id=14> **Settled 2026-12-28: skip.**
- **2027-01-04**: MN, 2026 canvass: Lt. Gov., Secretary of State, Attorney General, State Auditor winners (new executive terms begin 2027-01-04). Open: <https://electionresults.sos.mn.gov/20261103> **Settled 2026-12-28: skip.**
- **2027-01-04**: MN, Legislative recounts (House 32A, Senate 4) and Canvassing Board reconvening date (legislators' terms begin 2027-01-04). Open: <https://www.sos.mn.gov/elections-voting/election-results/2026/2026-general-election-results/2026-state-recounts/> **Settled 2026-12-28: skip.**
- **2027-01-04**: MN, Who holds the Chief Justice seat since 2026-10-01; Aligada's seat; roster with seats (Gaitas's Associate Justice 2 term would end 2027-01-04). Open: <https://mncourts.gov/about-the-courts/newsandannouncements/gaitas-begins-tenure-as-chief-justice-aligada-joins-supreme-court>
- **2027-01-04**: MN, How Associate Justice 2 came off the 2026 ballot (Gaitas's Associate Justice 2 term would end 2027-01-04). Open: <https://www.sos.mn.gov/>
- **2027-01-04**: MT, Secretary of State: duties text, Jacobsen's first day and party, 2026 Board certification (members elected 2026 begin 2027-01-04 (Board due 2026-11-30)). Open: <https://sosmt.gov/>
- **2027-01-04**: NV, 2026 statewide results and canvass for the six executives; add holders-elect (new executive terms begin 2027-01-04). Open: <https://silverstateelection.nv.gov/> **Settled: skip.**
- **2027-01-04**: NV, SOS copy of the 2026 canvass and certificates of election; SQ 6 and 7 results (new executive terms begin 2027-01-04). Open: <https://www.nvsos.gov/> **Settled: skip.**
- **2027-01-04**: WI, Certified 2026 statewide canvass: Governor ticket, AG, Secretary of State, Treasurer (new terms begin 2027-01-04 (canvass was due 2026-12-01)). Open: <https://elections.wi.gov/elections/election-results> **Settled: skip.**
- **2027-01-04**: WI, Both chambers: confirm Open States lists members taking office 2027-01-04 (members elected 2026 take office 2027-01-04). Open: <https://legis.wisconsin.gov/> **Settled: skip.**
- **2027-01-04**: WY, Seat the 2026 legislative class (both chambers) by 2027-01-04 (New members take office 2027-01-04 (Art. 3, Sec. 5)). Open: <https://wyoleg.gov/> **Settled: skip.**
- **2027-01-05**: FL, Certified 2026 results: Governor/LG, AG, CFO, Agriculture Commissioner (current terms end; 2026 winners take office). Open: <https://dos.fl.gov/elections/>
- **2027-01-05**: FL, Same certified 2026 statewide results, from the results site (current terms end; 2026 winners take office). Open: <https://results.elections.myflorida.com/>
- **2027-01-05**: FL, Party of 2026 statewide candidates, DeSantis and Uthmeier; primary results (2026 winners take office). Open: <https://dos.elections.myflorida.com/candidates/> **Settled: skip.**
- **2027-01-05**: FL, Certified 2026 retention result for Justice Carlos G. Muñiz (Muñiz's current term ends 2027-01-05). Open: <https://results.elections.myflorida.com/> **Settled: skip.**
- **2027-01-05**: RI, House District 31: who holds it, or since when it is vacant (Current House terms end 2027-01-05). Open: <https://www.rilegislature.gov/> **Settled: skip.**
- **2027-01-06**: ME, 2026 Governor result: SOS tabulation, winner, party, certification date (Mills's term ends; new term begins). Open: <https://www.maine.gov/sos/cec/elec/results/> **Settled 2026-12-28: skip.**
- **2027-01-06**: NH, 2026 Governor result (winner, party, totals) and any recount (returns canvassed; Ayotte's term ends). Open: <https://www.sos.nh.gov/> **Settled 2026-12-28: skip.**
- **2027-01-06**: NH, Constitution: Governor's term start, canvass, term limit, succession, chambers (Ayotte's term ends; new term begins). Open: <https://www.nh.gov/glance/state-constitution>
- **2027-01-11**: GA, Constitution Arts. V and III: executive and legislative terms, start days, limits, seat totals (current executives' terms end 2027-01-11 (Open States)). Open: <https://sos.ga.gov/sites/default/files/2022-02/state_constitution.pdf> **Settled 2026-12-22: skip.**
- **2027-01-11**: GA, O.C.G.A. Titles 21, 45/50: primaries, runoff rule, election day, term start, Treasurer (current terms end 2027-01-11 (Open States)). Open: <https://advance.lexis.com/container?config=00JAAyNDIyN2JjNC04NzBkLTRiNGQtYjcyNC04MjIxYTA1ZmI1OGYKAFBvZENhdGFsb2fj2wGx7D8FlWJs9VMmJTXe&crid=54ad7447-d946-448c-82fa-eab313e37135>
- **2027-01-11**: GA, 2027 inauguration date for the Governor and other seven officers (winners added before about 2027-01-11). Open: <https://sos.ga.gov/>
- **2027-01-11**: GA, Certification of the 2026-12-01 House District 151 runoff (2027 session convenes 2027-01-11). Open: <https://results.sos.ga.gov/results/public/Georgia/elections/12012026GeneralElectionRunoff> **Settled: skip.**
- **2027-01-11**: IL, Certified 2026 results for Secretary of State, Comptroller and Treasurer (current terms end 2027-01-11). Open: <https://www.elections.il.gov/> **Settled 2026-12-28: skip.**
- **2027-01-11**: IL, Const. Art. V, Sec. 2: when the SoS, Comptroller and Treasurer terms begin (current terms end 2027-01-11 (computed)). Open: <https://lrb.ilga.gov/Commission/lrb/con5.htm> **Settled 2026-12-28: skip.**
- **2027-01-11**: MO, State Auditor 2026: statewide count, Board of State Canvassers' statement, winner (Fitzpatrick's term ends 2027-01-11 (Board statement due 2026-12-08)). Open: <https://enr.sos.mo.gov/> **Settled: skip.**
- **2027-01-11**: OH, Official canvass of 2026 executive races; Senate President's January declaration (2026 winners' terms begin 2027-01-11 (computed)). Open: <https://www.ohiosos.gov/>
- **2027-01-11**: OK, Certified 2026 results: Lt. Gov., AG, Treasurer, Insurance winners; all totals (new executive terms begin 2027-01-11). Open: <https://results.okelections.us/> **Settled: skip.**
- **2027-01-11**: OK, 2026 retention declarations filed with the Secretary of State (retained judges' new terms begin 2027-01-11). Open: <https://execleg.sos.ok.gov/>
- **2027-01-11**: OR, Certified 2026 general results, Governor's result per the Speaker, 2027 inauguration (Kotek's current term ends 2027-01-11 (Open States); certification due 2026-12-10). Open: <https://sos.oregon.gov/elections/Pages/historical-data.aspx> **Settled: skip.**
- **2027-01-11**: WA, Seat the 2026 legislative class (both chambers) by 2027-01-11 (New members seated 2027-01-11 (RCW 44.04.021)). Open: <https://leg.wa.gov/>
- **2027-01-12**: AR, Certified 2026 results for the seven statewide offices (Open States ends current terms 2027-01-12 (not a source)). Open: <https://arkansas.tally-enr.com/> **Settled 2026-12-22: skip.**
- **2027-01-12**: AR, Constitution: the day executive terms begin (Amendment 63, Art. 5) (Open States ends current terms 2027-01-12 (not a source)). Open: <https://ssl-sos-site.ark.org/uploads/education/ArkansasConstitution1874.pdf>
- **2027-01-12**: IA, Governor Kim Reynolds's party; first days for Reynolds (May 2017) and Naig (2018) (Reynolds's term ends 2027-01-12). Open: <https://www.legis.iowa.gov/resources/officialRegister> **Settled: skip.**
- **2027-01-15**: TN, Certified 2026 Governor result and certification; State Senate districts on 2026 ballot (Lee's term ends 2027-01-15 (computed; Open States 2027-01-16)). Open: <https://sos.tn.gov/elections/results>
- **2027-01-15**: TN, Current constitution text to confirm Art. II, III, VI and VII quotes; 2022 Art. III, Sec. 12 (Governor term change 2027-01-15 rests on Art. VII, Sec. 5). Open: <https://publications.tnsosfiles.com/>
- **2027-01-15**: TN, Tennessee Code: 8-1-101, 2-18-115, Title 2 ch. 11 and 13, 3-1-102, Speaker title (Governor oath/term change in January 2027). Open: <https://advance.lexis.com/container?config=014CJAA5ZGVhZjA3NS02MmMzLTRlZWQtOGJjNC00YzQ1MmZlNzc2YWYKAFBvZENhdGFsb2e9zYpNUjTRaIWVfyrur9ud>
- **2027-01-18**: AL, Executives' parties and first days (Ivey, Ainsworth, Allen, Pate, Boozer, Sorrell) (outgoing terms end 2027-01-18). Open: <https://governor.alabama.gov/>
- **2027-01-18**: AL, Attorney General Steve Marshall's party (Marshall's term ends 2027-01-18). Open: <https://www.alabamaag.gov/> **Settled: skip.**
- **2027-01-19**: PA, Official 2026 returns with party labels: Governor/Lt. Governor and every legislative seat (Shapiro's current term ends 2027-01-19). Open: <https://www.electionreturns.pa.gov/>
- **2027-01-19**: PA, Secretary of the Commonwealth's certification of the 2026 general election (Shapiro's and Davis's current terms end 2027-01-19). Open: <https://www.pa.gov/agencies/dos/newsroom>

## Tier 1: must do

### AL (2 items)

#### governor.alabama.gov (1 item)

- [ ] **AL, Executives' parties and first days (Ivey, Ainsworth, Allen, Pate, Boozer, Sorrell)** (added 2026-12-04)
  - Open: <https://governor.alabama.gov/> [not a refusal: the offices' pages omit these facts]
  - Also: <https://ltgov.alabama.gov/>, <https://www.sos.alabama.gov/>, <https://agi.alabama.gov/>
  - Look for: **Needed by 2027-01-18** (outgoing terms end 2027-01-18). Party for Ivey, Ainsworth, Allen and Pate (likely from the 2022 certified results), and the day each of the six first took office.
  - We have now: No party and no took_office_on for Ivey (data/al.yaml:377-384), Ainsworth (400-408), Allen (449-457), Pate (506-513); Boozer and Sorrell have party R from the 2026 canvass but no took_office_on (473-479, 489-496)
  - Status 2026-12-21 (Claude, from the data): already settled: parties: all four Republican from the 2022 certified canvass, in data/al.yaml (#85). **Still needed: the day each of the six first took office.**
  - Found: (Joe, 2026-12-08) Parties: Ivey, Ainsworth, Allen and Pate all "(R)" on the 2022 certified canvass (https://www.sos.alabama.gov/sites/default/files/election-data/2022-11/Final%20Canvass%20of%20Results%20%28canvassed%20by%20state%20canvassing%20board%2011-28-2022%29.pdf). First days: not found; still open in manual-checks.md. (The SOS 2026 administrative calendar confirms the inauguration-day rule, "Monday, January 18, 2027".)
  - Review 2026-12-22 (Claude): Ivey 2017-04-10 (her page); Ainsworth and Pate 2019-01-14 (first elected 2018, computed from Sec. 116). **Still needed: first days for Allen, Boozer and Sorrell.**

#### www.alabamaag.gov (1 item)

- [x] **AL, Attorney General Steve Marshall's party** (added 2026-12-04)
  - Open: <https://www.alabamaag.gov/> [not a refusal: the office's pages omit his party]
  - Look for: **Needed by 2027-01-18** (Marshall's term ends 2027-01-18). Steve Marshall's party, from an official page or the 2022 certified general election results.
  - We have now: Marshall listed with no party (data/al.yaml:424-433)
  - Found: (Joe, 2026-12-08) Republican: "Attorney General ... Wendell Major (D) Steve Marshall (R)" (2022 certified canvass, https://www.sos.alabama.gov/sites/default/files/election-data/2022-11/Final%20Canvass%20of%20Results%20%28canvassed%20by%20state%20canvassing%20board%2011-28-2022%29.pdf).

### AR (6 items)

#### arkansas.tally-enr.com (2 items)

- [x] **AR, Certified 2026 results for the seven statewide offices** (added 2026-12-04)
  - Open: <https://arkansas.tally-enr.com/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://sos.arkansas.gov/elections/research/election-results>
  - Look for: **Needed by 2027-01-12** (Open States ends current terms 2027-01-12 (not a source)). Certified 2026 totals (or the certificate) for all seven statewide offices, and whether the results site's figures are final; confirms Cole Jester as Commissioner of State Lands-elect.
  - We have now: No holder-elect listed; results seen uncertified (data/ar.yaml:18-25)
  - Review 2026-12-22 (Claude): closed by Joe's saved file: "IsOfficial": true, all precincts in. Winners recorded in data/ar.yaml's header; they are listed once the start day is known.

- [ ] **AR, 2026 Supreme Court results (Positions 3, 6) and 2016-2024 judicial results** (added 2026-12-05)
  - Open: <https://arkansas.tally-enr.com/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://sos.arkansas.gov/elections/research/election-results>
  - Look for: **Needed by 2027-01-01** (Hiland's and Bronni's terms end 2027-01-01). Statewide certified 2026-03-03 result for Position 3 (Adams v. Bronni); who won Position 6 (unopposed?); no Supreme Court runoff on 2026-11-03; and Womack's 2024, Hudson's Position 2 term end, Wood's 2022 results.
  - We have now: Pulaski County only for Position 3 (data/ar.yaml:317-325); Position 6 winner unknown (326-329); no runoff inferred (330-331); Womack, Hudson, Wood terms left out (360-362, 433-438, 479-481)
  - Review 2026-12-22 (Claude): no November runoff (settled). The saved 2016-2024 files are November elections; justices are elected on the primary date. **Still needed: see visit 1 at the top.**

#### ssl-sos-site.ark.org (2 items)

- [ ] **AR, Constitution: the day executive terms begin (Amendment 63, Art. 5)** (added 2026-12-04)
  - Open: <https://ssl-sos-site.ark.org/uploads/education/ArkansasConstitution1874.pdf> [host unreachable to tools: a person can try it]
  - Look for: **Needed by 2027-01-12** (Open States ends current terms 2027-01-12 (not a source)). The constitutional or statutory day executive terms begin (needed for every 2027 holder-elect); Amendment 63's four-year term and Art. 5 in their own words.
  - We have now: Four-year terms from the SBEC handbook citing Amendment 63 (data/ar.yaml:7, 67-68); House two-year term via handbook citing Art. 5 (data/ar.yaml:171); no term start day (data/ar.yaml:18-25)
  - Found: Both of these constitution links are broken - they provide this error: "This site can’t be reached
Check if there is a typo in ssl-sos-site.ark.org.
DNS_PROBE_FINISHED_NXDOMAIN"

Constituion link I found: https://advance.lexis.com/container?config=0145JAA3MTdkMDQ2Mi01Yjg3LTQ5YjUtOTM2NS05MzE5ZjhjNGY5N2MKAFBvZENhdGFsb2cWtateMur7cOlHYN8TgmNk&crid=119b0ea7-b337-40d3-af5b-8706ad4af922
  - Review 2026-12-22 (Claude): dead link replaced by https://www.sos.arkansas.gov/uploads/elections/Arkansas_Election_Laws_and_Constitution_2025_Edition.pdf, which Claude read. Four-year terms settled; the constitution gives no start day. **Still needed: an official 2027 inauguration date (Claude looks first).**

- [ ] **AR, Amendment 80: when justices' terms begin; majority and runoff rule** (added 2026-12-05)
  - Open: <https://ssl-sos-site.ark.org/uploads/education/ArkansasConstitution1874.pdf> [host unreachable to tools: a person can try it]
  - Look for: **Needed by 2027-01-01** (winners of Positions 3, 6 start 2027-01-01 (inferred)). Amendment 80, Sec. 16 (when terms begin) and Sec. 17 (majority and runoff rule) in their own words; Amendment 29 too if wanted.
  - We have now: Eight-year term and nonpartisan ballot from arcourts.gov and the handbook (data/ar.yaml:220-228); Amendment 29 quoted via the court page (250-254); term start and runoff rule not read (247, 256-262)
  - Found: Same as above
  - Review 2026-12-22 (Claude): read in https://www.sos.arkansas.gov/uploads/elections/Arkansas_Election_Laws_and_Constitution_2025_Edition.pdf: eight-year terms (Sec. 16), majority rule (Sec. 18), runoff in November (Code 7-10-102). **Still needed: an official page giving the January 1 start.**

#### candidates.arkansas.gov (1 item)

- [x] **AR, 2026 Supreme Court filings for Positions 3 and 6** (added 2026-12-05)
  - Open: <https://candidates.arkansas.gov/> [only opens in a browser]
  - Look for: **Needed by 2027-01-01** (Bronni's term ends 2027-01-01). Who filed for Supreme Court Positions 3 and 6 in 2026, and whether anyone was unopposed.
  - We have now: Position 6 winner UNKNOWN (data/ar.yaml:326-329)
  - Review 2026-12-22 (Claude): the saved page lists only the Senate District 18 special election. News says Cody Hiland won Position 6 unopposed. **Still needed: an official page saying so (visit 1).**
  - Found: (Claude, 2026-12-31) Hiland's Senate questionnaire says he ran unopposed for Position 6 (#111).

#### www.cosl.org (1 item)

- [ ] **AR, Commissioner of State Lands Tommy Land: party and term dates** (added 2026-12-04)
  - Open: <https://www.cosl.org/> [not a refusal: the home page names him only as a link]
  - Look for: Tommy Land's party and his term dates (first day and current term).
  - We have now: Name only (data/ar.yaml:284-290); the office's own description already from cosl.org (data/ar.yaml:144-146, 159-160)
  - Review 2026-12-22 (Claude): his page gives "In 2018, he was elected to his first term". **Still needed: party and exact term dates.** He leaves office in January 2027.

### AZ (6 items)

#### azsos.gov (2 items)

- [x] **AZ, Signed 2026 Official Canvass: certification and statewide totals for six offices** (added 2026-12-04, 2026-12-05)
  - Open: <https://azsos.gov/elections/election-information/2026-election-info> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-04** (holders-elect take office 2027-01-04). Find the signed state canvass of the 2026-11-03 general; confirm it certifies Hobbs/Giles, Fontes, Mayes, Mansour, Leyba Ruiz and Matlock and the statewide totals. Also: In the signed 2026 state canvass, confirm Pratte and Hill elected Corporation Commissioners and John R. Lopez IV retained; also find Lopez's certificate of retention (Art. VI, Sec. 38(D)).
  - We have now: Certification taken from Pima's canvass plus the Clean Elections canvass date; statewide totals from the closed results site as hand checks (data/az.yaml:54-67, :404-406, :454-456)
  - Found: (Joe, 2026-12-08) Signed canvass (https://apps.azsos.gov/election/2026/canvass/2026-GE-Canvass-Signed.pdf, p. 18) certified by Fontes "this 23rd day of November, 2026", affirmed by Hobbs and Mayes; every statewide total in data/az.yaml matches, including Corporation Commissioner and Lopez retained 1,180,798 / 811,829. Lopez's certificate of retention: not read; still open in manual-checks.md.

- [x] **AZ, Party of Commissioners Myers, Walden, René Lopez and Márquez Peterson** (added 2026-12-05)
  - Open: <https://azsos.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://results.arizona.vote/>
  - Look for: From the 2022 and 2024 official canvass or results, read the party printed for Nick Myers (2022) and Rachel Walden, René Lopez and Lea Márquez Peterson (2024).
  - We have now: Party left out for these four (data/az.yaml:595-599)
  - Found: (Joe, 2026-12-08) All Republican. Myers: Clean Elections 2022 candidate data (CSV). Walden, René Lopez and Márquez Peterson: signed 2024 canvass p. 14, certified 2024-11-25 (https://apps.azsos.gov/election/2024/ge/canvass/20241105_GeneralCanvass_Signed.pdf).

#### www.azleg.gov (2 items)

- [ ] **AZ, Art. XIX: Mine Inspector term rule, 2027 term start day, end of Presmyk's term** (added 2026-12-04)
  - Open: <https://www.azleg.gov/constitution/> [address probably wrong: find Art. XIX from the Constitution index]
  - Also: <https://www.azleg.gov/viewDocument/?docName=http://www.azleg.gov/const/19/1.htm>
  - Look for: **Needed by 2027-01-04** (other AZ executive terms begin 2027-01-04). Open Art. XIX from the Constitution index (printable form const/19/<n>.htm) and find the Mine Inspector's term and the day it begins, so Matlock can be listed and Presmyk's appointed term given an end.
  - We have now: Term dates unknown; Matlock left out until the start day is known; Presmyk has no term (data/az.yaml:201-206, :566-580)
  - Status 2026-12-21 (Claude, from the data): already settled: the term rule, "shall serve for four years" (https://www.azleg.gov/const/19/0.htm, #85). **Still needed: the day the 2027 term begins and the day Presmyk's term ends.**
  - Found: (Joe, 2026-12-08) Read https://www.azleg.gov/const/19/0.htm: the inspector "shall be elected at general elections, and shall serve for four years", with no start day. Still open in manual-checks.md.
  - Review 2026-12-22 (Claude): the saved Ballotpedia page is a lead, not a source, and SCR 1031 is a proposed amendment that gives no start day. Still needed as above.
  - Update 2027-01-02: Matlock is listed from 2027-01-04 on the inaugural ceremony's Eventbrite page (organizer "Arizona Together", not a state office; accepted by Joe for the day only). An official page is still wanted.

- [x] **AZ, Day Corporation Commission terms begin (seats elected 2022 and 2026)** (added 2026-12-05)
  - Open: <https://www.azleg.gov/ars/40/00102.htm>
  - Look for: Find the statute or swearing-in release giving the day the 2022 seats' terms began (January 2023) and the 2026 seats' begin (January 2027), e.g. A.R.S. Title 38 or the azcc.gov January 2023 news.
  - We have now: Month only; no term dates; Pratte and Hill wait on this day (data/az.yaml:601-613, :630-636, :643-647)
  - Found: (Joe, 2026-12-08) A.R.S. 40-102 is silent on the day (as are 38-211, 38-232 and 38-295). Only a newspaper gives one: Kevin Thompson sworn in "in Phoenix on Jan. 3, 2023" (azcentral photo caption), not an official source. Still open in manual-checks.md.
New - ballotpedia link: https://ballotpedia.org/Arizona_Corporation_Commission 
also saved in 'az' directory
  - Review 2026-12-22 (Claude): Ballotpedia says "the first Monday in January after the year they are elected": a lead, not a source. Still needed as above.
  - Settled 2027-01-02 (Claude): the Commission's notice names Pratte and Hill and gives January 4, 2027, 2 PM (<https://azcc.gov/news/home/2026/12/28/acc-swearing-in-ceremony-to-be-held-monday--january-4--2027>). Both are listed from that day in data/az.yaml.

#### www.azcleanelections.gov (1 item)

- [x] **AZ, Tom Horne's party from Clean Elections historical candidate data** (added 2026-12-04)
  - Open: <https://www.azcleanelections.gov/arizona-elections/historical-candidate-data> [data loads from a robots-disallowed path: a person can still open it]
  - Look for: **Needed by 2027-01-04** (Horne's term ends 2027-01-04). Look up the 2022 Superintendent race and read Tom Horne's party (and other 2022 winners' parties, e.g. Corporation Commissioner Nick Myers).
  - We have now: Horne has no party (data/az.yaml:538-545)
  - Found: (Joe, 2026-12-08) "Thomas Horne ... 2022, Superintendent of Public Instruction, Republican" (CSV export); also "Nick Myers ... 2022, Corporation Commissioner, Republican".

#### www.azed.gov (1 item)

- [ ] **AZ, Superintendent Tom Horne: holds office, party, date took office; duties; action link** (added 2026-12-04)
  - Open: <https://www.azed.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-04** (Horne's term ends 2027-01-04). Confirm Tom Horne is Superintendent, his party and the day he took office; copy the Department's duties text and pick a resident action link.
  - We have now: Name only, sourced to azed.gov read before its robots answer was known; no party, no took_office_on, no action link (data/az.yaml:533-545, :184-188)
  - Status 2026-12-21 (Claude, from the data): already settled: that Horne holds the office (State Board page, "Term Expires 01-04-2027") and his party (Republican). **Still needed: the Department's duties text and an action link; his first day is computed (2023-01-02), not read.**
  - Found: (Joe, 2026-12-08) Holds office: "SUPERINTENDENT TOM HORNE ... Term Expires 01-04-2027 ... Predecessor Kathy Hoffman" (https://azsbe.az.gov/about/leadership/superintendent-tom-horne); party Republican (Clean Elections CSV); first day 2023-01-02 computed from Art. V, Sec. 1(A). Still open: the Department's duties text and an action link (manual-checks.md).
New: ballotpedia link: https://ballotpedia.org/Arizona_Superintendent_of_Public_Instruction
  - Review 2026-12-22 (Claude): Ballotpedia's "January 2, 2023" agrees with our computed first day. Still needed as above.

### CA (6 items)

#### elections.cdn.sos.ca.gov (2 items)

- [x] **CA, 2026 election guide table of terms and start dates (main term source)** (added 2026-12-04)
  - Open: <https://elections.cdn.sos.ca.gov/statewide-elections/2026-primary/election-guide/section-01-general-info.pdf> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2026-12-07** (legislators' terms began 2026-12-07). Confirm the table's Term of Office and Term Begins for each office: executives 4 years from Jan. 4, 2027; State Senator 4 years and Assembly 2 years from Dec. 7, 2026; executive two-term limit.
  - We have now: Term lengths, start days and term limit read from this guide only (data/ca.yaml:3, :35, :76, :94, :163, :183, :207-208, :25)
  - Found: (Joe, 2026-12-08) Confirmed: executives and SPI "4 years Jan. 4, 2027"; "State Senator 4 years Dec. 7, 2026"; "Member of the State Assembly 2 years Dec. 7, 2026"; executives "May not serve in the same office for more than two terms".

- [x] **CA, Supreme Court term ends (Corrigan, Kruger, Liu) and terms sought in 2026** (added 2026-12-05)
  - Open: <http://elections.cdn.sos.ca.gov/statewide-elections/2026-primary/election-guide/section-05-supreme-appellate-courts.pdf> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.sos.ca.gov/elections/prior-elections/statewide-election-results/primary-election-june-2-2026/2026-california-election-guide>
  - Look for: **Needed by 2027-01-04** (Groban's and Evans's new terms begin 2027-01-04). Read each justice's current term end (Corrigan and Kruger: 2031 or 2035?), whether Groban's and Evans's 2026 votes were for full terms to 2039, and the vacant Jenkins seat's term end.
  - We have now: No term ends or next elections for any justice (data/ca.yaml:385-391, :422-427, :452-454, :472-477, :500-504)
  - Found: (Joe, 2026-12-08) Guide section 5: Corrigan and Kruger end Jan. 6, 2031; Liu, Guerrero and the vacant seat Jan. 8, 2035; Groban and Evans Jan. 4, 2027, up in 2026 for full 12-year terms ("If this election coincides with the expiration of their term, the election will be for a full term of twelve years").

#### electionresults.sos.ca.gov (1 item)

- [x] **CA, Latest official count for every 2026 statewide race, then certified results** (added 2026-12-04, 2026-12-05)
  - Open: <https://electionresults.sos.ca.gov/returns/governor> [bot challenge: only opens in a browser]
  - Also: <https://electionresults.sos.ca.gov/>
  - Look for: **Needed by 2026-12-11** (SOS certifies results by 2026-12-11). Read the latest statewide count for each executive race (and, after 2026-12-11, the certified Statement of Vote) to name the holders-elect. Also: Read the latest statewide YES/NO count for Groban and Evans, then the certified Statement of Vote.
  - We have now: No holder-elect listed; results pending certification (data/ca.yaml:20-23)
  - Found: (Joe, 2026-12-17) Certified 2026-12-11: Becerra, Fiona Ma, Weber, Cohen, Kounalakis, Bonta, Jane Kim and Barrera won; Groban and Evans retained (Statement of Vote summary pages). (Joe, 2026-12-08) Unofficial count "as of December 3, 2026, 5:07 p.m." (results pages say "Results will be certified by December 11, 2026"): leaders Becerra (Governor) 65.7%, Ma (Lt. Governor) 65.6%, Weber (SOS) 66.6%, Cohen (Controller) 65.6%, Kounalakis (Treasurer) 65.7%, Bonta (AG) 65.5%, Jane Kim (Insurance) 54.3%, Barrera (SPI) 59.0%; Evans 72.3% Yes, Groban 71.3% Yes. Waiting for the 2026-12-11 certification (Joe, 2026-12-08).

#### leginfo.legislature.ca.gov (1 item)

- [ ] **CA, Const. Art. VI Secs. 16 and 2, Art. II Sec. 6; does a 2035 term end 01-01 or 01-08** (added 2026-12-05)
  - Open: <https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=CONS&article=VI> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-04** (new justice terms begin 2027-01-04). Read Art. VI, Sec. 16's term start ("the Monday after January 1"), appointee and nomination rules, Sec. 2's court size and Art. II, Sec. 6, and settle whether a term ending in 2035 ends 2035-01-01 or 2035-01-08.
  - We have now: Court size and 12-year term from the court's pages, nonpartisan from county results and SOS (data/ca.yaml:247-276); start rule only from a Governor's release pattern; 2035 day left out (:287-293, :405-408)
  - Status 2026-12-21 (Claude, from the data): already settled: the 2035 question: terms end 2035-01-08, from election guide section 5 (manual-checks.md, Checked by hand). **Still needed: the constitution text itself (Art. VI Secs. 16 and 2, Art. II Sec. 6).**
  - Found: (Joe, 2026-12-08) 2035 question settled: Jan. 8, 2035 (guide section 5, "CJ Patricia Guerrero Nov. 7, 2034 Jan. 8, 2035"). The constitution text itself is still unread; still open in manual-checks.md.
New: "codes display text" for article 6 is in 'ca' directory
  - Review 2026-12-22 (Claude): Art. VI, Secs. 2 and 16 read from Joe's saved page; they confirm our dates. **Still needed: Art. II, Sec. 6 only** (same site, Article II).

#### voterguide.sos.ca.gov (1 item)

- [x] **CA, 2026 Voter Guide: Supreme Court retention section (which justices, what term)** (added 2026-12-05)
  - Open: <https://voterguide.sos.ca.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-04** (Groban's and Evans's new terms begin 2027-01-04). In the retention section, confirm Groban and Evans were the justices on the ballot and the term each sought (full 12-year or unexpired).
  - We have now: Groban and Evans on the ballot (Sacramento results); term sought unknown (data/ca.yaml:462-477, :494-504)
  - Found: (Joe, 2026-12-08) Answered from the election guide's section 5 (https://elections.cdn.sos.ca.gov/statewide-elections/2026-primary/election-guide/section-05-supreme-appellate-courts.pdf): Groban and Evans were on the ballot, each for a full 12-year term.

#### www.sos.ca.gov (1 item)

- [x] **CA, Cohen, Ma, Lara party preferences; Cohen, Ma, Lara, Thurmond start dates** (added 2026-12-04)
  - Open: <https://www.sos.ca.gov/elections/prior-elections/statewide-election-results>
  - Look for: **Needed by 2027-01-04** (current terms end 2027-01-04). Find the 2022 Statement of Vote (or another official page) giving Cohen's, Ma's and Lara's party preferences and the day each of the four took office and began the current term (likely 2023-01-02).
  - We have now: Names and term end 2027-01-04 only; no party, took_office_on or began_on (data/ca.yaml:324-326, :331-377)
  - Found: (Joe, 2026-12-08) Parties: all three DEM, from the 2022 Statement of Vote summary pages, https://elections.cdn.sos.ca.gov/sov/2022-general/sov/06-summary.pdf. Start dates: not on that page; still open in manual-checks.md.

### FL (5 items)

#### results.elections.myflorida.com (2 items)

- [ ] **FL, Same certified 2026 statewide results, from the results site** (added 2026-12-04)
  - Open: <https://results.elections.myflorida.com/> [robots.txt answers HTTP 403: a person can still open it]
  - Look for: **Needed by 2027-01-05** (current terms end; 2026 winners take office). Same as line 73: certified 2026 general results with party for Governor/LG, AG, CFO and Agriculture Commissioner (an alternative site to lines 73 and 75).
  - We have now: No holders-elect (data/fl.yaml:39-46)
  - Status 2026-12-21 (Claude, from the data): already settled: totals, parties and winners, read by Joe 2026-12-08 (data/fl.yaml, #85). **Still needed: proof of certification: the Elections Canvassing Commission's certificate.**
  - Found: (Joe, 2026-12-08) Same results read on https://floridaelectionwatch.gov/StateOffices instead (see the dos.fl.gov item); the certificate is still open.
  New: I cannot find the certified results anywhere online... even the dropdown on the link you provided only shows the 2026 Primary. It then shows 2024 General, 2024 Primary, and so on... so we need to keep an eye on this. The links from this page (https://floridaelectionwatch.gov/Downloads) all give me privacy errors: "
Your connection is not private
Attackers might be trying to steal your information from flelectionfiles.floridados.gov (for example, passwords, messages, or credit cards). Learn more about this warning
net::ERR_CERT_AUTHORITY_INVALID
flelectionfiles.floridados.gov normally uses encryption to protect your information. When Chrome tried to connect to flelectionfiles.floridados.gov this time, the website sent back unusual and incorrect credentials. This may happen when an attacker is trying to pretend to be flelectionfiles.floridados.gov, or a Wi-Fi sign-in screen has interrupted the connection. Your information is still secure because Chrome stopped the connection before any data was exchanged.

You cannot visit flelectionfiles.floridados.gov right now because the website uses HSTS. Network errors and attacks are usually temporary, so this page will probably work later." at this link: https://flelectionfiles.floridados.gov/enightfilespublic/20261103_ElecResultsFL.txt?v=122112767
  - Review 2026-12-22 (Claude): nothing waits on the certificate; the winners are listed. Joe's saved primary files are official precinct results and were not needed. Check again after January.

- [x] **FL, Certified 2026 retention result for Justice Carlos G. Muñiz** (added 2026-12-05)
  - Open: <https://results.elections.myflorida.com/> [robots.txt closed to tools (Cloudflare challenge): a person can still open it]
  - Also: <https://dos.fl.gov/elections/>
  - Look for: **Needed by 2027-01-05** (Muñiz's current term ends 2027-01-05). Statewide YES/NO totals for retaining Muñiz on 2026-11-03 and the Elections Canvassing Commission certificate.
  - We have now: On the 2026 retention ballot (Miami-Dade ballot contents); result unconfirmed, so no ends_on (data/fl.yaml:408-425)
  - Found: (Joe, 2026-12-08) Retained: "Yes 4,300,931 57.68% No 3,155,466 42.32%" (https://floridaelectionwatch.gov/JudicialOffices). The Elections Canvassing Commission's certificate is not on that page; still open in manual-checks.md.

#### dos.elections.myflorida.com (1 item)

- [x] **FL, Party of 2026 statewide candidates, DeSantis and Uthmeier; primary results** (added 2026-12-04)
  - Open: <https://dos.elections.myflorida.com/candidates/> [robots.txt closed to tools (Cloudflare challenge): a person can still open it]
  - Look for: **Needed by 2027-01-05** (2026 winners take office). Each 2026 statewide candidate's party on the Division of Elections candidate pages, the 2026 primary results showing who was nominated, and the party shown for Ron DeSantis and James Uthmeier.
  - We have now: DeSantis and Uthmeier come from Open States (data/fl.yaml:72-75, 112-114), with no party source in the file; no 2026 candidates listed
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) gives Republican for Ron DeSantis (data/fl/executive/Ron-DeSantis-284392c5-5708-4014-9ea1-9552536c5a3e.yml) and James Uthmeier (data/fl/executive/James-Uthmeier-669df589-03af-4b3a-9588-d95ab977e171.yml), and data/fl.yaml takes those offices from Open States, so only the 2026 candidates' parties and primary results remain.
  - Found: (Joe, 2026-12-08) Candidate listing, https://dos.elections.myflorida.com/candidates/CanList.asp: "Donalds, Byron (REP) / Avila, Bryan Elected", "Uthmeier, James (REP) *Incumbent Elected", Ingoglia and Simpson "(REP) *Incumbent Elected"; primary: "Collins, Jay (REP) Defeated Eliminated".

#### dos.fl.gov (1 item)

- [ ] **FL, Certified 2026 results: Governor/LG, AG, CFO, Agriculture Commissioner** (added 2026-12-04)
  - Open: <https://dos.fl.gov/elections/> [robots.txt closed to tools (Cloudflare challenge): a person can still open it]
  - Look for: **Needed by 2027-01-05** (current terms end; 2026 winners take office). The Elections Canvassing Commission's certificate (due 2026-11-17) and statewide totals with party for Governor/Lieutenant Governor (expected Donalds/Avila), Attorney General, CFO and Commissioner of Agriculture. Lines 74 and 75 are other sites for the same results; one answer covers all three.
  - We have now: No holders-elect; Donalds and Avila named only in the provisional Senate Journal of 2026-11-17 (data/fl.yaml:39-46, 303-307)
  - Status 2026-12-21 (Claude, from the data): already settled: totals, parties and winners, read by Joe 2026-12-08 (data/fl.yaml, #85). **Still needed: the Elections Canvassing Commission's certificate (same as the item above).**
  - Found: (Joe, 2026-12-08) Results found on https://floridaelectionwatch.gov/StateOffices: Donalds/Avila REP 4,135,955; Uthmeier REP 4,181,567; Ingoglia REP 4,155,220; Simpson REP 4,164,233; holders-elect listed from it. Still open: the Elections Canvassing Commission's certificate (the page does not say the results are certified); kept open in manual-checks.md.
  - Review 2026-12-22 (Claude): see the item above.

#### supremecourt.flcourts.gov (1 item)

- [ ] **FL, Supreme Court: seven sitting justices, first days, Labarga's appointment, Couriel as CJ** (added 2026-12-05)
  - Open: <https://supremecourt.flcourts.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: On the justices page: that all seven seats are filled (Couriel, Muñiz, Grosshans, Labarga, Francis, Sasso, Tanenbaum), each justice's first day (oath or investiture), Labarga's appointment date, the day Couriel's term as Chief Justice began, and the court's own description.
  - We have now: Seven justices named from Senate Journals of 2026-01-13 and 2026-11-17, no first days or term dates (data/fl.yaml:392-519); Couriel Chief Justice on 2026-11-17 (data/fl.yaml:272-278)
  - Status 2026-12-21 (Claude, from the data): already settled: the roster of seven, Barrios (formerly Sasso) included, read by Joe (manual-checks.md, Checked by hand). **Still needed: each justice's first day, Labarga's appointment date, Couriel's chief-justice start day, the court's own description.**
  - Found: (Joe, 2026-12-08) Justices page (https://supremecourt.flcourts.gov/the-court/about-the-court/justices): seven sitting, Couriel (Chief Justice), Labarga, Muñiz, Grosshans, Francis, Barrios and Tanenbaum; Sasso is now listed as "Meredith L. Barrios", 93rd justice, appointed 2023. Not on the page: first days, Labarga's appointment date (only "2009"), the day Couriel became Chief Justice; still open in manual-checks.md.

### GA (8 items)

#### sos.ga.gov (3 items)

- [x] **GA, Constitution Arts. V and III: executive and legislative terms, start days, limits, seat totals** (added 2026-12-04)
  - Open: <https://sos.ga.gov/sites/default/files/2022-02/state_constitution.pdf> [robots.txt closed to tools: a person can still open it]
  - Also: <https://sos.ga.gov/sites/default/files/2023-08/Georgia%20Constitution%20-%20Electronic%20Version%20-%20January%2C%202023.pdf>
  - Look for: **Needed by 2027-01-11** (current executives' terms end 2027-01-11 (Open States)). In Art. V find the eight elected executives, their four-year terms, the day terms begin (inauguration), term limits beyond the Governor's, and separate election of Governor and Lieutenant Governor; in Art. III the 56/180 totals, two-year terms and the day members' terms begin.
  - We have now: Term lengths only from georgia.gov (Governor) and the results cycle (data/ga.yaml:45-57); separate election shown by results (data/ga.yaml:26-32); 56/180 counted from ballots (data/ga.yaml:309-316); no term start day for anyone
  - Found: both pdf files added to 'ga' directory
  - Review 2026-12-22 (Claude): closed by Joe's PDFs. The exact start day moves to the inauguration item below.

- [ ] **GA, 2027 inauguration date for the Governor and other seven officers** (added 2026-12-04)
  - Open: <https://sos.ga.gov/> [not a refusal: no readable official page states it]
  - Also: <https://gov.georgia.gov/>
  - Look for: **Needed by 2027-01-11** (winners added before about 2027-01-11). Find an official page stating the day the 2027 terms begin or the inauguration date (leads: 2027-01-12 State Farm Arena, or 2027-01-11 Capitol oath).
  - We have now: nothing: data/ga.yaml:59-72 lists the winners but holds them back until the start day is known
  - Review 2026-12-22 (Claude): the constitution installs the Governor at the session that opens 2027-01-11. News gives 2027-01-12, 11 a.m., for all eight officers. **Still needed: an official page with the date (Claude looks first).**

- [x] **GA, Constitution Art. VI Secs. VI-VII and Art. IV Sec. I: justices' terms, vacancies, CJ, PSC** (added 2026-12-05)
  - Open: <https://sos.ga.gov/sites/default/files/2022-02/state_constitution.pdf> [robots.txt closed to tools: a person can still open it]
  - Look for: Find the justices' nonpartisan six-year terms, when terms begin, how vacancies are filled and when an appointee runs (full term or not), and Chief Justice selection; Art. IV, Sec. I on the PSC is already covered.
  - We have now: PSC "five Commissioners ... elected statewide" from psc.ga.gov (data/ga.yaml:369-372); justices' term length only from results cycle (data/ga.yaml:457-459); vacancy and term-start rules missing (data/ga.yaml:847-850)
  - Review 2026-12-22 (Claude): closed by Joe's PDFs: six-year terms from the next January 1. New terms added for Bethel, Warren and Land.

#### advance.lexis.com (2 items)

- [ ] **GA, O.C.G.A. Titles 21, 45/50: primaries, runoff rule, election day, term start, Treasurer** (added 2026-12-04)
  - Open: <https://advance.lexis.com/container?config=00JAAyNDIyN2JjNC04NzBkLTRiNGQtYjcyNC04MjIxYTA1ZmI1OGYKAFBvZENhdGFsb2fj2wGx7D8FlWJs9VMmJTXe&crid=54ad7447-d946-448c-82fa-eab313e37135> [only opens in a browser]
  - Look for: **Needed by 2027-01-11** (current terms end 2027-01-11 (Open States)). Find in the code: party primaries nominate, the majority and runoff rule (21-2-501), general election day, when state officers' terms begin, and how the Treasurer is appointed (50-5A).
  - We have now: Primaries and runoffs only inferred from official results (data/ga.yaml:34-43); election day computed (data/ga.yaml:54-57); Treasurer appointment a hand check (data/ga.yaml:75-81); no term start
  - Found:

- [ ] **GA, O.C.G.A. 46-2-1 PSC term schedule; judicial election runoff rule** (added 2026-12-05)
  - Open: <https://advance.lexis.com/> [only opens in a browser]
  - Look for: Find when the Districts 3 and 5 terms won in 2026 end, and the election-code sections for the nonpartisan judicial election and its majority/runoff rule.
  - We have now: Districts 1 and 4 terms end 2029-01-01 from psc.ga.gov pages (data/ga.yaml:580-599, 648-665); Districts 3 and 5 new terms have no ends_on (data/ga.yaml:629-632, 697-711)
  - Found:

#### www.gasupreme.gov (2 items)

- [ ] **GA, Supreme Court justices' first days, appointment or election, CJ and PJ dates** (added 2026-12-05)
  - Open: <https://www.gasupreme.gov/court-information/biographies/justice-nels-s-d-peterson/>
  - Also: <https://www.gasupreme.gov/court-information/biographies/justice-sarah-hawkins-warren/>, <https://www.gasupreme.gov/court-information/biographies/justice-charles-j-bethel/>, <https://www.gasupreme.gov/court-information/biographies/justice-carla-wong-mcmillian/>, <https://www.gasupreme.gov/court-information/biographies/justice-shawn-ellen-lagrua/>, <https://www.gasupreme.gov/court-information/biographies/justice-verda-m-colvin/>, <https://www.gasupreme.gov/court-information/biographies/justice-andrew-a-pinson/>, <https://www.gasupreme.gov/court-information/biographies/justice-benjamin-a-land/>
  - Look for: For each of the eight justices find the first day on the court, whether appointed or elected, and the Chief Justice and Presiding Justice start dates; also whether Bethel is the former state senator.
  - We have now: data/ga.yaml:716-857: names and election results only; no took_office_on or terms
  - Found:

- [x] **GA, Supreme Court FAQ: how CJ and PJ are chosen; term length and start** (added 2026-12-05)
  - Open: <https://www.gasupreme.gov/faq/>
  - Also: <https://www.gasupreme.gov/court-information/history/>
  - Look for: Find how the Chief Justice and Presiding Justice are chosen, the justices' term length, and the day terms begin.
  - We have now: data/ga.yaml:446-459: term_years 6 from the results cycle; CJ/PJ choice inferred from ballots; no term start
  - Review 2026-12-22 (Claude): closed by the constitution PDF (Art. VI, Secs. VI and VII).

#### results.sos.ga.gov (1 item)

- [x] **GA, Certification of the 2026-12-01 House District 151 runoff** (added 2026-12-04)
  - Open: <https://results.sos.ga.gov/results/public/Georgia/elections/12012026GeneralElectionRunoff> [not a refusal: re-check after certification]
  - Look for: **Needed by 2027-01-11** (2027 session convenes 2027-01-11). Re-check the runoff page for "OFFICIAL RESULTS" and confirm Mike Cheokas (Rep) 5,034 over Ethan Wolfe (Dem) 3,916.
  - We have now: data/ga.yaml:338-341: Cheokas 5,034, Wolfe 3,916, "UNOFFICIAL RESULTS" on 2026-12-04
  - Second pass: re-read the Enhanced Voting JSON, https://results.sos.ga.gov/results/public/api/elections/Georgia/12012026GeneralElectionRunoff/data, on 2026-12-07: still "isOfficialResults": false, lastUpdated 2026-12-02T01:52:56Z.
  - Found: (Claude, 2026-12-31) now official: Mike Cheokas (Rep) 5,035, Ethan Wolfe (Dem) 3,918.

### IA (4 items)

#### sos.iowa.gov (1 item)

- [x] **IA, Board of Canvassers' 2026-11-24 adoption and signed certificates for five offices** (added 2026-12-04)
  - Open: <https://sos.iowa.gov/elections/results/index.html> [Cloudflare challenge: a person can still open it]
  - Also: <https://sos.iowa.gov/>
  - Look for: **Needed by 2027-01-01** (Pate's, Smith's and Wettach's terms begin 2027-01-01). Find proof the State Board of Canvassers adopted the canvass on 2026-11-24 and signed certificates for Pate, Wettach, Smith, Naig and Willems; check the official totals match the packet's. (The minutes in row 108 would also prove adoption.)
  - We have now: Totals and unsigned certificates from the Board's packet (another official host): data/ia.yaml:14-34, 516-520, 558-563, 583-587, 610-614, 649-653; adoption and signatures not shown
  - Review 2026-12-28 (Claude): closed by Joe's saved minutes: the State Board of Canvass voted on 2026-11-24 to "officially adopt and accept the Canvass of the votes as it was tabulated". The saved results page is headed "Official Results" and its totals for Pate, Wettach, Smith, Naig and Willems match data/ia.yaml. Signed certificates were not seen and are not needed.

#### state-treasury-ia.municodemeetings.com (1 item)

- [ ] **IA, Minutes of the 2026-11-24 Board of Canvass meeting; 2027-01-11 joint canvass of Governor** (added 2026-12-04)
  - Open: <https://state-treasury-ia.municodemeetings.com/bc-bc/page/board-canvass-meeting-17> [not posted yet: re-check later]
  - Look for: **Needed by 2027-01-01** (certified terms begin 2027-01-01; joint canvass 2027-01-11). Find the posted minutes showing the Board adopted the 2026 canvass; after 2027-01-11, the General Assembly's joint-convention canvass of the Governor and Lieutenant Governor votes (Sand/Muhlbauer).
  - We have now: Minutes not yet posted: data/ia.yaml:30-32; Governor-elect rows wait on the 2027-01-11 canvass: data/ia.yaml:138-151
  - Review 2026-12-28 (Claude): minutes settled (item above). **Still needed: the General Assembly's canvass of Governor and Lieutenant Governor, 2027-01-11 (Claude checks that week).**

#### www.iowacourts.gov (1 item)

- [ ] **IA, Supreme Court: seven justices still sitting, their first days, Christensen's chief-justice date** (added 2026-12-05)
  - Open: <https://www.iowacourts.gov/> [robots.txt closes it to AI agents: a person can still open it]
  - Also: <https://iowacourts.gov/>
  - Look for: Confirm Waterman, Mansfield, Christensen, McDonald, Oxley, McDermott and May all sit in December 2026 with no vacancy or nominating process; find each justice's first day and the date Christensen became chief justice. The court's description is already covered (data/ia.yaml:387-393, Official Register).
  - We have now: Seven from the 2025 Roster (through Nov 2025): data/ia.yaml:670-686; first days left out: data/ia.yaml:694-696; Christensen as chief in 2025 Roster: data/ia.yaml:421-426
  - Review 2026-12-28 (Claude): all seven are on the court's page saved 2026-12-27; Christensen has been chief justice since February 2020. Term ends, each "December 31": 2028 Waterman, Mansfield, Christensen, McDonald; 2030 Oxley, McDermott; 2032 May. **Still needed: exact first days** (the pages give a year or month only; nothing waits on them).

#### www.legis.iowa.gov (1 item)

- [x] **IA, Governor Kim Reynolds's party; first days for Reynolds (May 2017) and Naig (2018)** (added 2026-12-04)
  - Open: <https://www.legis.iowa.gov/resources/officialRegister> [JavaScript challenge page; the Register PDF on the same host loaded]
  - Also: <https://www.legis.iowa.gov/docs/publications/REDBK/1597038.pdf>
  - Look for: **Needed by 2027-01-12** (Reynolds's term ends 2027-01-12). Find Reynolds's party, the exact day she became Governor in May 2017, and Mike Naig's first day as Secretary of Agriculture in 2018.
  - We have now: Reynolds: no party, no took_office_on (data/ia.yaml:469-477); Naig: no took_office_on, 'since November 2018' (data/ia.yaml:604-607)
  - Second pass: the Official Register PDF named under 'Also' is 461 MB (Content-Length 461822730); a 2026-12-07 download stopped at the 60-second limit, so it was not read.
  - Found: (Joe, 2026-12-08) 2025-2026 Official Register (the PDF under 'Also', downloaded in full): Reynolds "(R)" and "Sworn in as Governor on May 24, 2017". Naig: no first day given ("elected ... in November 2018"); still open in manual-checks.md.

### IL (5 items)

#### www.elections.il.gov (2 items)

- [x] **IL, 2024 Supreme Court results (D1 Cunningham, D4 Holder White), justices' parties, 2026 ballot** (added 2026-12-05)
  - Open: <https://www.elections.il.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find certified 2024 results for the First and Fourth District seats, each justice's party label in the 2020, 2022 and 2024 canvasses, and confirm no Supreme Court contest or retention question was on the 2026-11-03 ballot.
  - We have now: 2024 elections inferred, terms not set (data/il.yaml:514-533, 595-613); party left out (il.yaml:468-471); no 2026 contest assumed (il.yaml:486-489)
  - Review 2026-12-28 (Claude): closed by the saved State Board canvasses. Party on the ballot: Neville D and Overstreet R (2020), Rochford D and O'Brien D (2022), Cunningham D and Holder White R (2024). Tailor was appointed, so no party. The 2026 canvass lists no Supreme Court contest or retention.

- [x] **IL, Certified 2026 results for Secretary of State, Comptroller and Treasurer** (added 2026-12-05)
  - Open: <https://www.elections.il.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (current terms end 2027-01-11). Find each candidate with party, totals, the winner and the Board's certification date for the 2026 Secretary of State, Comptroller and Treasurer races.
  - We have now: No 2026 results; no holder-elect (data/il.yaml:370-377, 278-284)
  - Review 2026-12-28 (Claude): closed by the saved "OFFICIAL CANVASS General Election November 3, 2026": Giannoulias (DEM) 2,762,154; Croke (DEM) 2,573,812; Frerichs (DEM) 2,626,211; also Raoul (DEM) 2,630,889 for Attorney General and Pritzker/Mitchell (DEM) 2,582,134. No certification date is printed.

#### lrb.ilga.gov (2 items)

- [x] **IL, Const. Art. VI, Sec. 12 (term start, vacancy, retention) and Secs. 2, 3, 10** (added 2026-12-05)
  - Open: <https://lrb.ilga.gov/Commission/lrb/con6.htm> [robots.txt closed to tools: a person can still open it]
  - Look for: Quote Art. VI, Sec. 12 on the term start, the vacancy rule and retention (no party designation, three-fifths, at the general election before the term ends); confirm Secs. 2, 3 and 10.
  - We have now: Secs. 2, 3, 10 quoted from this page at data/il.yaml:163-166; Sec. 12 not quoted, term dates left "expected, not stated" (il.yaml:472-478)
  - Status 2026-12-21 (Claude, from the data): already settled: Secs. 2, 3 and 10, quoted in data/il.yaml from https://lrb.ilga.gov/Commission/lrb/con6.htm. **Still needed: Art. VI, Sec. 12 quoted (term start, vacancy rule, retention).**
  - Review 2026-12-28 (Claude): closed by the saved Article VI: retention needs "three-fifths of the electors voting on the question", "without party designation", "for a term commencing on the first Monday in December following his election" (Sec. 12(d)); vacancies are filled as the General Assembly provides, else by the Supreme Court (Sec. 12(c)).

- [x] **IL, Const. Art. V, Sec. 2: when the SoS, Comptroller and Treasurer terms begin** (added 2026-12-05)
  - Open: <https://lrb.ilga.gov/Commission/lrb/con5.htm> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (current terms end 2027-01-11 (computed)). Quote the sentence giving when these terms begin (expected: second Monday of January after the election).
  - We have now: Terms 2023-01-09 to 2027-01-11 computed from illinois.gov's Governor rule (data/il.yaml:355-369, 397-454)
  - Review 2026-12-28 (Claude): closed by the saved Article V: these officers "shall hold office for four years beginning on the second Monday of January after their election" = 2027-01-11.

#### experience.arcgis.com (1 item)

- [x] **IL, Party of each sitting Supreme Court justice from the State Board's district map** (added 2026-12-05)
  - Open: <https://experience.arcgis.com/experience/b62f98ad44314d18ade2545833aa498a/> [only opens in a browser]
  - Look for: Read each justice's party (Neville, Cunningham, Rochford, O'Brien, Holder White, Overstreet) on the district-official map.
  - We have now: Party left out for every justice (data/il.yaml:468-471)
  - Found: It doesn't look like the Map shows a Party for the justices.
  - Review 2026-12-28 (Claude): the map has no party (Joe). Closed another way: the State Board canvasses in the first Illinois item give six justices' parties.

### IN (1 item)

#### enr.indianavoters.in.gov (1 item)

- [ ] **IN, Certification of 2026 Secretary of State, Comptroller and Treasurer results** (added 2026-12-04)
  - Open: <https://enr.indianavoters.in.gov/site/index.html> [only opens in a browser]
  - Also: <https://enr.indianavoters.in.gov/site/data/settings.json>
  - Look for: **Needed by 2027-01-01** (Morales, Nieshalla, Elliott terms end 2027-01-01). Find the Secretary of State's certificate to the Governor (IC 3-12-5-7) or the results site switching to "Certified", confirming Bayh, Bailey and Elliott won.
  - We have now: data/in.yaml:80-90 and 459-556: uncertified counts in comments (Bayh, Bailey, Elliott winners); winners and new terms not listed
  - Second pass: re-read https://enr.indianavoters.in.gov/site/data/settings.json on 2026-12-07: still "Certified":"F" (WriteTime 2026-12-03T16:03:50).
  - Review 2026-12-28 (Claude): settings.json still reads "Certified":"F" (written 2026-12-11) on 2026-12-28. Joe's saved AllOfficeResults.json agrees with our counts (Bayh 1,007,815; Bailey 959,833; Elliott 980,239), but it is the same uncertified site. **Still needed: the certification.**
  - Status 2026-12-30 (Claude): still "Certified":"F". Joe chose to list the three winners from the final count, with a note in data/in.yaml, so no office goes empty on 2027-01-01. **Still needed: the certification, to confirm them.**

### KS (1 item)

#### www.kscourts.gov (1 item)

- [ ] **KS, Supreme Court: confirm seven sitting justices, first days, current Chief Justice** (added 2026-12-05)
  - Open: <https://www.kscourts.gov/> [robots.txt closed to AI agents: a person can still open it]
  - Also: <https://kscourts.gov/>
  - Look for: That the seven sitting justices are Standridge, Biles, Wall, Rosen, Luckert, Walsh and Stegall with no vacancy or pending nomination; each justice's first day on the court; who is Chief Justice now (expected Luckert); and the court's own description.
  - We have now: Roster carried from SOS ballots, Rosen and Walsh proven sitting by 2026 filings, others by 2022 retention (data/ks.yaml:700-709); took_office_on left out for all (data/ks.yaml:711-713); no Chief Justice named (data/ks.yaml:408-414); duties from the constitution and KLRD (data/ks.yaml:339-360)
  - Review 2026-12-28 (Claude): The court's pages saved 2026-12-27 show K. Christopher Jayaram (appointed 2026, "Current term August 2026 to January 2029") and no Marla Luckert, whom data/ks.yaml listed in Justice 5 until it was fixed the same day. Eric S. Rosen is Chief Justice (investiture 2026-01-08). The other six justices we list match. No vacancy. **Still needed: Jayaram's exact first day and Luckert's last day** (news lead: she retired 2026-03-28).

### KY (3 items)

#### elect.ky.gov (2 items)

- [x] **KY, Parties of Beshear, Jacqueline Coleman and Adams; Adams's 2023 re-election** (added 2026-12-04)
  - Open: <https://elect.ky.gov/results/2020-2029/Documents/Certification%20of%20Election%20Results%20for%202023%20General%20Election%20Final.pdf> [robots.txt closed to tools: a person can still open it]
  - Also: <https://elect.ky.gov/results/2020-2029/Pages/2023.aspx>
  - Look for: In the certified 2023 general results: the party label for Governor Andy Beshear / Lt. Governor Jacqueline Coleman, Michael G. Adams's party label, and that Adams won re-election as Secretary of State.
  - We have now: Beshear and Coleman have no party (data/ky.yaml:486-488, 508-509); Adams party Republican from a 2016 executive order only (data/ky.yaml:535-540, 546); his re-election not read, current term computed (data/ky.yaml:530-534)
  - Review 2026-12-28 (Claude): closed by the saved 2023 certification: Beshear and Coleman, Democratic Party, 694,482; Michael G. Adams, Republican Party, re-elected 785,237 to 510,090.

- [x] **KY, Supreme Court District 3 2026 result and certification (Lambert); 2026 primary certification** (added 2026-12-05)
  - Open: <https://elect.ky.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-04** (Lambert's current term would end 2027-01-04). The certified 2026-11-03 result for the Third Supreme Court District (Debra Hembree Lambert, expected unopposed) and the 2026 primary certification showing no Third District primary (search lead: /Documents/2026 Primary Certification of Vote Totals Final.pdf).
  - We have now: Result unread, Lambert's term has no end and no holder-elect row (data/ky.yaml:724-739)
  - Review 2026-12-28 (Claude): closed by the saved 2026 certification: "3rd Supreme Court District Nonpartisan Debra Hembree LAMBERT ... Total Votes 97,761", unopposed. The primary certification was not read and is not needed.

#### web.sos.ky.gov (1 item)

- [x] **KY, Lambert's 2026 candidate filing and any other 2026 Supreme Court filers** (added 2026-12-05)
  - Open: <https://web.sos.ky.gov/CandidateFilings/Default.aspx?id=14> [page offers only the 2027 primary: past filings may need another page]
  - Look for: **Needed by 2027-01-04** (Lambert's current term would end 2027-01-04). Lambert's 2026 filing (lead: 'Justice of the Supreme Court 3rd Nonpartisan 11/10/2025') and whether anyone else filed for a 2026 Supreme Court seat.
  - We have now: nothing (data/ky.yaml:724-731)
  - Found: there are no other options in the dropdown other than 2027 primary
  - Review 2026-12-28 (Claude): closed another way: Lambert is the only name on the certified 2026 result (item above), so the filing list is not needed.

### LA (2 items)

#### www.sos.la.gov (2 items)

- [x] **LA, Certified 2026-11-03 results for PSC District 1 and District 5, with promulgation date** (added 2026-12-05)
  - Open: <https://www.sos.la.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://voterportal.sos.la.gov/Graphical>
  - Look for: **Needed by 2027-01-01** (Skrmetta's and Campbell's terms end; winners start 2027-01-01). Find the official vote counts and Secretary of State promulgation date for PSC District 1 (Hilferty R / Norris D / Justin No Party) and District 5 (Atkins R / Green D).
  - We have now: Candidates only, no winners: data/la.yaml:744-754 (District 1), data/la.yaml:852-859 (District 5)
  - Review 2026-12-28 (Claude): the saved Secretary of State results give District 1 Stephanie Hilferty (REP) 176,505, Norris (DEM) 83,259, Justin (NOPTY) 39,984; District 5 John E. Atkins (REP) 161,071, Green (DEM) 111,205. The file does not say official. **Still needed: the promulgation date or a page calling these results official.**
  - Found: (Claude, 2026-12-31) Joe saved the page headed "Official Results" 2026-12-29; both winners listed (#110).

- [ ] **LA, Proof Cole (Dist. 3), McCallum (Dist. 4) and Burris (Dist. 1) were declared elected** (added 2026-12-05)
  - Open: <https://www.sos.la.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-01** (Cole's and McCallum's new terms begin 2027-01-01). Find the Secretary of State's promulgation or commission declaring Cole and McCallum elected for 2027-2036 and Burris elected.
  - We have now: Unopposed per candidate inquiry, promulgation unread, new terms not listed: data/la.yaml:935-947, 963-974; Burris unopposed: data/la.yaml:884-889
  - Review 2026-12-28 (Claude): not in the saved results file: unopposed candidates are not listed there. Still needed as above.

### MD (1 item)

#### www.mdcourts.gov (1 item)

- [ ] **MD, Supreme Court of Maryland: justices page, opinions link, requalification days** (added 2026-12-05)
  - Open: <https://www.mdcourts.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.mdcourts.gov/opinions/opinions>
  - Look for: The day each retained justice requalified (Booth and Biran after 2020, Gould after 2022, Eaves, Fader and Watts after 2024) and Killough's 2026 oath day, and that the opinions page loads for the action link.
  - We have now: Roster already from the Maryland Manual court page (data/md.yaml:539-546); no terms (data/md.yaml:555-559); no action link (data/md.yaml:404-406)
  - Found: the opinions page does load for me. 
  - Review 2026-12-28 (Claude): the saved page lists the same seven justices as our data, the first days in the saved biographies match, and the opinions page loads (Joe). **Still needed: the days the retained justices requalified** (not on these pages; nothing waits on them).

### ME (1 item)

#### www.maine.gov (1 item)

- [x] **ME, 2026 Governor result: SOS tabulation, winner, party, certification date** (added 2026-12-04)
  - Open: <https://www.maine.gov/sos/cec/elec/results/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Also: <https://www.maine.gov/sos/news/>
  - Look for: **Needed by 2027-01-06** (Mills's term ends; new term begins). The Secretary of State's official 2026 tabulation for Governor (winner, party, totals; lead: Hannah Pingree, D), the date statewide results were certified (lead: 2026-11-23), and any statement on whether ranked-choice tabulation was run for any race.
  - We have now: No 2026 winner; Mills's term ends 2027-01-06 (data/me.yaml:152-166); the general for Governor is plurality, not ranked-choice, by statute (data/me.yaml:51-61)
  - Review 2026-12-28 (Claude): closed by the saved "Governor - FINAL" tabulation: Hannah M. Pingree (Democratic) 391,364; Robert B. Charles (Republican) 272,710; Rick Bennett (Independent) 58,241. The file gives no certification date (news lead: 2026-11-23).

### MI (3 items)

#### www.michigan.gov (2 items)

- [x] **MI, 2026 winners for Governor/Lt. Governor, Secretary of State, Attorney General; Proposals 1-2** (added 2026-12-04)
  - Open: <https://www.michigan.gov/sos> [robots.txt closed to tools: a person can still open it]
  - Also: <https://mielections.us/>
  - Look for: **Needed by 2027-01-01** (Whitmer, Gilchrist, Benson and Nessel leave office 2027-01-01). The Board of State Canvassers' certificate of determination and official statewide totals with party labels for Governor/Lieutenant Governor, Secretary of State and Attorney General (leads: Benson/Brinks D, Gilchrist D, Savit D), and the Proposal 1 and 2 results.
  - We have now: No 2026 result listed (data/mi.yaml:31-39); certification on 2026-11-23 is already backed by the SoS GovDelivery release (data/mi.yaml:447-452)
  - Found: (Joe, 2026-12-08) Official results, "Type: STATE GENERAL, OFFICIAL Updated: 11/23/2026", https://mvic.sos.state.mi.us/votehistory/Index?type=C&electionDate=11-3-2026: Benson (D) 2,615,251; Gilchrist (D) SOS 2,551,745; Savit (D) AG 2,472,186. Running mate Winnie Brinks from Kalamazoo County's official results (https://app.enhancedvoting.com/results/public/kalamazoo-county-mi/elections/2026-General-Election). Proposal 1: No 3,144,902, Yes 1,119,401 (failed); Proposal 2: Yes 3,532,141, No 812,604 (passed).

- [x] **MI, Certified 2026 Supreme Court winners (two seats) with statewide totals** (added 2026-12-05)
  - Open: <https://www.michigan.gov/sos> [robots.txt closed to tools: a person can still open it]
  - Also: <https://mi.gov/electionresults>
  - Look for: **Needed by 2027-01-01** (Cavanagh's and Hood's terms end 2027-01-01). The Board of State Canvassers' statement of determination naming the two justices elected for 2027-01-01 to 2035-01-01, with statewide totals (leads: Cavanagh and Hood).
  - We have now: Certification date backed by the GovDelivery release; no winners; Cavanagh and Hood carried with open terms (data/mi.yaml:447-462)
  - Found: (Joe, 2026-12-08) Same official results (https://mvic.sos.state.mi.us/votehistory/Index?type=C&electionDate=11-3-2026): Cavanagh 2,242,991 and Hood 1,938,217 re-elected, over Warren 900,560, Morse-Bills 829,030, White 347,898 and Howe 306,324.

#### senate.michigan.gov (1 item)

- [x] **MI, Senate District 35: vacant or Chedrick Greene (D) since 2026-05-21** (added 2026-12-04)
  - Open: <https://senate.michigan.gov/>
  - Also: <https://mielections.us/>
  - Look for: **Needed by 2027-01-01** (Current Senate terms end 2027-01-01). Whether a 2026 special election seated Chedrick Greene in Senate District 35 (and when), or whether the seat is vacant.
  - We have now: Senate holders come from Open States, which lists Greene from 2026-05-21; the Manual and Senate site show it vacant (data/mi.yaml:254-259)
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) still lists Chedrick Greene (data/mi/legislature/Chedrick-Greene-b5b41ca8-2f16-4df4-9808-66b2a13bfecc.yml, upper District 35 from 2026-05-21). The Senate's https://senate.michigan.gov/senators/all-senators/ (read 2026-12-07) draws its list by script, so it gave no answer.
  - Found: (Joe, 2026-12-08) Settled earlier by Senate Journal No. 46 of 2026-05-21 (Greene's certificate and oath) in PR #71; see "Settled another way" in manual-checks.md. Greene also won the 2026 general for the 2027 term: "Greene, Chedrick (D) 68,308" (https://mvic.sos.state.mi.us/votehistory/Index?type=C&electionDate=11-3-2026).

### MN (4 items)

#### www.sos.mn.gov (2 items)

- [x] **MN, Legislative recounts (House 32A, Senate 4) and Canvassing Board reconvening date** (added 2026-12-04)
  - Open: <https://www.sos.mn.gov/elections-voting/election-results/2026/2026-general-election-results/2026-state-recounts/> [bot CAPTCHA to tools: a person in a browser can open it]
  - Also: <https://electionresults.sos.mn.gov/Select/Recount/Index?ersElectionId=201>
  - Look for: **Needed by 2027-01-04** (legislators' terms begin 2027-01-04). Find the status and results of the House 32A and Senate 4 recounts and the date the Canvassing Board reconvenes (news lead: 2026-12-08).
  - We have now: data/mn.yaml:306-307, 335-336: recounts mentioned from Session Daily 2026-11-19; no outcome
  - Second pass: the House's member list, https://www.house.mn.gov/members/ (read 2026-12-07), lists 'Nolan West (32A, R)' under its Members-Elect tab, so House 32A looks settled for West; the Senate 4 recount and the reconvening date are still open.
  - Status 2026-12-21 (Claude, from the data): already settled: House 32A: Nolan West listed as member-elect after the recount (house.mn.gov/members, read 2026-12-07; research/incoming/leg-mn-2026.md). **Still needed: the Senate 4 recount outcome and the day the Canvassing Board reconvened.**
  - Review 2026-12-28 (Claude): closed by the saved results file: Senate 4 Austin Peterson (R) 18,143, Rob Kupec (DFL) 18,138; House 32A Nolan West (R) 11,840, Amanda Matchett (DFL) 11,827. The Secretary of State set the board's second meeting for 2026-12-08, and news reports it certified the recount that day. Open States still lists Kupec: see the January legislature sweep.

- [ ] **MN, How Associate Justice 2 came off the 2026 ballot** (added 2026-12-05)
  - Open: <https://www.sos.mn.gov/> [bot CAPTCHA to tools: a person in a browser can open it]
  - Also: <https://mncourts.gov/>
  - Look for: **Needed by 2027-01-04** (Gaitas's Associate Justice 2 term would end 2027-01-04). Find the 2026 candidate filings for Associate Justice 2 or any order or notice explaining why the seat was not on the 2026 ballot.
  - We have now: data/mn.yaml:761-774: seat absent from all Freeborn ballot styles and Hennepin's list; reason unknown
  - Review 2026-12-28 (Claude): not in the saved files; the results list only Associate Justices 1 and 4. Still needed as above.

#### electionresults.sos.mn.gov (1 item)

- [x] **MN, 2026 canvass: Lt. Gov., Secretary of State, Attorney General, State Auditor winners** (added 2026-12-04, 2026-12-05)
  - Open: <https://electionresults.sos.mn.gov/20261103> [bot CAPTCHA to tools: a person in a browser can open it]
  - Also: <https://www.sos.mn.gov/elections-voting/election-results/2026/2026-general-election-results/>, <https://www.sos.mn.gov/elections-voting/election-results>
  - Look for: **Needed by 2027-01-04** (new executive terms begin 2027-01-04). From the State Canvassing Board report or certified results, get the winners, party labels and totals for Governor/Lieutenant Governor, Secretary of State, Attorney General and State Auditor, and the certification date (expected 2026-11-19). Also: Get the certified totals (including write-ins) for Associate Justice 1 (Hennesy) and Associate Justice 4 (Thissen) and the certification date.
  - We have now: Governor-elect Klobuchar (DFL) and 2026-11-19 certification from House Session Daily (data/mn.yaml:521-541, 33-47); the other four winners not listed
  - Review 2026-12-28 (Claude): closed by the saved pages: certified 2026-11-19. Statewide sums of the 87 counties: Klobuchar/Schierer (DFL) 1,570,672; Simon (DFL) 1,530,090; Ellison (DFL) 1,521,927; Auditor Zack Filipovich (DFL) 1,474,891 over Jensen (R) 1,230,300; Hennesy 1,640,269 and Thissen 1,621,253, unopposed.

#### mncourts.gov (1 item)

- [ ] **MN, Who holds the Chief Justice seat since 2026-10-01; Aligada's seat; roster with seats** (added 2026-12-05)
  - Open: <https://mncourts.gov/about-the-courts/newsandannouncements/gaitas-begins-tenure-as-chief-justice-aligada-joins-supreme-court> [robots.txt closed to tools: a person can still open it]
  - Also: <https://mncourts.gov/about-the-courts/newsandannouncements/theodora-gaitas-named-next-minnesota-supreme-court-chief-justice>
  - Look for: **Needed by 2027-01-04** (Gaitas's Associate Justice 2 term would end 2027-01-04). Confirm who became Chief Justice after Hudson retired 2026-09-30 and from when (lead: Gaitas, effective 2026-10-01), Aligada's seat number (lead: Associate Justice 2), and the current roster with seat numbers.
  - We have now: data/mn.yaml:601-608: no Chief Justice row; data/mn.yaml:647-668 Aligada with no seat; data/mn.yaml:761-781 Gaitas with no seat or term
  - Found:

### MO (2 items)

#### enr.sos.mo.gov (2 items)

- [x] **MO, State Auditor 2026: statewide count, Board of State Canvassers' statement, winner** (added 2026-12-04)
  - Open: <https://enr.sos.mo.gov/> [Cloudflare challenge on robots.txt: a person can still open it]
  - Also: <https://www.sos.mo.gov/>
  - Look for: **Needed by 2027-01-11** (Fitzpatrick's term ends 2027-01-11 (Board statement due 2026-12-08)). Find the statewide official count and the Board's statement for State Auditor: whether Scott Fitzpatrick (R) beat Quentin Wilson (D) and Dustin Coffell (L), to add the 2027-01-11 to 2031-01-13 term.
  - We have now: County counts only (Kansas City, Jackson County) and news lead: data/mo.yaml:263-266, 537-545
  - Found: (Joe, 2026-12-08) Fitzpatrick (Republican) 1,063,466 (50.894%) over Wilson and Coffell; "Official Results As announced by the Board of State Canvassers on December 04, 2026".

- [x] **MO, Supreme Court Judge Paul C. Wilson's 2026 retention: statewide totals and Board statement** (added 2026-12-05)
  - Open: <https://enr.sos.mo.gov/> [Cloudflare challenge on robots.txt: a person can still open it]
  - Also: <https://www.sos.mo.gov/>
  - Look for: **Needed by 2027-01-01** (Wilson's term ends 2026-12-31 (Board statement due 2026-12-08)). Find the statewide Yes/No totals and the Board of State Canvassers' statement; if retained, add the 2027-01-01 to 2038-12-31 term.
  - We have now: County counts only, term left open: data/mo.yaml:675-694
  - Found: (Joe, 2026-12-08) Retained: Yes 1,162,969 (62.840%), No 687,720 (37.160%); same Board statement of December 04, 2026.

### MS (3 items)

#### www.sos.ms.gov (1 item)

- [ ] **MS, 2026 general and 2026-12-01 runoff: House 70/77 specials** (added 2026-12-04)
  - Open: <https://www.sos.ms.gov/elections/electionresults_aspx/elections_results_2026_general.aspx> [blocks tools (Cloudflare): a person can still open it]
  - Look for: Whether special elections for House Districts 70 and 77 were held on 2026-11-03 or 2026-12-01 and who won; the absence of a Supreme Court race is already covered.
  - We have now: No Supreme Court race in 2026 from the SOS qualifying release, runoff sample ballot and county summaries (data/ms.yaml:679-692); 70 and 77 vacant, specials unknown (data/ms.yaml:431-436)
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) ended Bo Brown (District 70) and Price Wallace (District 77) on 2026-07-29 (data/ms/retired/Bo-Brown-b8541474-47fd-4dd2-8576-53b7fe911039.yml, Price-Wallace-35bf01bd-be16-4ce6-b07c-bfff3d25e7e3.yml) and lists no successor.
  - Status 2026-12-21 (Claude, from the data): already settled: the specials were held 2026-11-03 and went to 2026-12-01 runoffs, Cheatham v. Lott (HD70) and Dunn v. Sullivan (HD77) (research/incoming/leg-ms-2026.md). **Still needed: the runoff winners, certification and oath days.**
  - Review 2026-12-28 (Claude): the saved certificates are for the 2026-11-03 first round (HD70 Cheatham 3,427, Lott 2,432; HD77 Sullivan 3,364, Dunn 2,758), not the runoffs. Open States now lists Marcus Cheatham (70) and Melissa Sullivan (77), so both seats load without us. **Still needed: the 2026-12-01 runoff certificates, as confirmation only.**

#### billstatus.ls.state.ms.us (1 item)

- [x] **MS, House vacancies: Districts 41, 70, 77; were 70 and 77 filled?** (added 2026-12-04)
  - Open: <https://billstatus.ls.state.ms.us/members/h_roster.pdf> [scanned PDF]
  - Look for: On the roster, which districts are vacant (41, 70, 77?) and whether 70 and 77 show members elected on 2026-11-03.
  - We have now: 70 and 77 vacant after deaths (data/ms.yaml:431-436); 41 not noted as vacant
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) still lists Kabir Karriem in District 41 (data/ms/legislature/Kabir-Karriem-a1fef221-e3ca-4598-a7f9-cf6862b3007a.yml, no end_date) and has Districts 70 and 77 ending 2026-07-29 with no successor.
  - Found: (Claude, 2026-12-21, settled in the data, no hand check needed) As of 2026-12-07: District 41 is filled (Kabir Karriem, on the House member gallery and voting 2026-12-02); the 2026-12-02 House roll call reads "Vacancies--2." (https://billstatus.ls.state.ms.us/20262E/pdf/votes/house/0010003.pdf), Districts 70 and 77, which Open States already lists empty (data/ms.yaml, overrides comment, #71; research/incoming/leg-ms-2026.md). Whether the 2026-12-01 runoff winners have been sworn in since is asked in the House 70/77 specials item above.

#### www.psc.ms.gov (1 item)

- [ ] **MS, PSC: Brown, Stamps, Carr still serve; complaint form** (added 2026-12-05)
  - Open: <https://www.psc.ms.gov/> [blocks tools (Cloudflare): a person can still open it]
  - Look for: That the commissioners page lists Chris Brown, DeKeither Stamps and Nelson Wayne Carr; the utility complaint form address for an action link. What the PSC regulates is already covered by statute.
  - We have now: Holders from the SOS 2023 recapitulation, still serving unconfirmed (data/ms.yaml:891-895); duties from Miss. Code 77-3-5 (data/ms.yaml:534-541); no action link (data/ms.yaml:546-547)
  - Found:

### MT (1 item)

#### sosmt.gov (1 item)

- [ ] **MT, Secretary of State: duties text, Jacobsen's first day and party, 2026 Board certification** (added 2026-12-04, 2026-12-05)
  - Open: <https://sosmt.gov/> [Cloudflare firewall block: a person can still open it]
  - Look for: **Needed by 2027-01-04** (members elected 2026 begin 2027-01-04 (Board due 2026-11-30)). Find the Board of State Canvassers' 2026 certification and official canvass (25 Senate, 100 House seats); also the office's own duties text, Jacobsen's page (first day, expected 2021-01-04, and party), and a 2024 statewide canvass with party labels. Also: Find the Board's certification and statewide canvass for PSC District 1 (Pattison over Cheek), District 5 (Bukacek over Hamm) and Justice #4 (Eddy over Wilson).
  - We have now: Duties from MCA only: data/mt.yaml:193-197; Jacobsen first day computed, party from one county: data/mt.yaml:614-627; certification a hand check: data/mt.yaml:27-30, 721-726
  - Review 2026-12-28 (Claude): her page confirms the first day we list: "became Montana's 22nd Secretary of State on January 4, 2021". The saved workbook is a ballot count check, not candidate results. **Still needed: the Board's certified canvass and a page with her party.**

### NC (2 items)

#### dl.ncsbe.gov (1 item)

- [ ] **NC, State Board canvass folders: signed certificate, and 2026-12-04 supplemental canvass** (added 2026-12-04)
  - Open: <https://dl.ncsbe.gov/?prefix=State_Board_Meeting_Docs/2026-11-24/Canvass/> [only opens in a browser]
  - Also: <https://dl.ncsbe.gov/?prefix=State_Board_Meeting_Docs/2026-12-04/>
  - Look for: **Needed by 2027-01-01** (House District 62 seat taken 2027-01-01). List the files in the 2026-11-24 canvass folder (any signed certificate or abstract) and the 2026-12-04 meeting folder (the supplemental canvass for House District 62 and DA District 21).
  - We have now: 2026 Canvass Report PDF from that folder is cited (data/nc.yaml:858); supplemental canvass result not posted when read (nc.yaml:29-32, 436-440)
  - Second pass: NCSBE's release of 2026-11-24 (https://www.ncsbe.gov/news/press-releases/2026/11/24/state-board-unanimously-certifies-midterm-elections, read 2026-12-07) certified every contest 'except for contests still under recount', naming 'N.C. House District 62 (Guilford County)'; the 2026-12-04 agenda lists 'Supplemental canvass of November 3, 2026, general election'. No later release was posted when read.
  - Review 2026-12-28 (Claude): the saved canvass slides and the 2026-12-04 meeting notice hold no certificate and no supplemental result. Still needed as above.

#### www.ncsbe.gov (1 item)

- [ ] **NC, House District 62 recount result and who takes the seat on 2027-01-01** (added 2026-12-04)
  - Open: <https://www.ncsbe.gov/> [not a refusal: found while drafting]
  - Look for: **Needed by 2027-01-01** (new House term begins 2027-01-01). Find the recount result for House District 62 (Headen vs. Blust) and the winner taking the seat 2027-01-01.
  - We have now: Pre-recount totals and Open States' incumbent Blust at data/nc.yaml:436-440
  - Second pass: see the NCSBE note under 'State Board canvass folders': no release on the House District 62 result yet (press-release list read 2026-12-07).
  - Review 2026-12-28 (Claude): the saved results page still has the pre-recount totals (Headen 21,426, Blust 21,157). News of 2026-11-24 says Headen gained in both recounts. Open States and the House site still list Blust. **Still needed: the State Board's 2026-12-04 supplemental canvass.**

### NH (2 items)

#### www.nh.gov (1 item)

- [ ] **NH, Constitution: Governor's term start, canvass, term limit, succession, chambers** (added 2026-12-04)
  - Open: <https://www.nh.gov/glance/state-constitution> [robots.txt closed to tools (Akamai): a person can still open it]
  - Look for: **Needed by 2027-01-06** (Ayotte's term ends; new term begins). Part II Arts. 41-43 (Governor's term, the day it begins, canvass, any term limit) and Art. 49 (succession); Arts. 67, 3, 9, 11, 25-26 and the AG article only to confirm rules already sourced to statutes and manuals.
  - We have now: Governor's term start and term limit a hand check (data/nh.yaml:97-100); Organization Day from House Calendar No. 1 citing Part 2, Art. 3 (data/nh.yaml:137-146); AG appointed per RSA 21-M:3 (data/nh.yaml:70-72); SOS and Treasurer elected by the legislature per the Orientation Manual (data/nh.yaml:61-68)
  - Review 2026-12-28 (Claude): the saved Arts. 41 to 59 settle the canvass (returns go to the legislature "on the first Wednesday following the first Tuesday of January" = 2027-01-06, Art. 42) and succession (Arts. 49, 49-a); no term limit appears in them. They do not state the day the term begins. Nothing more needed from Joe: Claude decides with Joe how to source the start day.

#### www.sos.nh.gov (1 item)

- [x] **NH, 2026 Governor result (winner, party, totals) and any recount** (added 2026-12-04)
  - Open: <https://www.sos.nh.gov/> [robots.txt closed to tools (Akamai): a person can still open it]
  - Look for: **Needed by 2027-01-06** (returns canvassed; Ayotte's term ends). Official 2026 general results for Governor (lead: Kelly Ayotte, R, over Cinde Warmington, D) and whether any RSA 660 recount is pending.
  - We have now: No 2027 term; results pending (data/nh.yaml:49-58); Ayotte's current term from Open States to 2027-01-06 (data/nh.yaml:106-115)
  - Review 2026-12-28 (Claude): closed by the saved state summary: Kelly Ayotte (r) 324,734; Cinde Warmington (d) 297,834; Stephen Villee (l) 9,630. No recount is mentioned.

### NJ (1 item)

#### www.nj.gov (1 item)

- [ ] **NJ, Lt. Governor Shirley U. Emehelu's party** (added 2026-12-04)
  - Open: <https://www.nj.gov/governor/news/2026/approved/20261109a.shtml> [not a refusal: the page has no party; another official page is needed]
  - Look for: Any official page that states Emehelu's party; the appointment release and bios give none.
  - We have now: Party left out (data/nj.yaml:323-325)
  - Found: found her bio page, but no party listed - assuming Democrat, but didn't find anything to indicate that
  - Review 2026-12-28 (Claude): her official page has no party either. We list a party only from an official source, so it stays blank. Nothing more for Joe to do.

### NV (2 items)

#### www.nvsos.gov (1 item)

- [x] **NV, SOS copy of the 2026 canvass and certificates of election; SQ 6 and 7 results** (added 2026-12-04, 2026-12-05)
  - Open: <https://www.nvsos.gov/> [bot challenge: only opens in a browser]
  - Look for: **Needed by 2027-01-04** (new executive terms begin 2027-01-04). Find the Secretary of State's official canvass/abstract and certificates of election for 2026, plus the statewide results of State Questions 6 and 7. Also: Find the Secretary of State's official abstract or certificates of election for 2026 (Seats B and D among them).
  - We have now: nothing (canvass unread, data/nv.yaml:28-31)
  - Found: (Joe, 2026-12-08) "State of Nevada 2026 Official General Election Returns", the abstract canvassed by the Supreme Court justices on 2026-11-24, https://www.nvsos.gov/home/showpublisheddocument/22548/639317976743400000. Ballot Question No. 6: Yes 678,152 (63.57%), No 388,571; No. 7: Yes 667,463 (62.14%), No 406,720. Certificates of election: not read; still open in manual-checks.md.

#### silverstateelection.nv.gov (1 item)

- [x] **NV, 2026 statewide results and canvass for the six executives; add holders-elect** (added 2026-12-04, 2026-12-05)
  - Open: <https://silverstateelection.nv.gov/> [bot challenge: only opens in a browser]
  - Look for: **Needed by 2027-01-04** (new executive terms begin 2027-01-04). Read the statewide results and the 2026-11-24 Supreme Court canvass for Governor, Lt. Governor, Secretary of State, Treasurer, Controller and Attorney General; name each winner. Also: Read the statewide result for Seats B (Pickering) and D (Herndon), both unopposed, and the canvass/Governor's certificates, so both new terms can be added.
  - We have now: No 2026 winner listed; only Clark and Washoe counts read (data/nv.yaml:28-45, :504-511)
  - Found: (Joe, 2026-12-08) Same abstract (https://www.nvsos.gov/home/showpublisheddocument/22548/639317976743400000): Governor Aaron D. Ford (DEM) 568,433; Lt. Governor Sandra Jauregui (DEM) 595,050; SOS Aguilar (DEM) 622,251; Treasurer Tya Mathis-Coleman (DEM) 599,162; Controller Michael MacDougall (DEM) 589,213; AG Nicole Jeanette Cannizzaro (DEM) 613,597. Seats B and D: Pickering 657,703 and Herndon 657,584, both unopposed.

### NY (2 items)

#### nyenr.elections.ny.gov (1 item)

- [x] **NY, Latest official statewide 2026 count for the four statewide offices** (added 2026-12-04)
  - Open: <https://nyenr.elections.ny.gov/> [bot challenge: only opens in a browser]
  - Look for: **Needed by 2027-01-01** (new terms begin 2027-01-01). Read the statewide count for Governor/Lt. Governor, Comptroller and Attorney General to fill the holders-elect.
  - We have now: NYC-only counts; no holder-elect (data/ny.yaml:145-154, :259-261, :347-349)
  - Found: (Joe, 2026-12-17) Certified 2026-12-09: Hochul/Adams 3,795,641, DiNapoli 4,021,252 and James 3,774,469 votes won.

#### www.elections.ny.gov (1 item)

- [x] **NY, State Board of Canvassers' certification of the 2026 statewide results** (added 2026-12-04)
  - Open: <https://www.elections.ny.gov/> [bot challenge: only opens in a browser]
  - Also: <https://elections.ny.gov/>
  - Look for: **Needed by 2026-12-15** (Election Law 9-216(2) deadline). Find the certification: date, statewide totals per party line for Governor/Lt. Governor, Comptroller and Attorney General, and the persons determined elected.
  - We have now: No 2026 winner or new term; NYC-only certified counts in comments (data/ny.yaml:21-35, :149-154)
  - Found: (Joe, 2026-12-17) Certified 2026-12-09: Hochul/Adams 3,795,641, DiNapoli 4,021,252 and James 3,774,469 votes won.

### OH (3 items)

#### www.legislature.ohio.gov (1 item)

- [x] **OH, Senate District 13 and House District 89: vacant, and since when** (added 2026-12-04)
  - Open: <https://www.legislature.ohio.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-01** (new legislative terms begin 2027-01-01). Whether Senate District 13 and House District 89 are vacant, and since when.
  - We have now: Notes only that Open States listed no member (data/oh.yaml:340-341, 363-365)
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) ended Nathan Manning (Senate 13) on 2026-08-12 and D.J. Swearingen (House 89) on 2026-10-04, end_reason 'resigned to take a position at the U.S. Department of Justice' (data/oh/retired/Nathan-H-Manning-d3508136-3927-461f-a2f0-a85665845ab1.yml, D-J-Swearingen-cb2ddd04-e5b0-4c96-b217-d02b732eb896.yml), with no successor; whether either seat was filled by appointment is still open.
  - Status 2026-12-21 (Claude, from the data): already settled: SD13 is vacant, read by Joe 2026-12-08 (manual-checks.md, Checked by hand). **Still needed: the day SD13 became vacant; for HD89, Swearingen's resignation date and whether Stidham was seated.**
  - Found: (Joe, 2026-12-08) Senate District 13 is vacant: https://www.legislature.ohio.gov/members/senate-directory reads "Vacant District 13 | R" (screenshot); since when is still open. House District 89: a possible appointee, "Caleb Stidham", was seen, but https://ohiohouse.gov/members/caleb-stidham would not load, so it is unconfirmed. Both still open in manual-checks.md.
  - Found: (Claude, 2026-12-31) both seats have members from 2027-01-01 (#118), so the old vacancies no longer show.

#### www.ohiosos.gov (1 item)

- [ ] **OH, Official canvass of 2026 executive races; Senate President's January declaration** (added 2026-12-04)
  - Open: <https://www.ohiosos.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://data.ohiosos.gov/>
  - Look for: **Needed by 2027-01-11** (2026 winners' terms begin 2027-01-11 (computed)). The SOS official canvass (due 2026-12-04, R.C. 3505.35) with statewide totals for Governor/Lt. Governor, AG, Auditor, SOS and Treasurer; then the Senate President's January declaration (R.C. 3505.34) and certificates of election.
  - We have now: No winner listed; only unofficial feed noted (data/oh.yaml:29-48, 128-134)
  - Status 2026-12-21 (Claude, from the data): already settled: the official canvass, read by Joe 2026-12-08; holders-elect added in #85. **Still needed: the Senate President's declaration (R.C. 3505.34) and the certificates of election, due early January 2027.**
  - Found: (Joe, 2026-12-08) Official canvass found (https://publicfiles.ohiosos.gov/election-results/past-elections/2026/General%20Election:%20November%203,%202026/group1/statewide-races-summary.xlsx): Acton/Pepper (D) 2,460,474, Kulewicz (D) AG 2,339,658, LaRose (R) Auditor 2,339,850, Russo (D) SOS 2,340,984, Walsh (D) Treasurer 2,336,832; holders-elect listed from it. Still open: the Senate President's declaration and the certificates of election, due in the first week of January; kept open in manual-checks.md.

#### liveresults.ohiosos.gov (1 item)

- [x] **OH, Official canvass of the 2026 Supreme Court races (Zayas v. Hawkins, Brunner v. O'Donnell)** (added 2026-12-06)
  - Open: <https://liveresults.ohiosos.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.ohiosos.gov/>
  - Look for: **Needed by 2027-01-01** (Hawkins's term ends 2026-12-31). The SOS official canvass and declaration with statewide totals for the terms commencing 01/01/2027 (Zayas vs. Hawkins) and 01/02/2027 (Brunner vs. O'Donnell), any recount, and certificates of election.
  - We have now: Unofficial statewide counts and Franklin's certified count; no new rows yet (data/oh.yaml:707-719, 776-789)
  - Found: (Joe, 2026-12-08) Secretary of State's "November 3, 2026 General Official Canvass", https://publicfiles.ohiosos.gov/election-results/past-elections/2026/General%20Election:%20November%203,%202026/group1/statewide-races-summary.xlsx: term commencing 01/01/2027 "Marilyn Zayas (D) 2,362,069; Daniel R. Hawkins (R) 2,244,252"; 01/02/2027 "Jennifer Brunner (D) 2,379,053; Colleen O'Donnell (R) 2,228,289". No margin within automatic-recount range.

### OK (5 items)

#### www.okhouse.gov (2 items)

- [x] **OK, Both chambers: the 2026 class (took office 2026-11-18) is missing from Open States** (added 2026-12-04)
  - Open: <https://www.okhouse.gov/> [not a refusal; the Senate site shows a JavaScript challenge to tools]
  - Also: <https://oksenate.gov/>, <https://github.com/openstates/people/tree/main/data/ok/legislature>
  - Look for: **Needed by 2026-12-15** (curate both chambers if Open States has not listed the 2026 class by mid-December). Check whether Open States lists the 2026 class; if not, get both chambers' current rosters (name, district, party) from the House and Senate sites to curate them.
  - We have now: data/ok.yaml:396-408, 435-445: Open States folder last updated 2026-10-22; still lists Kevin West in House District 54
  - Second pass: the House part can now be read by tools: https://www.okhouse.gov/representatives (read 2026-12-07) carries the '61st Legislature' ("current": true) with all 101 districts, names and parties in its page data, e.g. District 54 Heath Kufahl (Republican). Open States still lags (latest OK role start 2026-06-26). Only the Senate (oksenate.gov, JavaScript challenge) still needs a person.
  - Status 2026-12-21 (Claude, from the data): already settled: the House: 24 overrides from https://www.okhouse.gov/representatives, read 2026-12-07 (#71). **Still needed: the Senate roster, all 48 seats (oksenate.gov refuses tools).**
  - Found: (Claude, 2026-12-31) Open States now lists the 2026 class in both chambers, 101 House and 48 Senate seats, one person each.

- [x] **OK, House Districts 77 and 99 and Senate District 24: who holds each seat** (added 2026-12-05)
  - Open: <https://www.okhouse.gov/> [not a refusal; the Senate site shows a JavaScript challenge to tools]
  - Also: <https://oksenate.gov/>
  - Look for: Find the current member for House Districts 77 and 99 and Senate District 24, or the date each became vacant.
  - We have now: nothing (Open States lists no current member; data/ok.yaml:396-445 relies on Open States)
  - Second pass: the House part is answered by https://www.okhouse.gov/representatives (read 2026-12-07, 61st Legislature): District 77 Kristina Gabriel (Democrat), District 99 Herschel Brown (Democrat). Open States (openstates/people at commit dc7154a (2026-12-04)) ended John Waldron (77) 2026-10-01, Ajay Pittman (99) 2026-02-11 and Darrell Weaver (Senate 24) 2026-07-29. Only Senate District 24 remains.
  - Status 2026-12-21 (Claude, from the data): already settled: HD77 Kristina Gabriel and HD99 Herschel Brown, since 2026-11-18, from okhouse.gov member pages (#71). **Still needed: who holds Senate District 24, or the day it became vacant.**
  - Found: (Claude, 2026-12-31) Senate District 24 is Jon Painter since 2026-11-18 (Open States).

#### execleg.sos.ok.gov (1 item)

- [ ] **OK, 2026 retention declarations filed with the Secretary of State** (added 2026-12-06)
  - Open: <https://execleg.sos.ok.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (retained judges' new terms begin 2027-01-11). Find who filed 2026 retention declarations (Kane, Kuehn, Darby, Hudson, Jett?) and confirm Lumpkin did not file.
  - We have now: data/ok.yaml:999-1008, 1078-1090: Jett's 2026 retention only computed; Lumpkin off the ballot per court release (data/ok.yaml:1253-1264)
  - Found:

#### results.okelections.us (1 item)

- [x] **OK, Certified 2026 results: Lt. Gov., AG, Treasurer, Insurance winners; all totals** (added 2026-12-04, 2026-12-06)
  - Open: <https://results.okelections.us/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://results.okelections.gov/>
  - Look for: **Needed by 2027-01-11** (new executive terms begin 2027-01-11). Read the certified 2026-11-03 results: winners for Lieutenant Governor, Attorney General, State Treasurer and Insurance Commissioner; totals for all eight executive contests; confirm Mazzei, Franklin and West; the Corporation Commission, Supreme Court and Court of Criminal Appeals retention results; SQ 845 and 847. Also: Read the certified result for Corporation Commissioner (lead: Brad Boles (R) 647,395 over Rhonda Eastman (D) 460,830) and the June 16 primary and Aug. 25 runoff; retention results for Kane, Kuehn, Darby, Jett (if on the ballot) and Hudson; confirm Lumpkin was not on the ballot; SQ 845 result.
  - We have now: Mazzei (data/ok.yaml:679-702), Franklin (data/ok.yaml:790-815) and West (data/ok.yaml:836-860) named on other official pages; certification 2026-11-10 (data/ok.yaml:23-42); the four other winners and all totals missing
  - Found: (Claude, 2026-12-31) Joe saved the official results 2026-12-29; winners and totals recorded (#110).

#### www.oscn.net (1 item)

- [ ] **OK, Supreme Court roster and oath dates; Art. 7B, Art. 9 Sec. 15; 20 O.S. 2, 3, 35; CCA term start** (added 2026-12-06)
  - Open: <https://www.oscn.net/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-01** (Lumpkin's term ends January 1, 2027 per the court). Find oath dates for all nine justices, the Chief and Vice Chief Justices for 2025-2026 and 2027-2028, an action link, Const. Art. 7B Secs. 2, 3, 5 and Art. 9 Sec. 15, 20 O.S. 2, 3 and 35 and the CCA district statute (term start second Monday vs January 1), and the 2010 Corporation Commission term-limit statute.
  - We have now: No took_office_on for any justice (data/ok.yaml:990-997); CJ/VCJ from leads only (data/ok.yaml:553-557); term-start conflict open (data/ok.yaml:613-619); term-limit statute unread (data/ok.yaml:487-490)
  - Found:

### OR (1 item)

#### sos.oregon.gov (1 item)

- [x] **OR, Certified 2026 general results, Governor's result per the Speaker, 2027 inauguration** (added 2026-12-04)
  - Open: <https://sos.oregon.gov/elections/Pages/historical-data.aspx> [not a refusal: not yet certified on 2026-12-04]
  - Also: <https://results.oregonvotes.gov/>
  - Look for: **Needed by 2027-01-11** (Kotek's current term ends 2027-01-11 (Open States); certification due 2026-12-10). After 2026-12-10: the Secretary of State's certified 2026 general results; the Governor's result as published by the Speaker before the Legislative Assembly (Art. V, Sec. 4); and the 2027 inauguration date.
  - We have now: Unofficial count only, no winner or new term listed (data/or.yaml:26-35, 137-151)
  - Found: (Joe, 2026-12-30) saved both official abstracts; totals are in data/or.yaml. Still to check: the House Journal of 2027-01-11 for the day the Governor's term began.

### PA (6 items)

#### www.palegis.us (3 items)

- [ ] **PA, Constitution Art. II, Secs. 2-4 and Art. IV term rules; Election Code certification** (added 2026-12-04)
  - Open: <https://www.palegis.us/> [robots.txt answers 403: a person can still open it]
  - Also: <https://www.legis.state.pa.us/WU01/LI/LI/CT/HTM/00/00.HTM>
  - Look for: **Needed by 2026-12-01** (legislators' terms likely began 2026-12-01; Governor's 2027-01-19). Read Art. II, Secs. 2-4 (legislative term start, lead 1 December; term lengths; session start), Art. IV, Secs. 1-5, 4.1, 8 (Governor/Lt. Governor term from third Tuesday of January, lead 2027-01-19; joint election; term limit; AG term; Sec. 2 returns before the General Assembly) and 25 P.S. 3159. Closed primaries are already covered (data/pa.yaml:53-58, pa.gov).
  - We have now: Term starts only leads, not written: data/pa.yaml:68-79; closed primaries settled: data/pa.yaml:53-58
  - Found:

- [x] **PA, Legislature: rosters with members elected 2026, 2027 session start, roll-call URL pattern** (added 2026-12-04)
  - Open: <https://www.palegis.us/> [robots.txt answers 403: a person can still open it]
  - Also: <https://www.pasen.gov/>, <https://github.com/openstates/people/tree/main/data/pa/legislature>
  - Look for: **Needed by 2026-12-15** (chambers turn curated if Open States lags by about 2026-12-15). Find both chambers' member lists showing the members elected 2026-11-03 (lead: sworn in 2026-12-01), the 2027 session-start date, and the roll-call URL pattern. Also: If Open States has not listed the 2026 class by mid-December 2026, read both chambers' rosters (with Open States ids for returning members) to curate them.
  - We have now: Open States still lists 2025-2026 members: data/pa.yaml:313-327, 351-354
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) has no PA role starting after 2026-08-18, so it still lacks the 2026 class.
  - Found: (Claude, 2026-12-31) Open States lists the 2026 class from 2026-12-01; checked against the House Democrats' list (114 of 114) and Philadelphia's results (23 of 23).

- [ ] **PA, Constitution Art. V, Secs. 10(d), 13, 15, 16(b) (justices' terms, retention, retirement); 66 Pa.C.S. 301** (added 2026-12-06)
  - Open: <https://www.palegis.us/> [robots.txt answers 403: a person can still open it]
  - Look for: Read Art. V, Secs. 10(d), 13, 15 (term start, lead first Monday of January) and 16(b) (retirement at 75 and when it takes effect), to compute justices' term days and next retention dates; and 66 Pa.C.S. 301 (PUC appointment).
  - We have now: Term days and took_office_on left out (months only): data/pa.yaml:394-395, 441-446; PUC appointment from puc.pa.gov, statute unread: data/pa.yaml:368-382
  - Found:

#### www.electionreturns.pa.gov (2 items)

- [ ] **PA, Official 2026 returns with party labels: Governor/Lt. Governor and every legislative seat** (added 2026-12-04)
  - Open: <https://www.electionreturns.pa.gov/> [Incapsula challenge: a person can still open it]
  - Look for: **Needed by 2027-01-19** (Shapiro's current term ends 2027-01-19). Find the official 2026 returns with party labels for Governor/Lieutenant Governor and every Senate and House seat, and their official status once certified.
  - We have now: Counties' reported Governor totals from the audit report, not certified: data/pa.yaml:128-139
  - Found:

- [ ] **PA, 2025 retention totals (Donohue, Dougherty, Wecht); justices' first-election party labels** (added 2026-12-06)
  - Open: <https://www.electionreturns.pa.gov/> [Incapsula challenge: a person can still open it]
  - Look for: Find the official 2025-11-04 yes/no totals for Donohue, Dougherty and Wecht, and each justice's first contested election returns with party labels (Todd 2007, Donohue/Dougherty/Wecht 2015, Mundy 2017, Brobson 2021, McCaffery 2023).
  - We have now: Retention certified (2025-12-08 release), totals unread: data/pa.yaml:580-587, 605-606, 621-622; party left out for all seven: data/pa.yaml:525-529
  - Found:

#### www.pa.gov (1 item)

- [ ] **PA, Secretary of the Commonwealth's certification of the 2026 general election** (added 2026-12-04)
  - Open: <https://www.pa.gov/agencies/dos/newsroom> [only opens in a browser; release may not be out yet]
  - Look for: **Needed by 2027-01-19** (Shapiro's and Davis's current terms end 2027-01-19). Find the press release and signed certificate (2024's came 2024-12-04), and any January declaration of the Governor/Lt. Governor result by the General Assembly; then add Shapiro's and Davis's 2027 terms.
  - We have now: Not certified when read: data/pa.yaml:20-32; plan for Shapiro and Davis rows: data/pa.yaml:136-148
  - Found:

### RI (1 item)

#### www.rilegislature.gov (1 item)

- [x] **RI, House District 31: who holds it, or since when it is vacant** (added 2026-12-04)
  - Open: <https://www.rilegislature.gov/>
  - Look for: **Needed by 2027-01-05** (Current House terms end 2027-01-05). Who represents House District 31 now, or the day it became vacant.
  - We have now: nothing (House holders come from Open States, which lists no one there)
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) ended Julie Casimiro's lower District 31 role on 2026-08-31 (data/ri/retired/Julie-A-Casimiro-6e1cd170-ab5c-4095-9fb2-8e92138f6db3.yml) and lists no successor; whether a special election filled the seat is still open.
  - Status 2026-12-21 (Claude, from the data): already settled: the seat is vacant on official pages (House contact file and the 2026-12-01 House Journal roll call; research/incoming/leg-ri-2026.md). **Still needed: the day Casimiro left; James C. Sheehan takes the seat 2027-01-05 (not in the data yet).**
  - Found: (Claude, 2026-12-31) James C. Sheehan holds it from 2027-01-05 (official results; data/ri.yaml). The day Casimiro left no longer changes anything shown.

### SD (1 item)

#### news.sd.gov (1 item)

- [ ] **SD, Governor's 2027 inauguration date; Noem's resignation / Rhoden's succession date** (added 2026-12-04, 2026-12-05)
  - Open: <https://news.sd.gov/> [only opens in a browser]
  - Also: <https://sdsos.gov/general-information/executive-actions/oaths-of-office/search/Default.aspx>
  - Look for: **Needed by 2027-01-03** (Jackley's U.S. House term begins 2027-01-03). The Governor's January 2027 inauguration date (2027-01-09 or 2027-01-04 under SDCL 3-1-2), and the date Noem resigned and Rhoden succeeded (Open States 2025-01-25; SOS oath 2025-01-27). Also: The 2027 qualifying or oath day for the seven executives (then add Baxter, Russell, Barranco, Hull and the re-elected holders' terms), and whether the AG office is vacant between 2027-01-03 and Russell's oath.
  - We have now: Rhoden's took_office_on is the oath day 2025-01-27, resignation date a hand check (data/sd.yaml:641-647); 2027 day not set (data/sd.yaml:86-107)
  - Found:

### TN (6 items)

#### sos.tn.gov (2 items)

- [ ] **TN, Certified 2026 Governor result and certification; State Senate districts on 2026 ballot** (added 2026-12-04)
  - Open: <https://sos.tn.gov/elections/results> [robots.txt closed to tools: a person can still open it]
  - Also: <https://tnelectionresults.com/>
  - Look for: **Needed by 2027-01-15** (Lee's term ends 2027-01-15 (computed; Open States 2027-01-16)). Find the certified statewide 2026-11-03 Governor result (winner, totals, certification date) and the official list of State Senate districts on the 2026 ballot.
  - We have now: Only Loudon County's count (data/tn.yaml:157-162); Senate districts 5, 29, 31, 33 seen in county reports (tn.yaml:200-212)
  - Found:

- [ ] **TN, Certified 2026-08-06 retention results (Hixson, Wagner); 2014 Amendment 2 result** (added 2026-12-06)
  - Open: <https://sos.tn.gov/elections/results> [robots.txt closed to tools: a person can still open it]
  - Also: <https://tnelectionresults.com/>
  - Look for: **Needed by 2026-09-01** (retained term would begin 2026-09-01 (lead)). Find the certified statewide retention results for Hixson and Wagner with the certification date, and the 2014-11-04 statewide result for Amendment 2.
  - We have now: Retention pending, Shelby and Loudon counts only (data/tn.yaml:426-440); 2014 passage a lead (tn.yaml:318-320)
  - Found:

#### www.capitol.tn.gov (1 item)

- [x] **TN, House District 84 holder or vacancy; the 2026 legislative class** (added 2026-12-05)
  - Open: <https://www.capitol.tn.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://github.com/openstates/people/tree/main/data/tn/legislature>
  - Look for: **Needed by 2026-12-15** (curate both chambers if Open States lags past mid-December). Find who holds House District 84 (or since when vacant) and the roster of both chambers' 2026 class, which took office 2026-11-03.
  - We have now: Open States lag and the curate decision at data/tn.yaml:214-229, 252-256
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) ended Joe Towns's lower District 84 role on 2026-08-31 (data/tn/retired/Joe-Towns-Jr-7a3177a1-118c-48ce-bbb8-17ebb1240e00.yml) and has no TN role starting after 2026-05-07, so it still lacks the 2026 class.
  - Status 2026-12-21 (Claude, from the data): already settled: HD84: Matthew Szalaj (Democratic) since 2026-11-03, from the Shelby County certified results PDF (#71). **Still needed: Szalaj's spelling confirmed by eye (the PDF is a scan), and the 2026 class for both chambers.**
  - Found: (Claude, 2026-12-31) Open States now lists Matthew Szalaj since 2026-11-03, with the same spelling, and 22 new members in all.

#### advance.lexis.com (1 item)

- [ ] **TN, Tennessee Code: 8-1-101, 2-18-115, Title 2 ch. 11 and 13, 3-1-102, Speaker title** (added 2026-12-04)
  - Open: <https://advance.lexis.com/container?config=014CJAA5ZGVhZjA3NS02MmMzLTRlZWQtOGJjNC00YzQ1MmZlNzc2YWYKAFBvZENhdGFsb2e9zYpNUjTRaIWVfyrur9ud> [only opens in a browser]
  - Also: <https://www.lexisnexis.com/hottopics/tncode/>
  - Look for: **Needed by 2027-01-15** (Governor oath/term change in January 2027). Read 8-1-101 (governor's oath day), 2-18-115, Title 2 ch. 11 and 13, 3-1-102 (33 Senate districts) and the statute naming the Senate Speaker "Lieutenant Governor".
  - We have now: Leads only: 8-1-101 oath day (data/tn.yaml:88-90), 33 districts (tn.yaml:193-194), Speaker title (tn.yaml:121-122), election code (tn.yaml:47-49, 72-73)
  - Found:

#### www.tncourts.gov (1 item)

- [ ] **TN, Supreme Court roster: names, appointments, oaths, Chief Justice, Kirby, Hixson, duties** (added 2026-12-06)
  - Open: <https://www.tncourts.gov/courts/supreme-court> [cookie challenge: a person can still open it]
  - Also: <https://www.tncourts.gov/>
  - Look for: Each justice's full name, grand division, appointment, oath and first day; the Chief Justice and when chosen; Kirby's retirement and Hixson's investiture dates; duties text; opinions page; any mandatory-retirement rule. Also: Confirm the full names (Jeffrey Bivins, Sarah Campbell, Dwight Tarwater, expanded from ballot initials) and each justice's dates.
  - We have now: Five justices from county ballot labels, no dates (data/tn.yaml:412-530); leads only for CJ, Kirby, Hixson (tn.yaml:374-376, 442, 519-524); duties not verified (tn.yaml:378-383)
  - Found:

#### publications.tnsosfiles.com (1 item)

- [ ] **TN, Current constitution text to confirm Art. II, III, VI and VII quotes; 2022 Art. III, Sec. 12** (added 2026-12-04)
  - Open: <https://publications.tnsosfiles.com/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://sos-prod.tnsosgovfiles.com/>
  - Look for: **Needed by 2027-01-15** (Governor term change 2027-01-15 rests on Art. VII, Sec. 5). In the current Tennessee Blue Book constitution, confirm each Art. II, III, VI and VII quote in the data, and copy the 2022 text of Art. III, Sec. 12.
  - We have now: Quotes from the old Blue Book reprint (closed host) at data/tn.yaml:16-31, 75-122, 190-199, 244-250
  - Found:

### TX (1 item)

#### www.sos.texas.gov (1 item)

- [x] **TX, State canvass of 2026 Comptroller, Land and Agriculture races (totals, date)** (added 2026-12-05)
  - Open: <https://www.sos.texas.gov/elections/research-election-data> [not a refusal: no canvass posted as of 2026-12-05]
  - Also: <https://electionresults.sos.state.tx.us/results.html>
  - Look for: **Needed by 2027-01-01** (current terms end 2027-01-01). The Governor's state canvass (Election Code 67.010, window closed 2026-12-07): official totals and canvass date for Comptroller, Land Commissioner and Agriculture Commissioner, confirming Eckhardt, Flores and Tucker won.
  - We have now: Unofficial counts only (data/tx.yaml:342-346, 391-395, 429-434); no holder-elect listed (data/tx.yaml:338-340)
  - Second pass: re-read https://electionresults.sos.state.tx.us/results.html on 2026-12-07: still '(Updated 11/04/2026 04:59 PM)', no canvass.
  - Found: (Joe, 2026-12-17) Official Canvass Report, printed 12/02/2026: Eckhardt 5,034,423, Flores 5,034,502 and Tucker 5,011,606 won. It gives no canvass date.

### UT (1 item)

#### le.utah.gov (1 item)

- [x] **UT, Both chambers' 2027 members; House District 16 possible vacancy** (added 2026-12-05)
  - Open: <https://le.utah.gov/>
  - Also: <https://github.com/openstates/people/tree/main/data/ut/legislature>
  - Look for: **Needed by 2027-01-01** (Members elected 2026 take office 2027-01-01). The members taking office 2027-01-01 (to curate if Open States has not listed them by then), and whether House District 16 is vacant.
  - We have now: Both chambers from Open States, which lacks the 2026 newcomers (data/ut.yaml:323-332); House District 16 note (data/ut.yaml:359-363)
  - Second pass: House District 16 is answered: the legislature's feed https://le.utah.gov/data/legislators.json (read 2026-12-07) still lists 74 representatives and none for District 16, and Open States (openstates/people at commit dc7154a (2026-12-04)) ended Trevor Lee's District 16 role on 2026-09-28 (data/ut/retired/Trevor-A-Lee-3187c9ea-c509-45f3-9eb4-a8ba2d8fd7d9.yml), so the seat is vacant. The 2027 members remain.
  - Status 2026-12-21 (Claude, from the data): already settled: HD16: vacant since 2026-09-28 (House release and https://le.utah.gov/data/legislators.json, read 2026-12-07; research/incoming/leg-ut-2026.md). **Still needed: the 2027 members of both chambers (31 changes drafted in leg-ut-2026.md; county canvass check still open).**
  - Found: (Claude, 2026-12-31) 33 seats filled in data/ut.yaml from the certified canvass (#117). House District 16's vacancy ends 2027-01-01.

### VA (2 items)

#### enr.elections.virginia.gov (1 item)

- [x] **VA, House District 20: certification of Sonia Ruth Vasquez Luna** (added 2026-12-04)
  - Open: <https://enr.elections.virginia.gov/results/public/virginia/2026-November-General> [not posted yet: certification 2026-12-07]
  - Look for: **Needed by 2026-12-07** (State Board certifies 2026-12-07). After the State Board's 2026-12-07 meeting, that the results show official (isOfficialResults true) or the certificate lists Vasquez Luna for District 20. Line 281 asks the follow-up (Open States).
  - We have now: Win 16,825 to 7,150 from unofficial results; no row (data/va.yaml:298-311)
  - Second pass: re-read https://enr.elections.virginia.gov/results/public/api/elections/virginia/2026-November-General/data on 2026-12-07 at 09:46: still "isOfficialResults": false, lastUpdated 2026-11-25.
  - Found: (Claude, 2026-12-21, settled in the data, no hand check needed) The results data reads "isOfficialResults": true, "publishDate": "2026-12-07T18:16:05Z" (https://enr.elections.virginia.gov/results/public/api/elections/virginia/2026-November-General/data, read 2026-12-07), taken as certification; see data/va.yaml, openstates_overrides, House District 20 (#71). The signed certificate is unread, but this item accepts either.

#### www.elections.virginia.gov (1 item)

- [x] **VA, District 20: after certification, does Open States list Vasquez Luna?** (added 2026-12-05)
  - Open: <https://www.elections.virginia.gov/>
  - Also: <https://virginiageneralassembly.gov/>
  - Look for: **Needed by 2026-12-15** (mid-December Open States check). After the 2026-12-07 certification, whether Open States lists her; if not by mid-December, decide whether to curate the seat (line 277 covers the certification itself).
  - We have now: Win from unofficial results; House profile 'Member Since: November 5, 2026'; no row (data/va.yaml:298-311)
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) ended Michelle Maldonado's lower District 20 role on 2026-06-03 (data/va/retired/Michelle-E-Maldonado-47e6d456-740e-4707-ae93-4b6efe8c0ce1.yml) and has no file for Vasquez Luna.
  - Found: (Claude, 2026-12-21, settled in the data, no hand check needed) Curated: #71 added an override listing Sonia Vásquez Luna since 2026-11-05 from her House profile (https://house.vga.virginia.gov/members/H0408, read 2026-12-07); Open States had no person file for her. data/va.yaml, openstates_overrides, House District 20.

### VT (1 item)

#### legislature.vermont.gov (1 item)

- [ ] **VT, 2027 Joint Assembly date and its declaration of the 2026 winners** (added 2026-12-05)
  - Open: <https://legislature.vermont.gov/> [not set yet]
  - Look for: The joint resolution setting the January 2027 Joint Assembly, then its journal declaring the winners; then add the 2027 terms (Gray and Ashe new; end Rodgers's and Hoffer's terms).
  - We have now: Date unknown; the Thursday-after-convening pattern is not used (data/vt.yaml:83-97)
  - Found:

### WA (2 items)

#### www.courts.wa.gov (1 item)

- [ ] **WA, Position 3: Montoya-Lewis's last day and Hawk's first day** (added 2026-12-06)
  - Open: <https://www.courts.wa.gov/newsinfo/?fa=newsinfo.pressdetail&newsid=53929> [not a refusal: recheck after 2026-12-31]
  - Look for: **Needed by 2027-01-01** (Montoya-Lewis's last day 2026-12-31 per the court). In early January 2027: whether Montoya-Lewis's term ended 2026-12-31 (court release) or runs to 2027-01-11 (Art. IV, Sec. 3), and whether Jaime Michelle Hawk was appointed or sworn in before 2027-01-11.
  - We have now: Montoya-Lewis ends_on 2027-01-01 by Joe's decision (data/wa.yaml:909-919, 927); Hawk starts 2027-01-11 computed (data/wa.yaml:938-946)
  - Found:

#### leg.wa.gov (1 item)

- [ ] **WA, Seat the 2026 legislative class (both chambers) by 2027-01-11** (added 2026-12-05)
  - Open: <https://leg.wa.gov/> [not a refusal]
  - Also: <https://github.com/openstates/people/tree/main/data/wa/legislature>
  - Look for: **Needed by 2027-01-11** (New members seated 2027-01-11 (RCW 44.04.021)). Whether Open States lists the members elected 2026-11-03; if not by 2027-01-11, curate both chambers from the Legislature's rosters.
  - We have now: Holders from Open States, last updated 2026-10-19 before the election (data/wa.yaml:384-389)
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) has no WA role starting after 2025-06-03, so it still lacks the 2026 class.
  - Found:

### WI (2 items)

#### elections.wi.gov (1 item)

- [x] **WI, Certified 2026 statewide canvass: Governor ticket, AG, Secretary of State, Treasurer** (added 2026-12-04, 2026-12-06)
  - Open: <https://elections.wi.gov/elections/election-results> [bot challenge to tools: a person in a browser can open it]
  - Also: <https://elections.wi.gov/node/11961>
  - Look for: **Needed by 2027-01-04** (new terms begin 2027-01-04 (canvass was due 2026-12-01)). Find the WEC chair's certification and date and the statewide totals for Governor/Lieutenant Governor, Attorney General, Secretary of State and State Treasurer (leads: Crowley/Godlewski, Kaul, Zamarripa, Xiong, all D); also State Referendum 1's outcome, which Senate districts were on the ballot (expected the 17 odd ones), and the 2021 and 2025 Superintendent statewide canvasses. Also: Find the official statewide canvass and WEC certification for 2026-04-07 (Taylor over Lazar) and 2025-04-01 (Crawford over Schimel).
  - We have now: Dane County canvass only and the Governor's statement naming Gov.-elect Crowley (data/wi.yaml:10-31); no holder-elect listed; odd Senate districts from one county (data/wi.yaml:349-353)
  - Found: (Claude, 2026-12-31) Joe saved the signed canvass 2026-12-29; five offices listed (#110).

#### legis.wisconsin.gov (1 item)

- [x] **WI, Both chambers: confirm Open States lists members taking office 2027-01-04** (added 2026-12-05)
  - Open: <https://legis.wisconsin.gov/> [not a refusal: check Open States]
  - Also: <https://github.com/openstates/people/tree/main/data/wi/legislature>
  - Look for: **Needed by 2027-01-04** (members elected 2026 take office 2027-01-04). Check Open States lists the Senate and Assembly members elected 2026-11-03 by 2027-01-04; if not, curate both chambers from the Legislature's rosters.
  - We have now: data/wi.yaml:355-362, 386-390: term start 2027-01-04 from Wis. Stat. 13.02(1); holders from Open States
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) has no WI role starting after 2025-01-06; a 2027 member list was not yet posted (https://docs.legis.wisconsin.gov/2027/legislators/assembly answered 404 on 2026-12-07).
  - Found: (Claude, 2026-12-31) 27 seats filled in data/wi.yaml from the signed canvass (#115).

### WV (2 items)

#### results.enr.clarityelections.com (1 item)

- [ ] **WV, 2026 general results (House, Senate, unexpired 3 and 17) and 2024 executive results** (added 2026-12-04)
  - Open: <https://results.enr.clarityelections.com/WV/127496/web.345435/#/summary> [robots.txt closed to tools: a person can still open it]
  - Also: <https://results.enr.clarityelections.com/WV/122766/web.345435/#/summary>
  - Look for: **Needed by 2026-12-01** (2026 class took office 2026-12-01). Read the official 2026 winners for all 100 House seats, 17 Senate seats and the Senate unexpired terms in Districts 3 and 17, with certification status; also the 2024 general results for the six executives.
  - We have now: No 2026 legislative winners (data/wv.yaml:76-79, :296-304); executives' 2024 wins from office pages and the 2024 candidate listing (:483-489, :507-512)
  - Found:

#### www.wvlegislature.gov (1 item)

- [ ] **WV, Names of delegates and senators seated 2026-12-01** (added 2026-12-04, 2026-12-05)
  - Open: <https://www.wvlegislature.gov/House/roster.cfm>
  - Also: <https://www.wvlegislature.gov/Senate1/roster.cfm>, <https://www.wvlegislature.gov/>, <https://github.com/openstates/people/tree/main/data/wv/legislature>
  - Look for: **Needed by 2026-12-01** (2026 class took office 2026-12-01). Check whether the rosters now list the 2026 class; if so, record each delegate and senator seated 2026-12-01. Also: Check whether the Legislature's rosters (or Open States) list the 2026 class; if Open States has not by mid-December, curate both chambers from the updated rosters.
  - We have now: Holders from Open States, last updated 2026-11-05, pre-election members (data/wv.yaml:306-316, :345-351)
  - Second pass: www.wvlegislature.gov did not answer robots.txt on 2026-12-07 (curl status 000, timeout), so it is now treated as closed to tools; Open States still has no WV role starting after 2026-08-26.
  - Found:

### WY (1 item)

#### wyoleg.gov (1 item)

- [x] **WY, Seat the 2026 legislative class (both chambers) by 2027-01-04** (added 2026-12-05)
  - Open: <https://wyoleg.gov/> [not a refusal]
  - Also: <https://github.com/openstates/people/tree/main/data/wy/legislature>
  - Look for: **Needed by 2027-01-04** (New members take office 2027-01-04 (Art. 3, Sec. 5)). Whether Open States lists the members elected 2026-11-03, including the Senate District 6 special-election winner; if not by 2027-01-04, curate both chambers.
  - We have now: Holders from Open States (data/wy.yaml:255-275, 290-299)
  - Second pass: Open States (openstates/people at commit dc7154a (2026-12-04)) has no WY role starting after 2025-12-16, so it still lacks the 2026 class.
  - Found: (Claude, 2026-12-31) 38 members taken from the Legislature's own 2027 lists (data/wy.yaml). A check against the Secretary of State's canvass is visit 6 at the top.

## Tier 2: should do

### AK (8 items)

#### www.akleg.gov (4 items)

- [ ] **AK, AS 22.05.080(a) quote on impending-vacancy appointments** (added 2026-12-05)
  - Open: <https://www.akleg.gov/basis/statutes.asp> [robots.txt closed to tools: a person can still open it]
  - Look for: Confirm AS 22.05.080(a) reads "An appointment to fill an impending vacancy becomes effective upon the actual occurrence of the vacancy".
  - We have now: data/ak.yaml:288-291: quote read on akleg.gov before its robots rule closed; now a hand check
  - Found:

- [ ] **AK, AS 42.04.020(a): Regulatory Commission of Alaska has five commissioners** (added 2026-12-05)
  - Open: <https://www.akleg.gov/basis/statutes.asp?media=print&secStart=42.04.010&secEnd=42.04.030> [robots.txt closed to tools: a person can still open it]
  - Look for: Confirm AS 42.04.020(a) says the commission has five commissioners.
  - We have now: data/ak.yaml:132-135: read on akleg.gov before its robots rule closed; count now a hand check (the commission is not an office in the data)
  - Found:

- [ ] **AK, AS 31.05.005(a): Oil and Gas Conservation Commission has three commissioners** (added 2026-12-05)
  - Open: <https://www.akleg.gov/basis/statutes.asp?media=print&secStart=31.05.005&secEnd=31.05.009> [robots.txt closed to tools: a person can still open it]
  - Look for: Confirm AS 31.05.005(a) says the commission has three commissioners.
  - We have now: data/ak.yaml:142-145: read on akleg.gov before its robots rule closed; count now a hand check (the commission is not an office in the data)
  - Found:

- [ ] **AK, Statute setting legislators' term start and the 2027 convening date** (added 2026-12-04)
  - Open: <https://www.akleg.gov/basis/statutes.asp> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-25** (constitution's default term start, 4th Monday of Jan 2027). Find the statute that sets when new legislators' terms begin (overriding the constitution's fourth Monday in January) and the 2027 convening date.
  - We have now: data/ak.yaml:88-93: constitution's "fourth Monday of the January" rule quoted; statute still to be found
  - Second pass: moved from Tier 1: the data already applies the constitution's term-start rule, and the 2027-01-25 date falls after the six-week window (2027-01-18).
  - Found:

#### www.elections.alaska.gov (2 items)

- [ ] **AK, Susan M. Carney's 2020 retention result (official)** (added 2026-12-05)
  - Open: <https://www.elections.alaska.gov/election-results/e/?id=20genr> [search form: submit it in a browser]
  - Look for: Use the historical results search form for the 2020 general election and find the YES/NO totals for "Supreme Court - Carney".
  - We have now: data/ak.yaml:302-306: retained 2020 assumed (next retention 2030 per AJC); result not read
  - Found:

- [ ] **AK, Lieutenant Governor Nancy Dahlstrom's party and first day in office** (added 2026-12-04)
  - Open: <https://www.elections.alaska.gov/?p=19939> [not a refusal: this page lacks both facts; any official page will do]
  - Look for: **Needed by 2026-12-07** (Dahlstrom's term ends 2026-12-07). Find an official page stating Dahlstrom's party and the date she first took office as Lieutenant Governor (expected 2022-12-05).
  - We have now: data/ak.yaml:255-263: holder with term 2022-12-05 to 2026-12-07, no party and no took_office_on
  - Second pass: moved from Tier 1: Dahlstrom's term ends today (2026-12-07), so she is not shown as a current holder after today. Open States (openstates/people at commit dc7154a (2026-12-04)) has data/ak/executive/Nancy-Dahlstrom-6b940121-937e-47ba-916a-626b67fe54f4.yml: party Republican, lt_governor start_date 2022-12-05, end_date 2026-12-07, but the Lieutenant Governor is curated in data/ak.yaml, so Open States does not settle it.
  - Found:

#### ltgov.alaska.gov (1 item)

- [ ] **AK, Lieutenant Governor's duties in the office's own words** (added 2026-12-04)
  - Open: <https://ltgov.alaska.gov/>
  - Look for: Confirm the office's own description of what the Lieutenant Governor does (regulations filing, notaries, elections oversight).
  - We have now: data/ak.yaml:75-77: duty sources on the same host (ltgov.alaska.gov/information/regulations/, /notaries-public/), read 2026-12-05
  - Found:

#### courts.alaska.gov (1 item)

- [ ] **AK, Supreme Court justices' exact first days in office (five justices)** (added 2026-12-05)
  - Open: <https://courts.alaska.gov/main/ctinfo.htm> [not a refusal: no page read gives the day]
  - Also: <https://ajc.alaska.gov/judges/judgemain.html>
  - Look for: Find the exact day each of Carney, Borghesan, Henderson, Pate and Oravec took office (swearing-in or effective date), not just the month or appointment date.
  - We have now: data/ak.yaml:278-291: start months from the court and appointment dates from the Judicial Council; took_office_on left out
  - Second pass: moved from Tier 1: first days only; term dates do not depend on them.
  - Found:

### AL (9 items)

#### www.sos.alabama.gov (5 items)

- [ ] **AL, A party's certification of 2026 general candidates, quoted (parties nominate)** (added 2026-12-04)
  - Open: <https://www.sos.alabama.gov/sites/default/files/election-2026/2026GeneralElectionStateCertificationofRepublicanCandidates.pdf> [scanned PDF]
  - Look for: A quotable sentence from the Republican certification showing the party certifies its nominees for the general election ballot.
  - We have now: ballot party-nominated, citing this PDF as a hand check (data/al.yaml:17-21); GOP Results.xlsx (a readable SOS primary sheet) backs the primary nominating PSC candidates (data/al.yaml:313-314)
  - Found:

- [ ] **AL, Jay Mitchell (R) as 2024 Supreme Court Place 4 winner** (added 2026-12-05)
  - Open: <https://www.sos.alabama.gov/sites/default/files/election-2024/State%20Certification%20of%202024%20General%20Election.pdf> [OCR text layer incomplete on that page]
  - Look for: On PDF page 11 ("7 of 202"), that the Place 4 winner is "Jay Mitchell (R)" with 1,555,235 votes.
  - We have now: Read from a page image; sets Parker's seat label Place 4 (data/al.yaml:635-639)
  - Found:

- [ ] **AL, Certified 2026 canvass: re-confirm statewide figures; read Board of Education pages** (added 2026-12-04)
  - Open: <https://www.sos.alabama.gov/sites/default/files/election-2026/2026StateCertificationofGeneralElectionResults-Canvassing.pdf> [scanned PDF]
  - Look for: **Needed by 2027-01-18** (2026 winners take office 2027-01-18). Re-confirm the statewide executive totals (pages 1-9 of 206) against the data, and read the State Board of Education results (pages 31-34 of 206).
  - We have now: Statewide totals read rendered: Governor data/al.yaml:387-388, Lt. Gov 411-412, AG 436-437, SOS 460-461, Treasurer 474-475, Auditor 491-492, Agriculture 516-518; no Board of Education office or figures
  - Second pass: moved from Tier 1: re-confirms totals whose winners are already sourced; the Board of Education is not an office in the data.
  - Found: (Joe, 2026-12-08) Statewide figures re-confirmed from page images (Pages 1, 3, 5, 7, 9 of 206); all match data/al.yaml. Board of Education pages 31-34: not read; still open in manual-checks.md.

- [x] **AL, Re-confirm 2026 Supreme Court Places 7, 8 and PSC Places 1, 2 totals and footer** (added 2026-12-05)
  - Open: <https://www.sos.alabama.gov/sites/default/files/election-2026/2026StateCertificationofGeneralElectionResults-Canvassing.pdf> [scanned PDF]
  - Look for: **Needed by 2027-01-18** (winners' terms begin 2027-01-18). On Pages 5 and 15 of 206 (PDF pages 9 and 19), confirm the Supreme Court Place 7 and 8 and PSC Place 1 and 2 totals and the footer "Certified by the State Canvassing Board November 23, 2026".
  - We have now: Totals read from page images: Mendheim data/al.yaml:721-724, Shaw 750-752, Gentry 861-864, Zeigler 887-889
  - Second pass: moved from Tier 1: re-confirms totals and the certification footer already read from page images.
  - Found: (Joe, 2026-12-08) Re-confirmed from page images (Pages 5 and 15 of 206): totals match data/al.yaml, footer "Certified by the State Canvassing Board November 23, 2026".

- [ ] **AL, GOP certification of 2026 primary winners; June 16 PSC Place 2 runoff totals** (added 2026-12-05)
  - Open: <https://www.sos.alabama.gov/sites/default/files/election-2026/CertificationofResults-RepublicanParty-PrimaryRunoff.pdf> [scanned PDF]
  - Look for: Confirm the certified Republican primary winners (Supreme Court Places 7, 8; PSC Places 1, 2; Board of Education Districts 2, 6, 8), and find the June 16, 2026 runoff totals for PSC Place 2 (Zeigler vs. Beeker).
  - We have now: Certification quoted from page images (data/al.yaml:245-249, 843-847); primary totals from GOP Results.xlsx (data/al.yaml:822-823, 843-844); no runoff totals
  - Second pass: moved from Tier 1: primary results that change no holder.
  - Found:

#### alaleg.gov (2 items)

- [ ] **AL, Constitution: the ratified 2022 text (not the PROPOSED PDF)** (added 2026-12-04)
  - Open: <https://alaleg.gov/constitution> [only opens in a browser]
  - Look for: That the ratified text of the cited sections (Secs. 112, 114, 116, 46, 48.01, 152, 153) matches the PROPOSED PDF the data quotes.
  - We have now: Terms and offices quoted from the LSA PDF headed PROPOSED (data/al.yaml:4-7, 23-27); Sec. 153 read rendered on this site (data/al.yaml:256-262)
  - Found:

- [ ] **AL, Re-confirm quotes of Code 12-2-1, 37-1-2, 37-1-3 and Const. Secs. 153, 155** (added 2026-12-05)
  - Open: <https://alaleg.gov/code-of-alabama?section=37-1-3> [only opens in a browser]
  - Also: <https://alaleg.gov/code-of-alabama?section=12-2-1>, <https://alaleg.gov/constitution?section=153>
  - Look for: That the quoted text of Code 12-2-1, 37-1-3 and Const. Sec. 153 matches the current pages; also read 37-1-2 and Sec. 155.
  - We have now: Read rendered: 12-2-1 data/al.yaml:232-240, 37-1-3 data/al.yaml:304-311 and 318-340, Sec. 153 data/al.yaml:256-262; 37-1-2 and Sec. 155 not quoted in the data
  - Found:

#### publicportal.alappeals.gov (1 item)

- [ ] **AL, Supreme Court action link: case search and opinions list work** (added 2026-12-05)
  - Open: <https://publicportal.alappeals.gov/> [only opens in a browser]
  - Look for: That the Appellate Courts Public Portal's case search and opinions list load and work.
  - We have now: Action link listed, loaded rendered on 2026-12-05 (data/al.yaml:276-281, 298-300)
  - Found:

#### unclaimed.alabama.gov (1 item)

- [ ] **AL, Treasurer's unclaimed property search works** (added 2026-12-04)
  - Open: <https://unclaimed.alabama.gov/> [only opens in a browser]
  - Look for: That the unclaimed property search form loads and returns results.
  - We have now: Action link listed, confirming the form is a hand check (data/al.yaml:132-136)
  - Found:

### AR (2 items)

#### arkleg.state.ar.us (1 item)

- [ ] **AR, 96th General Assembly convening date (2027-01-11), with a URL** (added 2026-12-05)
  - Open: <https://arkleg.state.ar.us/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.arkleg.state.ar.us/>
  - Look for: The page that says "The Regular Session of the 96th General Assembly convenes on Monday, January 11, 2027", and its URL.
  - We have now: Quoted without a URL (data/ar.yaml:171-173)
  - Found:

#### www.claimitar.gov (1 item)

- [ ] **AR, Auditor's unclaimed property search works** (added 2026-12-04)
  - Open: <https://www.claimitar.gov/> [only opens in a browser]
  - Look for: That the unclaimed property search loads and returns results.
  - We have now: Action link listed, confirming the search is a hand check (data/ar.yaml:138-142)
  - Found:

### AZ (7 items)

#### app.enhancedvoting.com (3 items)

- [x] **AZ, Statewide 2026 totals for the six statewide races, each winner 15/15 counties** (added 2026-12-05)
  - Open: <https://app.enhancedvoting.com/results/public/Arizona/elections/110326GeneralElection> [robots.txt closed to tools: a person can still open it]
  - Also: <https://azsos.gov/elections/election-information/2026-election-info>, <https://app.enhancedvoting.com/results/public/Arizona/elections/110326GeneralElection?cg=Judicial>
  - Look for: **Needed by 2027-01-04** (holders-elect take office 2027-01-04). Confirm the statewide totals and percentages quoted in the row for Governor/Lt. Governor, Secretary of State, Attorney General, Treasurer, Superintendent and Mine Inspector, and that each winner won statewide (15 of 15). Also: Confirm the statewide totals (Pratte 1,276,108; Hill 1,224,900; Thompson 1,091,206; Heap 1,020,919; Cease 70,804) and the 15/15 roll-up showing Pratte and Hill elected. Also: Confirm YES 1,180,798 (59.26%) and NO 811,829 (40.74%) statewide, all 15 counties reporting.
  - We have now: Totals quoted from the closed results site as hand checks (data/az.yaml:404-406, :454-456, :477-480, :516-518, :549-551, :576-579)
  - Second pass: moved from Tier 1: vote totals whose winners are already sourced; item 'Signed 2026 Official Canvass' stays in Tier 1 for the certification.
  - Found: (Joe, 2026-12-08) Every total quoted (six races, Corporation Commissioner, Lopez retention) matches the signed 2026 canvass (https://apps.azsos.gov/election/2026/canvass/2026-GE-Canvass-Signed.pdf), certified 2026-11-23.

- [x] **AZ, Lt. Governor-elect John Giles's party as printed on official statewide results** (added 2026-12-05)
  - Open: <https://app.enhancedvoting.com/results/public/Arizona/elections/110326GeneralElection> [robots.txt closed to tools: a person can still open it]
  - Look for: The party label printed beside John Giles (Lieutenant Governor-elect) on the official statewide results, expected "(PND)" or Independent.
  - We have now: Independent, sourced to the Clean Elections guide only (data/az.yaml:437)
  - Second pass: moved from Tier 1: Giles's party is already sourced to the Clean Elections guide; this only confirms it.
  - Found: (Joe, 2026-12-08) The signed 2026 canvass (https://apps.azsos.gov/election/2026/canvass/2026-GE-Canvass-Signed.pdf) prints "(PND)" beside him; written Independent.

- [x] **AZ, That the state canvass was held and adopted on 2026-11-23** (added 2026-12-05)
  - Open: <https://app.enhancedvoting.com/results/public/Arizona/elections/110326GeneralElection> [robots.txt closed to tools: a person can still open it]
  - Also: <https://azsos.gov/elections/election-information/2026-election-info>
  - Look for: **Needed by 2027-01-04** (holders-elect take office 2027-01-04). Confirm the state canvass was held and adopted on 2026-11-23 (results header or the signed canvass).
  - We have now: Only the Clean Elections timeline date (data/az.yaml:28-30, :54-67)
  - Second pass: moved from Tier 1: the same certification fact as 'Signed 2026 Official Canvass' (azsos.gov), which stays in Tier 1.
  - Found: (Joe, 2026-12-08) Yes: the signed canvass's certification (p. 18) is dated "this 23rd day of November, 2026" (https://apps.azsos.gov/election/2026/canvass/2026-GE-Canvass-Signed.pdf).

#### www.azleg.gov (2 items)

- [ ] **AZ, Art. IV, Part 2: session start, legislators' term start, 2-year term, 4-term limit** (added 2026-12-04)
  - Open: <https://www.azleg.gov/constitution/>
  - Look for: Read Art. IV, Part 2 for the session start (Sec. 3), the day legislators' terms begin, the two-year term and the four-term limit.
  - We have now: Two-year term from Clean Elections and the guide (data/az.yaml:219-223); start day not read (:226-227); term limit: nothing
  - Found:

- [ ] **AZ, Term limits for Secretary of State, Treasurer and Lieutenant Governor** (added 2026-12-04)
  - Open: <https://www.azleg.gov/constitution/>
  - Look for: Find the constitutional or statutory term limits (if any) for Secretary of State, Treasurer and Lieutenant Governor.
  - We have now: nothing
  - Found:

#### asmi.az.gov (1 item)

- [ ] **AZ, Presmyk's swearing-in date and a Mine Inspector action link** (added 2026-12-04)
  - Open: <https://asmi.az.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find the day Presmyk was sworn in as Mine Inspector and a resident action link (e.g. report an abandoned mine).
  - We have now: took_office_on is the 2025-09-12 appointment date (data/az.yaml:585); no action link (:206)
  - Second pass: moved from Tier 1: first day and action link only.
  - Found:

#### azgovernor.gov (1 item)

- [ ] **AZ, Day Lea Márquez Peterson was appointed and sworn in (2019)** (added 2026-12-05)
  - Open: <https://azgovernor.gov/> [2019 releases not on the current site; search path robots-disallowed]
  - Look for: Find Governor Ducey's 2019 release or the Commission's order giving the day she was appointed and sworn in.
  - We have now: No took_office_on (data/az.yaml:692-694)
  - Second pass: moved from Tier 1: first day only.
  - Found:

### CA (3 items)

#### claimit.ca.gov (1 item)

- [ ] **CA, Controller's unclaimed property search works** (added 2026-12-04)
  - Open: <https://claimit.ca.gov/> [drawn by script: only opens in a browser]
  - Look for: Confirm the page shows a working unclaimed property search.
  - We have now: Action link listed, confirmation a hand check (data/ca.yaml:138-142)
  - Found:

#### leginfo.legislature.ca.gov (1 item)

- [ ] **CA, Constitution Art. V terms/start rule, Art. IV 40 senators/80 members; roll-call pages** (added 2026-12-04)
  - Open: <https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?lawCode=CONS&article=V> [robots.txt closed to tools: a person can still open it]
  - Look for: Read Art. V's executive term length and start rule and Art. IV's 40 senators and 80 members in the constitution's words; also note where member votes are published.
  - We have now: 40 senators/4-year and 80 members/2-year from the Department of Finance budget (data/ca.yaml:223, :237); terms and start days from the closed SOS guide only (:35, :207-211); roll-call page: nothing
  - Found:

#### results.saccounty.gov (1 item)

- [x] **CA, Sacramento County's final figures for the two retention contests** (added 2026-12-05)
  - Open: <https://results.saccounty.gov/results/public/sacramento-county-ca/elections/69> [drawn by script: only opens in a browser]
  - Look for: Confirm Sacramento's final figures: Groban YES 313,767 / NO 120,580, Evans YES 316,945 / NO 117,790.
  - We have now: Figures quoted from this page, read in a rendered page (data/ca.yaml:468-471, :497-499)
  - Found: (Joe, 2026-12-17) No longer needed: the certified statewide totals are in (Evans Yes 72.3%, Groban Yes 71.3%).

### CO (5 items)

#### www.coloradosos.gov (2 items)

- [ ] **CO, Certified 2026 abstract: re-confirm statewide; read Board of Education, Regent figures** (added 2026-12-04)
  - Open: <https://www.coloradosos.gov/pubs/elections/Results/2026/2026GeneralStateAbstractofResultsCast.pdf> [scanned PDF]
  - Look for: **Needed by 2027-01-12** (2026 winners take office 2027-01-12 (computed)). Re-confirm the statewide totals on PDF pages 6-7, and read the Board of Education and CU Regent results on pages 8-9 (retention and ballot-measure pages unread).
  - We have now: Statewide totals read rendered: data/co.yaml:369-371, 405, 439-440, 472-473, 505-506; no Board of Education or Regent offices or figures in data/co.yaml
  - Second pass: moved from Tier 1: re-confirms totals whose winners are already sourced; Board of Education and Regents are not offices in the data.
  - Found:

- [ ] **CO, Re-confirm Justice Hood's 2026 retention result** (added 2026-12-05)
  - Open: <https://www.coloradosos.gov/pubs/elections/Results/2026/2026GeneralStateAbstractofResultsCast.pdf> [scanned PDF]
  - Look for: **Needed by 2027-01-12** (Hood's new term begins 2027-01-12 (computed)). On PDF page 34 (printed "Page 33"): Yes 1,394,602 (65.88%) / No 722,262 (34.12%); and that no justice is on the "Judges Not Retained" page (PDF page 46).
  - We have now: Figures read rendered (data/co.yaml:669-675); new term 2027-01-12 to 2037-01-13 (data/co.yaml:690-693)
  - Second pass: moved from Tier 1: re-confirms figures already read in a rendered page.
  - Found:

#### governor.colorado.gov (1 item)

- [ ] **CO, Governor: official page, contact link, and the official 2027 inauguration date** (added 2026-12-04)
  - Open: <https://governor.colorado.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.colorado.gov/governor/>
  - Look for: **Needed by 2027-01-12** (inauguration 2027-01-12 (computed)). The Governor's official page URL, a contact form for residents, and an official statement of the January 2027 inauguration date (computed as 2027-01-12).
  - We have now: Duty from Const. Art. IV, Sec. 2 (data/co.yaml:90-92); no official page or action link (data/co.yaml:92-93); 2027-01-12 computed, "no page read states the 2027 inauguration date" (data/co.yaml:40-45)
  - Second pass: moved from Tier 1: the inauguration date is computed from a quoted rule; the rest is contact link and page URL.
  - Found:

#### governorsoffice.colorado.gov (1 item)

- [ ] **CO, Justice Susan Blanco's swearing-in day (Governor's appointment release)** (added 2026-12-05)
  - Open: <https://governorsoffice.colorado.gov/governor/news/governor-polis-makes-appointment-colorado-supreme-court> [robots.txt closed to tools: a person can still open it]
  - Look for: The day Blanco was sworn in (took_office_on); the 2026-02-17 appointment is already covered.
  - We have now: Appointment 2026-02-17 from the Judicial Department release (data/co.yaml:703-708); first day left out (714-716)
  - Second pass: moved from Tier 1: first day only.
  - Found:

#### www.coloradojudicial.gov (1 item)

- [ ] **CO, Justice Susan Blanco's first day in office (court releases)** (added 2026-12-05)
  - Open: <https://www.coloradojudicial.gov/media/press-releases> [not a refusal: no release found on pages 1-4]
  - Look for: A swearing-in or investiture release giving Blanco's first day (between 2026-02-17 and 2026-06-23), past pages 1-4.
  - We have now: No first day (data/co.yaml:714-722); sitting by 2026-06-23 (710-712)
  - Second pass: moved from Tier 1: first day only.
  - Found:

### CT (2 items)

#### ctbiglist.gov (1 item)

- [ ] **CT, Treasurer action link: unclaimed property search form on CT Big List** (added 2026-12-04)
  - Open: <https://ctbiglist.gov/> [only opens in a browser]
  - Look for: Confirm the page shows a working unclaimed property search form.
  - We have now: Action link already in the data at data/ct.yaml:186-190 (title only, body unconfirmed)
  - Found:

#### ctemspublic.tgstg.net (1 item)

- [ ] **CT, 2026 statewide vote totals and the "Official Results" heading** (added 2026-12-04)
  - Open: <https://ctemspublic.tgstg.net/#/home> [only opens in a browser]
  - Also: <https://ctemspublic.pcctg.net/>
  - Look for: **Needed by 2027-01-06** (new terms begin 2027-01-06). Confirm the page is headed "Official Results" with 774 of 774 precincts, and that the 2026 totals for Governor/LG, Secretary of the State, Treasurer, Comptroller and Attorney General match the data.
  - We have now: Totals quoted at data/ct.yaml:291-294, 325-326, 353-357, 381-383, 407-410, 435-438; heading at ct.yaml:64-67, read in a rendered page by a tool; SOTS release of 2026-11-25 names no winners (ct.yaml:51-63)
  - Second pass: moved from Tier 1: totals and the 'Official Results' heading were already read in a rendered page; winners sourced.
  - Found:

### DE (3 items)

#### elections.delaware.gov (2 items)

- [ ] **DE, 2026 results page shows OFFICIAL RESULTS and the AG, Auditor, Treasurer figures** (added 2026-12-04)
  - Open: <https://elections.delaware.gov/results/enr/GE2026.html> [only opens in a browser]
  - Also: <https://elections.delaware.gov/results/enr/Election_StatewideResults_ID_GE2026.json>
  - Look for: **Needed by 2027-01-05** (new AG, Treasurer, Auditor terms begin 2027-01-05). Confirm the rendered page is headed OFFICIAL RESULTS and shows Jennings 240,626 / Graham 137,516, Lauzen 235,779 / Ramone 141,812, York 227,685 / Callaway 130,928 / Cassidy 18,380.
  - We have now: Figures and OFFICIAL RESULTS mark read from the same host's JSON data file: data/de.yaml:38-52, 286-289, 328-330, 350-353
  - Second pass: moved from Tier 1: the figures and the OFFICIAL RESULTS mark are already read from the same host's JSON file.
  - Found:

- [ ] **DE, Certification of 2026 AG, Treasurer, Auditor results (court certificates or Governor's declaration)** (added 2026-12-04)
  - Open: <https://elections.delaware.gov/elections/election_archive.html> [not posted online yet: may need another source]
  - Look for: **Needed by 2027-01-05** (new AG, Treasurer, Auditor terms begin 2027-01-05). Find the Superior Court's certificates of election (Art. V, Sec. 6(f)) or the Governor's declaration under 15 Del. C. 5710 for AG, Treasurer and Auditor, with the date.
  - We have now: Winners counted as certified on the OFFICIAL RESULTS mark only; data/de.yaml:45-52 says no certificate or declaration is posted
  - Second pass: moved from Tier 1: the winners rest on the OFFICIAL RESULTS mark, the precedent Joe approved for Rhode Island. Re-checked https://elections.delaware.gov/elections/election_archive.html on 2026-12-07: the 2026 rows list only 'Results Report', 'Full Report' and 'Official Write-In Votes Report', no certificate or declaration.
  - Found:

#### legis.delaware.gov (1 item)

- [ ] **DE, Legislature member lists: Senate 21, House 41, no vacancies** (added 2026-12-04)
  - Open: <https://legis.delaware.gov/Chambers/Senate/AssemblyMembers> [only opens in a browser]
  - Also: <https://legis.delaware.gov/Chambers/House/AssemblyMembers>
  - Look for: Confirm both rosters are full (21 senators, 41 representatives) with no vacant seat.
  - We have now: Seat counts from statute: data/de.yaml:232-233, 258-261; members from Open States; the rendered-page check is not recorded in the file
  - Second pass: moved from Tier 1: confirms what the data already uses. Open States (openstates/people at commit dc7154a (2026-12-04)) lists 21 current senators and 41 current representatives, no gaps.
  - Found:

### FL (16 items)

#### www.flgov.com (6 items)

- [ ] **FL, Justice Couriel's appointment date (2020-05-26) and first day** (added 2026-12-05)
  - Open: <https://www.flgov.com/eog/news/press/2020/governor-ron-desantis-appoints-john-d-couriel-florida-supreme-court> [robots.txt closes it to Claude-Web: a person can still open it]
  - Look for: The appointment date in the release (2020-05-26) and, if stated, his first day on the court.
  - We have now: Date only in a comment, from this release read before the host closed; no term dates (data/fl.yaml:380-397)
  - Second pass: moved from Tier 1: the date was read from the release while the host was open, and citations read then stay valid.
  - Found:

- [ ] **FL, Justice Muñiz's appointment date (2019-01-22)** (added 2026-12-05)
  - Open: <https://www.flgov.com/eog/news/press/2019/governor-ron-desantis-appoints-carlos-muniz-florida-supreme-court> [robots.txt closes it to Claude-Web: a person can still open it]
  - Look for: The appointment date in the release (2019-01-22), which sets his 2020 retention and current term start (2021-01-05).
  - We have now: Date only in a comment, from this release; current term start left out (data/fl.yaml:399-407)
  - Second pass: moved from Tier 1: the date was read from the release while the host was open, and citations read then stay valid.
  - Found:

- [ ] **FL, Justice Grosshans's appointment date (2020-09-14)** (added 2026-12-05)
  - Open: <https://www.flgov.com/eog/news/press/2020/governor-ron-desantis-appoints-judge-jamie-grosshans-florida-supreme-court> [robots.txt closes it to Claude-Web: a person can still open it]
  - Look for: The appointment date in the release (2020-09-14).
  - We have now: Date only in a comment, from this release; term dates left out (data/fl.yaml:435-443)
  - Second pass: moved from Tier 1: the date was read from the release while the host was open, and citations read then stay valid.
  - Found:

- [ ] **FL, Justice Francis's appointment (2022-08-05) and first day (2022-09-01)** (added 2026-12-05)
  - Open: <https://www.flgov.com/eog/news/press/2022/governor-ron-desantis-appoints-judge-renatha-francis-serve-florida-supreme-court> [robots.txt closes it to Claude-Web: a person can still open it]
  - Look for: The appointment date (2022-08-05) and her first day on the court (2022-09-01).
  - We have now: Both dates only in a comment, from this release; took_office_on removed (data/fl.yaml:468-477)
  - Second pass: moved from Tier 1: the dates were read from the release while the host was open, and citations read then stay valid.
  - Found:

- [ ] **FL, Justice Sasso's appointment date (2023-05-23)** (added 2026-12-05)
  - Open: <https://www.flgov.com/eog/news/press/2023/governor-ron-desantis-appoints-judge-meredith-sasso-florida-supreme-court> [robots.txt closes it to Claude-Web: a person can still open it]
  - Look for: The appointment date in the release (2023-05-23).
  - We have now: Date only in a comment, from this release; term dates left out (data/fl.yaml:485-493)
  - Second pass: moved from Tier 1: the date was read from the release while the host was open, and citations read then stay valid.
  - Found:

- [ ] **FL, Justice Tanenbaum's appointment date (2026-01-14) and that he filled a vacancy** (added 2026-12-05)
  - Open: <https://www.flgov.com/eog/news/press/2026/governor-ron-desantis-announces-appointment-judge-adam-tanenbaum-supreme-court> [robots.txt closes it to Claude-Web: a person can still open it]
  - Look for: The appointment date (2026-01-14) and that he filled a vacancy (and whose, if named); this sets his term end and first retention vote.
  - We have now: Date only in a comment, from this release; term end and next election left out (data/fl.yaml:501-513)
  - Second pass: moved from Tier 1: the date was read from the release while the host was open, and citations read then stay valid.
  - Found:

#### results.elections.myflorida.com (1 item)

- [ ] **FL, Past retention results: Muñiz 2020; Couriel, Grosshans, Labarga 2022; Francis, Sasso 2024** (added 2026-12-05)
  - Open: <https://results.elections.myflorida.com/> [robots.txt answers HTTP 403: a person can still open it]
  - Look for: Statewide retention results for those justices in those years, to replace the inferred 'retained' behind the computed term dates.
  - We have now: Retention inferred from still serving; term dates left out (data/fl.yaml:375-377)
  - Second pass: moved from Tier 1: old retention totals for justices already shown as serving.
  - Found:

#### acis-api.flcourts.gov (1 item)

- [ ] **FL, A late-2026 Supreme Court opinion listing the sitting justices** (added 2026-12-05)
  - Open: <https://acis-api.flcourts.gov/courts/68f021c4-6a44-4735-9a76-5360b2e8af13/cms/case/7df9e64a-9f4d-4dac-b90b-e246bf97822e/docketentrydocuments/1383a7ea-0829-4e14-b30c-2bce5d42ffb1> [document refused (HTTP 403): try in a browser]
  - Look for: An opinion from late 2026 whose concurrence line names the justices sitting, especially Labarga, Francis and Sasso.
  - We have now: Couriel, Muñiz, Grosshans and Tanenbaum named in the 2026-11-17 Senate Journal; Labarga, Francis and Sasso only in the 2026-01-13 Journal (data/fl.yaml:392-499)
  - Second pass: moved from Tier 1: the same roster fact as the supremecourt.flcourts.gov item, which stays in Tier 1.
  - Found:

#### files.floridados.gov (1 item)

- [ ] **FL, Muñiz retention result and 2026 retention list, Department of State files** (added 2026-12-05)
  - Open: <https://files.floridados.gov/> [robots.txt closed to tools (Cloudflare challenge): a person can still open it]
  - Look for: **Needed by 2027-01-05** (Muñiz's current term ends 2027-01-05). The 2026 Supreme Court retention result for Muñiz and the official 2026 retention list (election calendar or voter guide PDFs).
  - We have now: Retention list from Miami-Dade's ballot contents (data/fl.yaml:408-411); no result
  - Second pass: moved from Tier 1: the same Muñiz retention result as the results.elections.myflorida.com item, which stays in Tier 1.
  - Found:

#### floridaelectionwatch.gov (1 item)

- [x] **FL, Same 2026 statewide results, from the election-night site** (added 2026-12-04)
  - Open: <https://floridaelectionwatch.gov/> [robots.txt closed to tools (Cloudflare challenge): a person can still open it]
  - Look for: **Needed by 2027-01-05** (current terms end; 2026 winners take office). Same as line 73; the election-night site may show only unofficial totals, so prefer the certified results on lines 73 or 74.
  - We have now: No holders-elect (data/fl.yaml:39-46)
  - Second pass: moved from Tier 1: the election-night site shows unofficial totals; the certified results items (dos.fl.gov, results.elections.myflorida.com) stay in Tier 1.
  - Found: (Joe, 2026-12-08) https://floridaelectionwatch.gov/StateOffices: Donalds/Avila REP 4,135,955; Uthmeier REP 4,181,567; Ingoglia REP 4,155,220; Simpson REP 4,164,233 (no "certified" wording).

#### www.fdacs.gov (1 item)

- [ ] **FL, Agriculture Commissioner Simpson's start date, duties, complaint link** (added 2026-12-04)
  - Open: <https://www.fdacs.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The date Wilton Simpson took office, the department's own description, and a consumer complaint or gas pump inspection page for an action link.
  - We have now: Simpson (Republican), term 2023-01-03 to 2027-01-05 computed, no took_office_on (data/fl.yaml:337-349); duties from Art. IV, Sec. 4(d) (data/fl.yaml:156-158); no action link (data/fl.yaml:163-164)
  - Second pass: moved from Tier 1: first day, duties and action link only; the term is already set.
  - Found:

#### www.flcourts.gov (1 item)

- [ ] **FL, Same justice facts from flcourts.gov, plus Canady's resignation date** (added 2026-12-05)
  - Open: <https://www.flcourts.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The facts of line 337 from the state courts' site, and the date Charles Canady's resignation took effect (leads: 2025-12-31).
  - We have now: Canady last named in the 2026-01-13 Senate Journal (data/fl.yaml:451-453); Tanenbaum's predecessor unconfirmed (data/fl.yaml:506-507)
  - Second pass: moved from Tier 1: the same justice facts as the supremecourt.flcourts.gov item, which stays in Tier 1.
  - Found:

#### www.floridabar.org (1 item)

- [ ] **FL, JNC notices on the Canady vacancy (vacancy and nominee dates)** (added 2026-12-05)
  - Open: <https://www.floridabar.org/> [robots.txt closed to tools (Cloudflare challenge): a person can still open it]
  - Look for: Judicial Nominating Commission releases giving the date the Canady seat fell vacant and the nominees sent to the Governor, as leads for Tanenbaum's appointment.
  - We have now: Tanenbaum appointed to fill a vacancy, predecessor unconfirmed (data/fl.yaml:501-513)
  - Second pass: moved from Tier 1: leads only.
  - Found:

#### www.flsenate.gov (1 item)

- [ ] **FL, Legislators' first day: election day or certification (Art. III, Sec. 15(d))** (added 2026-12-04)
  - Open: <https://www.flsenate.gov/>
  - Look for: An official statement (Senate or House rules, or an explanation) of whether members who 'take office upon election' start on election day (2026-11-03) or on certification.
  - We have now: data/fl.yaml:183-185: 'Whether that is election day or certification is not stated on any page read.'
  - Second pass: moved from Tier 1: a term rule; legislators come from Open States.
  - Found:

#### www.myfloridahouse.gov (1 item)

- [ ] **FL, House: Donalds's party, member URL pattern, votes page, organization journal** (added 2026-12-04)
  - Open: <https://www.myfloridahouse.gov/> [robots.txt answers 'Request Rejected': a person can still open it]
  - Also: <https://www.flhouse.gov/>
  - Look for: **Needed by 2027-01-05** (Donalds's expected term begins). Byron Donalds's party on his former House member page; also the member page URL pattern, where member votes are published, and the House Journal of the 2026-11-17 organization session. The 120-seat count is already covered.
  - We have now: 120 seats from the Senate's redistricting page (data/fl.yaml:202-206); nothing else
  - Second pass: moved from Tier 1: Donalds's party also comes with the certified results (dos.fl.gov item); the rest is URL patterns and a journal.
  - Found:

#### www.myfloridalegal.com (1 item)

- [ ] **FL, Attorney General Uthmeier: start date, party, duties, complaint link** (added 2026-12-04)
  - Open: <https://www.myfloridalegal.com/> [robots.txt answers HTTP 403: a person can still open it]
  - Look for: The date James Uthmeier took office (news leads: 2025-02-17), his party, the office's own description, and a consumer complaint page for an action link.
  - We have now: Holder from Open States, no start date or action link (data/fl.yaml:112-126); duties from Art. IV, Sec. 4(b) (data/fl.yaml:112-113)
  - Second pass: moved from Tier 1: Open States (openstates/people at commit dc7154a (2026-12-04)) has data/fl/executive/James-Uthmeier-669df589-03af-4b3a-9588-d95ab977e171.yml with party Republican and attorney general start_date 2025-02-17, and data/fl.yaml takes the Attorney General from Open States, so the start date and party are settled; only the duties text and complaint link remain.
  - Found:

### GA (2 items)

#### sos.ga.gov (2 items)

- [ ] **GA, Certification of the 2026 general election (certificate or release, with date)** (added 2026-12-04, 2026-12-05)
  - Open: <https://sos.ga.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://results.sos.ga.gov/results/public/Georgia/elections/11032026GeneralAndSpecialElection>, <https://results.sos.ga.gov/results/public/Georgia/elections/GeneralPrimary51926>
  - Look for: **Needed by 2027-01-01** (PSC Districts 3 and 5 terms begin 2027-01-01). Find the Secretary of State's certificate or press release certifying the 2026-11-03 general election and its date. Also: Find the certificate or press release (with date) for the May 19 nonpartisan election (Bethel, Warren, Land) and the 2026 PSC general results (Hubbard, Edwards).
  - We have now: data/ga.yaml:10-15 and 558-566: results page "OFFICIAL RESULTS", last updated 2026-11-20, taken as certification (RI precedent); certificate itself not read
  - Second pass: moved from Tier 1: the results are taken as certified on the 'OFFICIAL RESULTS' label under the Rhode Island precedent; this confirms it.
  - Found:

- [ ] **GA, Secretary of State: duties, election-official statute, Raffensperger's dates, 2026 Qualifying Guide** (added 2026-12-04)
  - Open: <https://sos.ga.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://sos.ga.gov/sites/default/files/forms/Qualifications%20Guide%202026.pdf>
  - Look for: **Needed by 2027-01-11** (Raffensperger's term ends 2027-01-11 (Open States)). Find the office's own duty description, the statute naming it chief election official, Raffensperger's 2019 swearing-in date and 2023 term start, and the Qualifying Guide's list of offices and terms.
  - We have now: Duties from georgia.gov (data/ga.yaml:17-24); statute a hand check; Raffensperger from Open States with no dates (data/ga.yaml:99-102)
  - Second pass: moved from Tier 1: duties text, statute and guide; Raffensperger's dates come from Open States.
  - Found:

### HI (2 items)

#### www.capitol.hawaii.gov (1 item)

- [ ] **HI, Legislature: member page and vote link pattern on the public host** (added 2026-12-04)
  - Open: <https://www.capitol.hawaii.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: That member pages (memberpage.aspx?member=<id>&year=<year>) and each measure's status page with votes (/session/measure_indiv.aspx?...) load on www.capitol.hawaii.gov. Also: The text of HRS 11-1.6 and 11-2 (Chief Election Officer), 12-31 and 12-41 (primaries), 26-1 (Lieutenant Governor as secretary of state) and 26-7 (department heads), plus the member and vote pages.
  - We have now: No action link for legislators (data/hi.yaml:184-185)
  - Found:

#### elections.hawaii.gov (1 item)

- [ ] **HI, Chief Election Officer's certification of the 2026 Governor/Lt. Governor result** (added 2026-12-04)
  - Open: <https://elections.hawaii.gov/election-results/> [bot challenge on site search: a person can search the site]
  - Also: <https://elections.hawaii.gov/wp-json/wp/v2/pages?search=certif>
  - Look for: **Needed by 2026-12-07** (Green's second term and Kawakami's begin 2026-12-07). The Chief Election Officer's certification date or certificate (HRS 11-155, 11-156) for the 2026 Governor and Lieutenant Governor contest.
  - We have now: Winners from the "Certified Reports" FINAL summary, no certification date (data/hi.yaml:4-8, 221-225)
  - Second pass: moved from Tier 1: the winners already come from the 'Certified Reports' FINAL summary; only the certification date is missing.
  - Found:

### IA (3 items)

#### sos.iowa.gov (2 items)

- [ ] **IA, Secretary of State: Paul Pate's first day, duties beyond elections, voter lookup link** (added 2026-12-04)
  - Open: <https://sos.iowa.gov/> [Cloudflare challenge: a person can still open it]
  - Look for: Find Pate's first day in his current stretch (expected January 2015), the office's own description of duties beyond elections (business filings etc.), and a voter registration lookup link that loads.
  - We have now: Duties from Code 47.1 only and no action link: data/ia.yaml:197-201; took_office_on left out: data/ia.yaml:510-515
  - Found:

- [ ] **IA, Supreme Court retention results 2020 (four justices) and 2022 (Oxley, McDermott)** (added 2026-12-05)
  - Open: <https://sos.iowa.gov/elections/results/index.html> [Cloudflare challenge: a person can still open it]
  - Look for: Find the yes/no totals for the 2020 retention of Waterman, Mansfield, Christensen and McDonald and the 2022 retention of Oxley and McDermott.
  - We have now: Retention implied by the Roster chain: data/ia.yaml:723-727, 744-747, 763-768, 783-787, 802-809, 826-833; no totals
  - Found:

#### www.greatiowatreasurehunt.gov (1 item)

- [ ] **IA, Treasurer's unclaimed property search form loads** (added 2026-12-04)
  - Open: <https://www.greatiowatreasurehunt.gov/> [only opens in a browser]
  - Look for: Confirm the page shows a working unclaimed property search form.
  - We have now: Action link present, form not seen: data/ia.yaml:256-261
  - Found:

### ID (3 items)

#### sos.idaho.gov (1 item)

- [ ] **ID, Executive Historical Membership list (first took-office dates)** (added 2026-12-04)
  - Open: <https://sos.idaho.gov/blue-book/executive-archive/> [only opens in a browser]
  - Look for: Officer names and first took-office dates under 'State Government Officers (1890-Present)'; mainly to confirm the Treasurer's and Attorney General's computed dates.
  - We have now: took_office_on for every executive; Treasurer (2019-01-07) and AG (2023-01-02) computed from Art. IV, Sec. 1 (data/id.yaml:524-533, 549-560)
  - Found:

#### yourmoney.idaho.gov (1 item)

- [ ] **ID, Unclaimed property and Transparent Idaho search forms work** (added 2026-12-04)
  - Open: <https://yourmoney.idaho.gov/> [only opens in a browser]
  - Also: <https://transparent.idaho.gov/>
  - Look for: In a browser, that each search form loads and works.
  - We have now: Both are action links (data/id.yaml:176-180, 200-203)
  - Found:

#### results.voteidaho.gov (1 item)

- [ ] **ID, Certified 2026 general canvass: confirm statewide totals** (added 2026-12-04)
  - Open: <https://results.voteidaho.gov/results/public/id/elections/nov2026> [only opens in a browser]
  - Also: <https://voteidaho.gov/election-results/>
  - Look for: **Needed by 2027-01-04** (new terms begin 2027-01-04). Whether the results site now reads official or a 2026 general canvass report is posted (on voteidaho.gov/election-results/), and that its statewide totals match the file's.
  - We have now: 2026 totals read from the rendered results page under 'UNOFFICIAL RESULTS'; certification from the SOS press release of 2026-11-24 (data/id.yaml:5-12, 414-416)
  - Second pass: moved from Tier 1: certification comes from the SOS release and the totals are already read. Re-read https://results.voteidaho.gov/results/public/api/elections/id/nov2026/data on 2026-12-07: still "isOfficialResults": false.
  - Found:

### IL (9 items)

#### ilcourtsaudio.blob.core.windows.net (1 item)

- [ ] **IL, Court's 2022 Judicial District map PDF and redistricting orders M.R. 30858** (added 2026-12-05)
  - Open: <https://ilcourtsaudio.blob.core.windows.net/antilles-resources/resources/051a9502-aed2-4856-9cca-19ec845786be/Map%20of%20Illinois%20Judicial%20Districts.pdf> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.illinoiscourts.gov/public/illinois-judicial-redistricting/>
  - Look for: Check the map and the M.R. 30858 orders against the five district county lists in the data.
  - We have now: District county lists from appellate district pages at data/il.yaml:184-213 and district_parts il.yaml:651-683
  - Found:

#### www.champaigncountyclerk.com (1 item)

- [ ] **IL, County results listing statewide candidates (candidate-list fallback only)** (added 2026-12-05)
  - Open: <https://www.champaigncountyclerk.com/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.dupageresults.gov/>
  - Look for: From a county's 2026 results, list the statewide-race candidates with party labels (not the statewide winner).
  - We have now: No 2026 candidates (data/il.yaml:370-377)
  - Found:

#### www.ilga.gov (1 item)

- [ ] **IL, Judicial Districts Act county lists, judges' retirement age, ICC appointment section** (added 2026-12-05)
  - Open: <https://www.ilga.gov/Legislation/ILCS/Chapters> [robots.txt closed to tools: a person can still open it]
  - Look for: Read 705 ILCS 21/ for the District 2-5 county lists, the judges' compulsory retirement age in 705 ILCS, and 220 ILCS 5/2-101 on ICC appointments.
  - We have now: County lists from the court's appellate district pages at data/il.yaml:191-213; ICC appointment from a Governor's release at il.yaml:245-253; no retirement age
  - Found:

#### www.elections.il.gov (1 item)

- [ ] **IL, 2026 primary results: whether Giannoulias, Mendoza, Frerichs ran; each party's nominee** (added 2026-12-05)
  - Open: <https://www.elections.il.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (current terms end 2027-01-11). Find the 2026-03-17 primary results for Secretary of State, Comptroller and Treasurer: whether each incumbent ran and each party's nominee.
  - We have now: Unknown whether they ran (data/il.yaml:415)
  - Second pass: moved from Tier 1: primary results that change no holder; the certified general results item stays in Tier 1.
  - Found:

#### chicagoelections.gov (1 item)

- [ ] **IL, City of Chicago's official 2024 results (city part of the First District)** (added 2026-12-05)
  - Open: <https://chicagoelections.gov/elections/results> [Cloudflare block: a person can still open it]
  - Look for: Find Chicago's 2024 general election result for the First District Supreme Court seat (Cunningham).
  - We have now: Cunningham's 2024 election inferred, not read (data/il.yaml:514-523)
  - Second pass: moved from Tier 1: a partial (city) source for the same 2024 result as the State Board item, which stays in Tier 1.
  - Found:

#### illinoiscomptroller.gov (1 item)

- [ ] **IL, Oath days: Mendoza and Frerichs 2023, Frerichs 2015** (added 2026-12-05)
  - Open: <https://illinoiscomptroller.gov/sitemap.xml> [not a refusal: not in either sitemap]
  - Also: <https://illinoistreasurer.gov/post-sitemap.xml>, <https://illinoistreasurer.gov/page-sitemap.xml>
  - Look for: Find the days Mendoza and Frerichs took the oath for their 2023 terms, and Frerichs's 2015 oath day (expected 2015-01-12).
  - We have now: 2023 starts computed (data/il.yaml:423-425, 452-454); Frerichs took_office_on 2015-01-12 inferred from Executive Order 15-01 (il.yaml:437-451)
  - Second pass: moved from Tier 1: oath days only; the terms are already set.
  - Found:

#### www.cookcountyclerkil.gov (1 item)

- [ ] **IL, Cook County's official 2024 results for the First District Supreme Court race** (added 2026-12-05)
  - Open: <https://www.cookcountyclerkil.gov/> [closed under the AI-agent rule: a person can still open it]
  - Look for: Find Cook County's 2024 general election result for the First District Supreme Court seat (Cunningham).
  - We have now: Cunningham's 2024 election inferred, not read (data/il.yaml:514-523)
  - Second pass: moved from Tier 1: a partial (county) source for the same 2024 result as the State Board item, which stays in Tier 1.
  - Found:

#### www.illinoiscourts.gov (1 item)

- [ ] **IL, Justice Tailor's installation day; whether Overstreet's term began 2020-12-03 or 12-07** (added 2026-12-05)
  - Open: <https://www.illinoiscourts.gov/News/1692/Justice-Sanjay-Tailor-sworn-in-as-newest-member-of-the-Illinois-Supreme-Court/news-detail/> [not a refusal: not stated on any page read]
  - Look for: Find the date of Tailor's installation ceremony, and whether Overstreet's term began on his 2020-12-03 oath or 2020-12-07 (first Monday in December).
  - We have now: Tailor took_office_on 2026-01-30 from the appointment (data/il.yaml:548-555); Overstreet took_office_on 2020-12-03, term expected 2020-12-07 (il.yaml:615-625)
  - Second pass: moved from Tier 1: first day and a few days' difference in a past term start.
  - Found:

#### www.ilsos.gov (1 item)

- [ ] **IL, Secretary of State: Giannoulias's term dates, official site, duties, resident action link** (added 2026-12-03, 2026-12-05)
  - Open: <https://www.ilsos.gov/> [host refused (403, then timeout): a person can still open it]
  - Also: <https://www.illinois.gov/>
  - Look for: **Needed by 2027-01-11** (Giannoulias's term ends 2027-01-11 (computed)). Confirm Alexi Giannoulias holds the office and the dates his term began and ends; note the office's own description of its duties and a resident action link (e.g. driver or vehicle services) with its URL. Also: From his office's biography, confirm his name as written and his first day (expected 2023-01-09).
  - We have now: Holder and party at data/il.yaml:393-404 (named in the Governor's 2023-01-09 release, gov.illinois.gov; party from Joe's map check); term 2023-01-09 to 2027-01-11 inferred/computed (il.yaml:397-400); no action link and no ilsos.gov source on the office (il.yaml:73-83)
  - Second pass: moved from Tier 1: holder and party are sourced; the term-start rule is the Art. V, Sec. 2 item, which stays in Tier 1.
  - Found:

### IN (5 items)

#### iga.in.gov (4 items)

- [ ] **IN, Re-confirm Indiana Code quotes (titles 2, 3, 4, 20) in a browser** (added 2026-12-04)
  - Open: <https://iga.in.gov/laws/2026/ic/titles/3> [only opens in a browser]
  - Also: <https://iga.in.gov/laws/2026/ic/titles/2>, <https://iga.in.gov/laws/2026/ic/titles/4>, <https://iga.in.gov/laws/2026/ic/titles/20>
  - Look for: Check each listed IC section's text matches the quote in data/in.yaml (election officials, nominations, election years, term starts such as IC 4-5-1-1, 4-6-1-2, 4-7-1-1, 4-8.1-2-4, districts, Secretary of Education).
  - We have now: data/in.yaml:14-108, 172-345: quotes read by a tool in a rendered page on 2026-12-04
  - Found:

- [ ] **IN, Re-confirm constitution Arts. 4, 5, 6, 8 sections in the 2026 PDF** (added 2026-12-04)
  - Open: <https://iga.in.gov/publications/indiana_constitution/Indiana-Constitution-(As-Amended-2026).pdf> [only opens in a browser]
  - Look for: Open the PDF and check Art. 4, Secs. 2-3; Art. 5, Secs. 1-4, 9, 16, 18, 21; Art. 6, Sec. 1; Art. 8, Sec. 8 match the quotes in data/in.yaml.
  - We have now: data/in.yaml:27-34, 67-78, 102-105, 114-116, 172-174, 290-294, 512-515: quotes from the PDF fetched through a browser tool
  - Found:

- [ ] **IN, Re-confirm constitution Art. 7, Secs. 2, 3, 10, 11, 15 in the 2026 PDF** (added 2026-12-05)
  - Open: <https://iga.in.gov/publications/indiana_constitution/Indiana-Constitution-(As-Amended-2026).pdf> [only opens in a browser]
  - Look for: Open the PDF and check Art. 7, Secs. 2, 3, 10, 11 and 15 match the quotes on the Supreme Court in data/in.yaml.
  - We have now: data/in.yaml:363-389, 401-405: quotes from a byte-identical download; five justices also from in.gov/courts (data/in.yaml:366-369)
  - Found:

- [ ] **IN, Re-confirm IC sections on courts, IURC and retention in a browser** (added 2026-12-05)
  - Open: <https://iga.in.gov/laws/2026/ic/titles/3> [only opens in a browser]
  - Also: <https://iga.in.gov/laws/2026/ic/titles/8>, <https://iga.in.gov/laws/2026/ic/titles/33>
  - Look for: Check IC 3-10-2-8, 3-11-2-13, 3-12-5-1, 8-1-1-2, 33-24-1-1, 33-24-2-1 to -5, 33-27-3-4, 33-27-3-5 and 33-38-13-8 match the quotes in data/in.yaml.
  - We have now: data/in.yaml:350-417, 589-592, 680-684: quotes read in a rendered page; IURC five appointed members and five justices also on in.gov pages (data/in.yaml:359-369)
  - Found:

#### mycourts.in.gov (1 item)

- [ ] **IN, Rush's 2024 Chief Justice reappointment day; exact appointment dates** (added 2026-12-05)
  - Open: <https://mycourts.in.gov/JR/Default.aspx> [robots.txt closed to tools: a person can still open it]
  - Look for: In the historical listing of justices, find Rush's 2024 Chief Justice reappointment day (sets her term's end) and exact appointment dates for Rush and Massa.
  - We have now: data/in.yaml:599-611: reappointed "in 2024" (no day); took_office_on from the roster bracket, not confirmed as oath day for Rush and Massa (data/in.yaml:566-574)
  - Found:

### KS (8 items)

#### www.governor.ks.gov (2 items)

- [ ] **KS, Governor: action link, office description, Kelly's and Holscher's inauguration dates** (added 2026-12-04)
  - Open: <https://www.governor.ks.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (Holscher's term begins 2027-01-11). A contact or constituent-services page for the action link; Laura Kelly's actual 2019 inauguration day (expected 2019-01-14) and the announced 2027 inauguration day for Holscher (expected 2027-01-11).
  - We have now: No action link (data/ks.yaml:103-105); duty text from Const. Art. 1, Sec. 3 (data/ks.yaml:93-95); Kelly took_office_on 2019-01-14 computed (data/ks.yaml:464); Holscher 2027-01-11 computed (data/ks.yaml:482)
  - Second pass: moved from Tier 1: both inauguration dates are computed from a quoted rule; the rest is the action link and description.
  - Found:

- [ ] **KS, Larkin E. Walsh's appointment release; any Supreme Court appointment since late 2025** (added 2026-12-05)
  - Open: <https://www.governor.ks.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The Governor's release appointing Walsh: date appointed, seat succeeded (expected Evelyn Z. Wilson, Justice 6) and swearing-in day; and any Supreme Court appointment since late 2025.
  - We have now: Walsh's initial term start left out, predecessor inferred from 2022 totals (data/ks.yaml:841-860)
  - Second pass: moved from Tier 1: the current-roster question is the kscourts.gov item, which stays in Tier 1.
  - Found:

#### sos.ks.gov (1 item)

- [ ] **KS, State Board of Canvassers' signed 2026 general-election statement (Kansas Register)** (added 2026-12-04)
  - Open: <https://sos.ks.gov/publications/register/Volume-45/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (2026 winners take office 2027-01-11). The Board's signed statement and determination for the 2026-11-03 general election in the 2026 Kansas Register (K.S.A. 25-3211(d)), confirming the 2026-12-01 certification.
  - We have now: Certification taken from the SOS press release of 2026-12-01 (data/ks.yaml:14-23), same host but a different page; the Register itself not seen
  - Second pass: moved from Tier 1: certification already comes from the SOS release of 2026-12-01.
  - Found:

#### www.ag.ks.gov (1 item)

- [ ] **KS, Attorney General: consumer complaint link, office description, Kobach's swearing-in date** (added 2026-12-04)
  - Open: <https://www.ag.ks.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The consumer complaint page (action link), the office's own description, and the day Kris Kobach was sworn in (expected 2023-01-09).
  - We have now: No action link (data/ks.yaml:186-188); duty text from K.S.A. 75-702 and 50-628 (data/ks.yaml:177-184); Kobach took_office_on 2023-01-09 computed (data/ks.yaml:584)
  - Second pass: moved from Tier 1: action link, description and a computed first day.
  - Found:

#### www.insurance.kansas.gov (1 item)

- [ ] **KS, Insurance Commissioner: complaint link, description, Vicki Schmidt's first day** (added 2026-12-04)
  - Open: <https://www.insurance.kansas.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The consumer complaint or assistance page (action link), the department's own description, and Vicki Schmidt's first day in office (expected 2019-01-14).
  - We have now: No action link (data/ks.yaml:243-245); duty text from K.S.A. 40-102 (data/ks.yaml:237-240); Schmidt took_office_on 2019-01-14 computed, flagged unconfirmed (data/ks.yaml:645-648, 656)
  - Second pass: moved from Tier 1: action link, description and a computed first day.
  - Found:

#### www.kjc.ks.gov (1 item)

- [ ] **KS, Judicial Council pages as a second source for the current justices** (added 2026-12-05)
  - Open: <https://www.kjc.ks.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Whether the Kansas Judicial Council's pages list the same seven current justices.
  - We have now: Roster carried as current from 2022 and 2026 SOS ballot records, flagged as a hand check (data/ks.yaml:700-709)
  - Second pass: moved from Tier 1: a second source for the roster item on kscourts.gov.
  - Found:

#### www.kscourts.org (1 item)

- [ ] **KS, Same Supreme Court facts through the old kscourts.org domain** (added 2026-12-05)
  - Open: <https://www.kscourts.org/> [redirects to a closed host: a person can still open it]
  - Look for: Same as the kscourts.gov rows: current roster, first days, Chief Justice, description and action link (kscourts.org redirects to kscourts.gov).
  - We have now: As for lines 391-392 (data/ks.yaml:700-713, 408-420)
  - Second pass: moved from Tier 1: the old domain redirects to the kscourts.gov item, which stays in Tier 1.
  - Found:

#### www.kslegislature.gov (1 item)

- [ ] **KS, Legislature: vote URL pattern, 2027 convening, SD 24/25 vacancy dates, Holscher's district** (added 2026-12-04)
  - Open: <https://www.kslegislature.gov/> [only opens in a browser: Cloudflare challenge]
  - Also: <https://www.kslegislature.gov/li/>
  - Look for: **Needed by 2027-01-11** (Holscher leaves her Senate seat 2027-01-11). The URL pattern for roll calls or member pages; the 2027 session convening date; the dates Senate Districts 24 and 25 became vacant; and which Senate district Governor-elect Holscher holds (her seat empties when she takes office).
  - We have now: SD 24 and 25 2026 winners from the official totals, no vacancy dates (data/ks.yaml:269-278); Holscher noted as a sitting senator, district not given (data/ks.yaml:276-278); no vote link
  - Second pass: moved from Tier 1: Open States (openstates/people at commit dc7154a (2026-12-04)) has data/ks/legislature/Cindy-Holscher-9c36b31f-b9e7-43cd-8aab-6148c8f6cac8.yml, upper District 8 from 2021-01-11, and lists Scott Hill (District 24, from 2025-06-26) and Silas Miller (District 25, from 2025-12-22); data/ks.yaml takes the Senate from Open States, so Holscher's seat (District 8) is settled. Only the vote URL pattern, convening date and the dates Districts 24 and 25 first fell vacant remain.
  - Found:

### KY (7 items)

#### web.sos.ky.gov (4 items)

- [ ] **KY, Adams's start date and party from the SOS history record** (added 2026-12-04)
  - Open: <https://web.sos.ky.gov/ofx/secsofstate?id=77> [server error (HTTP 500): retry later]
  - Look for: The Secretary of State history record for Michael G. Adams: his start date (expected 2020-01-06) and party (expected Republican).
  - We have now: took_office_on 2020-01-06 from an OCR'd oath on the same host (data/ky.yaml:526-530, 547); party Republican from a 2016 executive order (data/ky.yaml:535-540, 546)
  - Second pass: moved from Tier 1: confirms values the data already holds.
  - Found:

- [ ] **KY, Re-read executive oath scans (OCR) for start dates; Adams's 2016 order** (added 2026-12-04)
  - Open: <https://web.sos.ky.gov/execjournalimages/2023-OATH-289461.pdf> [scanned PDF]
  - Also: <https://web.sos.ky.gov/execjournalimages/2019-OATH-264961.pdf>, <https://web.sos.ky.gov/execjournalimages/2020-OATH-265516.pdf>, <https://web.sos.ky.gov/execjournalimages/2023-OATH-289459.pdf>, <https://web.sos.ky.gov/execjournalimages/2024-OATH-289644.pdf>, <https://web.sos.ky.gov/execjournalimages/2024-OATH-289645.pdf>, <https://web.sos.ky.gov/execjournalimages/2024-OATH-289687.pdf>, <https://web.sos.ky.gov/execjournalimages/2024-OATH-290807.pdf>, <https://web.sos.ky.gov/execjournalimages/2016-COMM-245769.pdf>
  - Look for: Re-read each scan by eye and confirm the oath days quoted: Beshear 2019-12-10 and 2023-12-12, Coleman 2023-12-12, Adams 2020-01-06, Metcalf and Shell (index says 1/1/2024; Metcalf's day is handwritten), Russell Coleman 2024-01-01, Ball 2024-01-02, and the 2016 order naming Adams for the Republican Party.
  - We have now: Values read by OCR: Beshear data/ky.yaml:477-485, 493; Coleman :501-507, 516; Adams :526-540, 547; Ball :556-562, 571; Metcalf :581-585, 594; Shell :604-608, 619; R. Coleman :193-199
  - Second pass: moved from Tier 1: re-reads values the data already holds.
  - Found:

- [ ] **KY, Re-read OCR'd justices' oath and commission scans for start dates** (added 2026-12-05)
  - Open: <https://web.sos.ky.gov/execjournalimages/2023-COMM-286306.pdf> [scanned PDF]
  - Also: <https://web.sos.ky.gov/execjournalimages/2019-OATH-264113.pdf>, <https://web.sos.ky.gov/execjournalimages/2022-OATH-284023.pdf>, <https://web.sos.ky.gov/execjournalimages/2019-OATH-259072.pdf>, <https://web.sos.ky.gov/execjournalimages/2024-OATH-294096.pdf>, <https://web.sos.ky.gov/execjournalimages/2022-OATH-284209.pdf>, <https://web.sos.ky.gov/execjournalimages/2024-OATH-294097.pdf>, <https://web.sos.ky.gov/execjournalimages/2013-COMM-226914.pdf>, <https://web.sos.ky.gov/execjournalimages/2013-OATH-226991.pdf>, <https://web.sos.ky.gov/execjournalimages/2022-OATH-284285.pdf>, <https://web.sos.ky.gov/execjournalimages/2020-OATH-270720.pdf>
  - Look for: Re-read each scan by eye and confirm the quoted days and districts: Nickell 2019-11-24 and 2023-01-02, EO 2023-285 (page 3), Lambert 2019-01-07 and Chief Justice from 2025-01-06, Goodwine 2025-01-06, Bisig, Keller 2013-04-06 and 2022 oath, Conley 2021-01-04.
  - We have now: Values read by OCR: Nickell data/ky.yaml:653-677; Thompson :688-701; Lambert :711-736; Bisig :743-759; Goodwine :769-783; Keller :792-812; Conley :824-837
  - Second pass: moved from Tier 1: re-reads values the data already holds.
  - Found:

- [ ] **KY, Justice Kelly Thompson Jr.'s 2022 oath order (first day)** (added 2026-12-05)
  - Open: <https://web.sos.ky.gov/execjournal/jrnl.aspx> [not a refusal: no record found in the index]
  - Also: <https://www.kycourts.gov/>
  - Look for: Thompson's oath order or first day as Justice for the term from 2023 (the court's site may have it).
  - We have now: took_office_on 2023-01-02 computed, no oath order indexed (data/ky.yaml:688-701)
  - Second pass: moved from Tier 1: first day only (computed).
  - Found:

#### andersoncountyclerk.ky.gov (1 item)

- [ ] **KY, A Third District county clerk's official 2026 general results** (added 2026-12-05)
  - Open: <https://andersoncountyclerk.ky.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-04** (Lambert's current term would end 2027-01-04). Any Third District county clerk's official 2026 general results for the Supreme Court race.
  - We have now: nothing (data/ky.yaml:724-731)
  - Second pass: moved from Tier 1: a partial (county) source for the result in the elect.ky.gov item, which stays in Tier 1.
  - Found:

#### vrsws.sos.ky.gov (1 item)

- [ ] **KY, County-level 2026 results for the Third District Supreme Court race** (added 2026-12-05)
  - Open: <https://vrsws.sos.ky.gov/liveresults/> [bot firewall: a person can still open it]
  - Look for: **Needed by 2027-01-04** (Lambert's current term would end 2027-01-04). The latest official county counts for the Third District race (search leads /liveresults/County?id=31, /CumulativePdf/<n>).
  - We have now: nothing (data/ky.yaml:724-731)
  - Second pass: moved from Tier 1: county counts for the result in the elect.ky.gov item, which stays in Tier 1.
  - Found:

#### www.kycourts.gov (1 item)

- [ ] **KY, Supreme Court roster, Chief Justice selection, biographies, opinions action link** (added 2026-12-05)
  - Open: <https://www.kycourts.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The court's roster (each justice, district, term) to confirm the Executive Journal roster, the Chief Justice selection release, biographies, and the opinions page as the action link.
  - We have now: Roster and Chief Justice from OCR'd Executive Journal scans (data/ky.yaml:632-640, 711-723); no action link (data/ky.yaml:442-446)
  - Second pass: moved from Tier 1: confirms the roster already read in the Executive Journal; chief-justice note and action link.
  - Found:

### LA (9 items)

#### www.sos.la.gov (4 items)

- [ ] **LA, Official 2027 fall primary and general election dates** (added 2026-12-04)
  - Open: <https://www.sos.la.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find the Secretary of State's 2027 dates for the governor's-year primary and general (rule gives 2027-10-16 and 2027-11-27; holiday rule may move them to 2027-10-09 and 2027-11-20).
  - We have now: next_election left out; rule and holiday question: data/la.yaml:75-83
  - Found:

- [ ] **LA, 2026 party-primary vote counts (Supreme Court Dist. 1 R; PSC Dist. 1 and 5)** (added 2026-12-05)
  - Open: <https://www.sos.la.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://voterportal.sos.la.gov/Graphical>
  - Look for: Find the vote counts for the 2026-05-16 and 2026-06-27 party primaries: Supreme Court District 1 R (Burris vs Edwards), PSC District 1 R first primary and Hilferty vs Young runoff, PSC District 5 D and R.
  - We have now: Only the candidate inquiry's 'Advances' status: data/la.yaml:879-884
  - Found:

- [ ] **LA, Result of the 2026-11-03 amendment on the Governor's term limit (Act 414, HB225)** (added 2026-12-04)
  - Open: <https://www.sos.la.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://voterportal.sos.la.gov/Graphical>
  - Look for: Find whether the amendment passed or failed and whether the result is certified (promulgated).
  - We have now: Result unread: data/la.yaml:87-93
  - Second pass: moved from Tier 1: a term-limit rule; changes no holder or term date in the window.
  - Found:

- [ ] **LA, Secretary of State Nancy Landry's first day in office** (added 2026-12-04)
  - Open: <https://www.sos.la.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find Landry's first day in office (and so her current term's start) from her official biography.
  - We have now: No took_office_on and no began_on (ends_on 2028-01-10 only): data/la.yaml:642-655
  - Second pass: moved from Tier 1: first day only; the term end is set.
  - Found:

#### www.lasc.org (2 items)

- [ ] **LA, Each Supreme Court justice's first day; who is Chief Justice now** (added 2026-12-05)
  - Open: <https://www.lasc.org/About/Biography> [only opens in a browser (Blazor app)]
  - Also: <https://www.lasc.org/about/biography?p=William_H_Burris>, <https://www.lasc.org/pressrelease?p=2026-04>
  - Look for: Find the first day on the court for Weimer, Hughes, Griffin, McCallum, Cole, Burris (lead: oath 2026-06-17) and Guidry (expected 2025-01-01), and who is Chief Justice now (lead: Weimer).
  - We have now: First days unread: data/la.yaml:886-889, 934, 962, 990, 1013, 1034; Guidry computed: data/la.yaml:905-911; Chief Justice unread: data/la.yaml:542-547
  - Second pass: moved from Tier 1: first days and a chief-justice note.
  - Found:

- [ ] **LA, Supreme Court District 1 vacancy: when Crain left, interim appointee, Burris oath release** (added 2026-12-05)
  - Open: <https://www.lasc.org/Press_Release?p=2025-16> [only opens in a browser (Blazor app)]
  - Look for: Find when Justice Will Crain left (lead: December 2025), who served as interim appointee, and the court's release on Burris's oath.
  - We have now: Burris holds the rest of a term after a vacancy, dates unknown: data/la.yaml:873-889
  - Second pass: moved from Tier 1: dates around a filled vacancy; Burris is already listed.
  - Found:

#### unclaimedproperty.la.gov (1 item)

- [ ] **LA, Treasurer's unclaimed property search form works** (added 2026-12-04)
  - Open: <https://unclaimedproperty.la.gov/> [only opens in a browser]
  - Look for: Confirm the page shows a working unclaimed property search form.
  - We have now: Action link present, form not seen: data/la.yaml:270-275
  - Found:

#### www.ltgov.la.gov (1 item)

- [ ] **LA, Billy Nungesser took office January 2016 after winning in 2015** (added 2026-12-05)
  - Open: <https://www.ltgov.la.gov/lt-governor/biography/> [robots.txt closes it to AI agents: a person can still open it]
  - Look for: Confirm the biography says he was elected in 2015 and took office in January 2016 (backing Open States' 2016-01-11 start).
  - We have now: Open States start 2016-01-11; House Fiscal Division shows him in office by 2016-02-18: data/la.yaml:165-173
  - Found:

#### www.ldi.la.gov (1 item)

- [ ] **LA, Insurance Commissioner Tim Temple's first day, department duties text, complaint link** (added 2026-12-04)
  - Open: <https://www.ldi.la.gov/> [Cloudflare challenge; robots.txt also closes it to AI agents (row 574): a person can still open it]
  - Also: <https://ldi.la.gov/>
  - Look for: Find Temple's first day in office (and current term start), a sentence on what the department does for consumers, and a consumer complaint page that loads.
  - We have now: No took_office_on or began_on: data/la.yaml:699-712; no action link: data/la.yaml:313-315
  - Second pass: moved from Tier 1: first day, duties text and action link.
  - Found:

### MA (3 items)

#### www.sec.state.ma.us (2 items)

- [ ] **MA, Governor and Council certification of the 2026-11-03 state election: date and record** (added 2026-12-04)
  - Open: <https://www.sec.state.ma.us/> [bot protection: a person can still open it]
  - Look for: **Needed by 2027-01-07** (Healey's and Driscoll's new terms begin 2027-01-07). The date the Governor and Council certified the 2026 state election (G.L. c. 54, Sec. 116), and the certified abstract or the Secretary's release saying so.
  - We have now: Holders-elect taken as certified on PD43+'s "Certified Election Results" label (data/ma.yaml:34-39, 350-353)
  - Second pass: moved from Tier 1: holders-elect are taken as certified on PD43+'s 'Certified Election Results' label; this confirms it.
  - Found:

- [ ] **MA, Term starts and first days of Galvin, Goldberg, DiZoglio and Healey** (added 2026-12-04)
  - Open: <https://www.sec.state.ma.us/divisions/elections/research-and-statistics/effective-dates-of-office.htm> [bot protection: a person can still open it]
  - Look for: **Needed by 2027-01-07** (2027 terms begin 2027-01-07 (Governor) and 2027-01-20 (others)). Each office's term start, and the first days of Galvin (1995-01-18), Goldberg (2015-01-21) and DiZoglio (2023-01-18) as the page states them. Healey's 2023-01-05 is already backed by the Lieutenant Governor's page.
  - We have now: All computed from Art. LXXXII, Sec. 1: Galvin data/ma.yaml:478, Goldberg :512, DiZoglio :546; Healey :379 matches Driscoll's mass.gov page "sworn in on January 5, 2023, joining Governor Maura Healey" (:393-394)
  - Second pass: moved from Tier 1: term starts are computed from the quoted Art. LXXXII rule.
  - Found:

#### www.findmassmoney.gov (1 item)

- [ ] **MA, Treasurer's unclaimed property search form works** (added 2026-12-04)
  - Open: <https://www.findmassmoney.gov/> [only opens in a browser]
  - Look for: That the unclaimed property search form appears and works.
  - We have now: Action link listed, form not seen (data/ma.yaml:272-277)
  - Found:

### MD (2 items)

#### www.claimitmd.gov (1 item)

- [ ] **MD, Comptroller's unclaimed property search form loads** (added 2026-12-04)
  - Open: <https://www.claimitmd.gov/> [only opens in a browser]
  - Look for: That the unclaimed property search form appears and works.
  - We have now: Action link listed, form not seen (data/md.yaml:223-227)
  - Found:

#### mdsbe.app.box.com (1 item)

- [ ] **MD, Signed Declaration of Results for the 2026 general (Board of State Canvassers, 2026-12-03)** (added 2026-12-04)
  - Open: <https://mdsbe.app.box.com/s/ly67mqf875239kr4otek9phuueqzxw3r/folder/442950718821> [only opens in a browser]
  - Also: <https://elections.maryland.gov/about/board.html>
  - Look for: **Needed by 2027-01-18** (Lierman's new term begins 2027-01-18). The signed Declaration of Results from the 2026-12-03 canvass (or an SBE release announcing certification), and that it covers Killough's Circuit 4 retention.
  - We have now: Holders-elect taken as certified on the results pages headed "Official" (data/md.yaml:26-37); Killough's retention on the same basis (data/md.yaml:668-675)
  - Second pass: moved from Tier 1: holders-elect are taken as certified on the results pages headed 'Official'; this confirms it.
  - Found:

### ME (3 items)

#### legislature.maine.gov (1 item)

- [ ] **ME, House Democrats' statements on the constitutional officers' election** (added 2026-12-04)
  - Open: <https://legislature.maine.gov/housedems/> [redirects to www.maine.gov, closed to tools (CloudFront): a person can still open it]
  - Look for: Any statement naming who the 2026-12-02 convention elected Secretary of State, Treasurer and Attorney General (same fact as line 136, another page).
  - We have now: Convention result unread (data/me.yaml:112-116)
  - Found:

#### www.maine.gov (1 item)

- [ ] **ME, 2026-12-02 joint convention: Secretary of State, Treasurer, AG for 2027-2028** (added 2026-12-04)
  - Open: <https://www.maine.gov/sos/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Also: <https://www.maine.gov/ag/>, <https://www.maine.gov/treasurer/>, <https://legislature.maine.gov/house/Documents/LegislativeRecord?Legislature=133>
  - Look for: Who the convention elected to each office (leads: Carney, Bellows, Perry) and the date their terms begin (lead: sworn in 2027-01-06); the House Legislative Record for 2026-12-02 on legislature.maine.gov is open to tools once posted.
  - We have now: Offices left out (chosen by the Legislature); 2025-2026 holders in comments; convention result unread (data/me.yaml:84-119)
  - Found:

#### www.mainesenate.org (1 item)

- [ ] **ME, Senate Democrats' posts on the 2026-12-02 convention** (added 2026-12-04)
  - Open: <https://www.mainesenate.org/wp-json/wp/v2/posts?search=attorney%20general> [REST API restricted: search the site in a browser]
  - Look for: Any post naming who the 2026-12-02 convention elected (same fact as line 136); search the site in a browser.
  - We have now: Convention result unread (data/me.yaml:112-116)
  - Found:

### MI (6 items)

#### www.michigan.gov (4 items)

- [ ] **MI, 2026 party convention nominees for Lt. Governor, Secretary of State, Attorney General** (added 2026-12-04)
  - Open: <https://www.michigan.gov/sos> [robots.txt closed to tools: a person can still open it]
  - Look for: Each party's 2026 convention nominees for Lieutenant Governor, Secretary of State and Attorney General (MCL 168.73 lists), and the convention dates.
  - We have now: Only the rule (MCL 168.72) at data/mi.yaml:48-56; no nominees
  - Found:

- [ ] **MI, Day Justice Clement's departure took effect** (added 2026-12-05)
  - Open: <https://www.michigan.gov/whitmer> [robots.txt closed to tools: a person can still open it]
  - Look for: The day Elizabeth T. Clement's departure took effect (she said "no later than April 30, 2025"). Hood's 2025-05-27 start is already settled from his court bio.
  - We have now: Hood's start from the court bio, "appointed ... effective May 27, 2025" (data/mi.yaml:613-614, 628); Clement's day not in the data
  - Found:

- [ ] **MI, Day Dana Nessel took office in 2019; AG consumer complaint link** (added 2026-12-04)
  - Open: <https://www.michigan.gov/ag> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.ag.state.mi.us/>
  - Look for: **Needed by 2027-01-01** (Nessel's term ends 2027-01-01). The exact day Nessel took office in 2019 (data uses 2019-01-01), and a consumer complaint page for the action link.
  - We have now: 2019-01-01, computed from MCL 168.79 and matching Open States (data/mi.yaml:213-216); no action link (data/mi.yaml:224-225)
  - Second pass: moved from Tier 1: the 2019 first day is computed from MCL 168.79 and matches Open States; the rest is an action link.
  - Found:

- [ ] **MI, 2027 session opening date and the oath day of the new statewide officers** (added 2026-12-04)
  - Open: <https://www.michigan.gov/whitmer> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-01** (New statewide officers' terms begin 2027-01-01). The day the 2027 Legislature convenes (computed 2027-01-13 from Art. IV, Sec. 13) and the day the new Governor, Lieutenant Governor, Secretary of State and Attorney General take the oath.
  - We have now: Terms begin at noon 2027-01-01 by rule (data/mi.yaml:62-69); no session date or oath day
  - Second pass: moved from Tier 1: terms begin at noon 2027-01-01 by rule; session and oath days do not change the terms.
  - Found:

#### content.govdelivery.com (1 item)

- [ ] **MI, Secretary of State bulletin list: any 2026 release naming the winners** (added 2026-12-05)
  - Open: <https://content.govdelivery.com/accounts/MISOS/bulletins> [login redirect: a person can still open it]
  - Look for: **Needed by 2027-01-01** (Cavanagh's and Hood's terms end 2027-01-01). Any other 2026 Secretary of State release that names the Supreme Court (or statewide) winners.
  - We have now: Only bulletin 433dc77, which names no winner (data/mi.yaml:447-453)
  - Second pass: moved from Tier 1: another place for the Supreme Court result in the michigan.gov item, which stays in Tier 1.
  - Found:

#### mielections.us (1 item)

- [x] **MI, Same 2026 Supreme Court results on the Bureau of Elections' results site** (added 2026-12-05)
  - Open: <https://mielections.us/> [site did not answer]
  - Also: <https://www.mielections.us/>
  - Look for: **Needed by 2027-01-01** (Cavanagh's and Hood's terms end 2027-01-01). The statewide 2026 Supreme Court result (two winners, totals); the same site should also show the executive results in row 146.
  - We have now: No winners (data/mi.yaml:447-462)
  - Second pass: moved from Tier 1: another place for the Supreme Court result in the michigan.gov item, which stays in Tier 1.
  - Found: (Joe, 2026-12-08) Read on the Secretary of State's official results page instead (https://mvic.sos.state.mi.us/votehistory/Index?type=C&electionDate=11-3-2026); see the michigan.gov item.

### MN (2 items)

#### mn.gov (2 items)

- [ ] **MN, Governor's site: office descriptions, contact link, bios, Lt. Gov.-elect or inauguration release** (added 2026-12-04)
  - Open: <https://mn.gov/governor/about-gov/index.jsp> [bot CAPTCHA to tools: a person in a browser can open it]
  - Also: <https://mn.gov/governor/newsroom/press-releases/>, <https://mn.gov/governor/about-gov/timwalz/index.jsp>, <https://mn.gov/governor/about-gov/peggyflanagan/index.jsp>, <https://mn.gov/governor/connect/contact-us/contact-form.jsp>
  - Look for: **Needed by 2027-01-04** (Klobuchar inauguration and new terms 2027-01-04). Look for any release naming the Lieutenant Governor-elect or the 2027-01-04 inauguration; also each office's description, Walz and Flanagan bios, and confirm the contact form loads for an action link.
  - We have now: Home-page description quoted (data/mn.yaml:123-128); contact link unconfirmed (data/mn.yaml:130-133); Lieutenant Governor-elect not named (data/mn.yaml:163-166)
  - Second pass: moved from Tier 1: the Lieutenant Governor-elect comes with the canvass item (electionresults.sos.mn.gov), which stays in Tier 1; the rest is descriptions and a contact link.
  - Found:

- [ ] **MN, Governor's appointment releases for the Chief Justice and Aligada; Law Library bio list** (added 2026-12-05)
  - Open: <https://mn.gov/governor/newsroom/press-releases/> [bot CAPTCHA to tools: a person in a browser can open it]
  - Also: <https://mn.gov/law-library/research-links/justice-bios/>
  - Look for: **Needed by 2027-01-04** (Gaitas's Associate Justice 2 term would end 2027-01-04). Find the May 2026 release appointing the Chief Justice and the release appointing Aligada (with seat), and the Law Library's list of justice biographies.
  - We have now: Same gaps as row 427 (data/mn.yaml:601-608, 647-668, 761-781); Aligada's appointment date from the Law Library guide (data/mn.yaml:647-649)
  - Second pass: moved from Tier 1: the Chief Justice seat is the mncourts.gov item, which stays in Tier 1.
  - Found:

### MO (4 items)

#### www.sos.mo.gov (2 items)

- [ ] **MO, Supreme Court judges' exact first days (Fischer, Ransom, Wilson, Broniec, Gooch, Russell)** (added 2026-12-05)
  - Open: <https://www.sos.mo.gov/> [Cloudflare challenge on robots.txt: a person can still open it]
  - Look for: Find each judge's oath date from the Official Manual's judiciary section.
  - We have now: took_office_on left out for all six: data/mo.yaml:586-591 (months only in each row)
  - Found:

- [ ] **MO, 2026 Amendments 3, 6, 7, 8 and Proposition A: texts and results** (added 2026-12-04, 2026-12-05)
  - Open: <https://www.sos.mo.gov/> [Cloudflare challenge on robots.txt: a person can still open it]
  - Also: <https://www.sos.mo.gov/petitions/2026BallotMeasures>
  - Look for: Read the ballot texts and statewide results, and confirm none changes how a pass-1 office is chosen or filled. Also: Read each measure's subject and confirm none changes how Supreme Court judges are chosen (leads: 3 abortion, 6 initiative petitions).
  - We have now: nothing
  - Second pass: moved from Tier 1: ballot-measure texts; change no holder or term date in the window.
  - Found:

#### house.mo.gov (1 item)

- [ ] **MO, House Districts 29, 95, 99, 110, 114, 149, 159, 160: vacant, and since when** (added 2026-12-04)
  - Open: <https://house.mo.gov/> [robots.txt closes query URLs, Crawl-delay 120: a person can still open it]
  - Look for: For each district, find whether the seat is vacant and since when (Open States lists no current member).
  - We have now: nothing
  - Second pass: moved from Tier 1: Open States lists no one in these seats, so they already show vacant; only the dates remain. Open States (openstates/people at commit dc7154a (2026-12-04)) retired files end Aaron Crossley (29) and Ian Mackey (99) on 2026-09-09, Justin Sparks (110), Ken Waller (114) and Donnie Brown (149) on 2026-01-24, and Dirk Deaton (159) on 2026-08-09; it has nothing for 95 or 160. Separately, the House roster https://house.mo.gov/MemberGridCluster.aspx (read 2026-12-07 after the 120-second crawl delay) now shows the 2027 members (links carry year=2027), all 163 districts filled, e.g. District 149 Scott Crumpecker (R): a readable source for the class that takes office 2027-01-06 if Open States lags.
  - Found:

#### www.senate.mo.gov (1 item)

- [ ] **MO, Senate District 18 vacancy: when and why (Open States still lists O'Laughlin)** (added 2026-12-04)
  - Open: <https://www.senate.mo.gov/>
  - Also: <https://www.senate.mo.gov/senators/index>
  - Look for: Find when and why District 18 became vacant (Cindy O'Laughlin's departure date and reason).
  - We have now: Senate list shows District 18 vacant, no reason: data/mo.yaml:309-313
  - Second pass: moved from Tier 1: the vacancy itself is already sourced; only the date and reason remain. The Senate page https://www.senate.mo.gov/Senators/VacantSenator?district=18 (read 2026-12-07) says 'Vacant District 18' with no reason. Open States (openstates/people at commit dc7154a (2026-12-04)) still lists Cindy O'Laughlin (data/mo/legislature/Cindy-OLaughlin-77b71863-3523-489a-a6a8-953ffa0d8955.yml, no end_date), so data/mo.yaml:309-313 still needs the seat shown vacant.
  - Found:

### MS (8 items)

#### www.sos.ms.gov (3 items)

- [ ] **MS, 2023 statewide general results (winners, totals, party) for all eight executives** (added 2026-12-04)
  - Open: <https://www.sos.ms.gov/elections/electionresults_aspx/elections_results_2023_generalG.aspx> [blocks tools (Cloudflare): a person can still open it]
  - Also: <https://www.sos.ms.gov/elections-voting/election-results/2023/2023-general-election-results>
  - Look for: Statewide totals and party for the eight executive races of 2023 (and the runoff page). The SOS '2023 Statewide Recapitulation Sheet' PDF (cited for the PSC) loaded in pass 2 and may already answer this.
  - We have now: Party from DeSoto County's official 2023 summary only (data/ms.yaml:57-65); PSC and Transportation results from the SOS recapitulation PDF (data/ms.yaml:875-880)
  - Second pass: moved from Tier 1: party is already sourced to DeSoto County's official summary.
  - Found:

- [ ] **MS, 2025 court-ordered legislative special elections: winners and dates** (added 2026-12-04)
  - Open: <https://www.sos.ms.gov/elections-voting/election-results/2025/2025-legislative-special-election-results> [not requested: the same results frames blocked tools (Cloudflare)]
  - Also: <https://sos.ms.gov/elections/electionresults_aspx/elections_results_2025_legislative_special.aspx>
  - Look for: Winners and election dates in redrawn Senate Districts 1, 2, 10, 11, 19, 34, 41, 42, 44, 45 and House Districts 16, 22, 36, 39, 41.
  - We have now: Holders from Open States (starts Senate 2, 24, 26, 42, 44, 45 on 2026-01-06); winners and dates a hand check (data/ms.yaml:384-390, 426-429)
  - Second pass: moved from Tier 1: Open States already supplies the holders, with starts; only election dates remain.
  - Found:

- [ ] **MS, Secretary of State Watson's start date and 2019 election; Blue Book** (added 2026-12-04)
  - Open: <https://www.sos.ms.gov/about-us> [blocks tools (Cloudflare): a person can still open it]
  - Also: <https://www.sos.ms.gov/publications-external-affairs/publications>, <https://www.sos.ms.gov/publications-external-affairs/mississippi-law>
  - Look for: Watson's first day in office (inferred 2020-01-09) and that he was elected in 2019, from his biography or the Blue Book; the SOS copy of the constitution only as a cross-check. Blue Book 2024-2028 chapter PDFs under /content/documents/ed_pubs/pubs/BlueBook24-28/ loaded in pass 2.
  - We have now: Watson's took_office_on left out (data/ms.yaml:757-762); constitution read in the legislature's cp_rules.pdf and resolutions (data/ms.yaml:1-9)
  - Second pass: moved from Tier 1: first day only.
  - Found:

#### index.ls.state.ms.us (1 item)

- [ ] **MS, Statutes creating the Agriculture Commissioner (Title 69) and legislative vacancy rules** (added 2026-12-04)
  - Open: <http://index.ls.state.ms.us/index.html> [site errored (HTTP 520): try in a browser]
  - Look for: The Miss. Code sections creating the Commissioner of Agriculture and Commerce (Title 69, e.g. 69-1-13) and the rules for filling legislative vacancies.
  - We have now: Ag election and term rest on 23-15-193(1); Title 69 not read (data/ms.yaml:319-320, 339)
  - Found:

#### ms.findyourunclaimedproperty.com (1 item)

- [ ] **MS, Unclaimed property search form (Treasurer action link)** (added 2026-12-04)
  - Open: <https://ms.findyourunclaimedproperty.com/> [only opens in a browser]
  - Look for: In a browser, that the search form loads and works.
  - We have now: Action link to this address (data/ms.yaml:290-294)
  - Found:

#### courts.ms.gov (1 item)

- [ ] **MS, Supreme Court: Branning/Sullivan first days, Wilson/Tollison oaths, Chamberlin's exit** (added 2026-12-05)
  - Open: <https://courts.ms.gov/> [robots.txt closed to tools (Cloudflare challenge): a person can still open it]
  - Also: <https://www.courts.ms.gov/>
  - Look for: From the justices' bios: Branning's and Sullivan's first days, Wilson's and Tollison's oath dates, the day Chamberlin left; also an opinions or case search page for an action link and any order on the special elections.
  - We have now: Branning and Sullivan took_office_on left out (data/ms.yaml:1136, 1192); Wilson 2026-08-01 and Tollison 2026-09-01 are the Governor's releases' start days (data/ms.yaml:1243-1251, 1284); no action link (data/ms.yaml:701-703)
  - Second pass: moved from Tier 1: first days, oath days and an action link.
  - Found:

#### myelectionday.sos.state.ms.us (1 item)

- [ ] **MS, Officeholders-by-address lookup (PSC, Transportation, Supreme Court)** (added 2026-12-05)
  - Open: <https://myelectionday.sos.state.ms.us/VoterOutreach/Pages/VOSearch.aspx> [CAPTCHA: a person must search]
  - Look for: Using an address in each Supreme Court district, the PSC, Transportation Commission and Supreme Court holders shown; mainly whether Brown, Stamps and Carr still serve.
  - We have now: PSC from the 2023 recapitulation, still serving unconfirmed (data/ms.yaml:891-895); Transportation from MDOT's page (data/ms.yaml:968-970); justices from the SOS directory and Governor's releases (data/ms.yaml:1056-1063)
  - Second pass: moved from Tier 1: the same 'still serving' check as the PSC item (psc.ms.gov), which stays in Tier 1.
  - Found:

#### www.legislature.ms.gov (1 item)

- [ ] **MS, Senate District 33 vacancy: when, why, any special election** (added 2026-12-04)
  - Open: <https://www.legislature.ms.gov/>
  - Look for: When and why Senate District 33 (Jeff Tate) became vacant and whether a special election is set; Open States still lists Tate.
  - We have now: Senate roster of 2026-11-17 shows 33 and 34 vacant; Open States still lists Tate (data/ms.yaml:392-397)
  - Second pass: moved from Tier 1: the vacancy is already on the Senate roster of 2026-11-17; only when, why and any special election remain. Open States (openstates/people at commit dc7154a (2026-12-04)) still lists Jeff Tate (data/ms/legislature/Jeff-Tate-9839c663-7ae3-4437-82d8-c985975309d8.yml, no end_date), so data/ms.yaml:392-397 still needs the seat shown vacant.
  - Found:

### MT (3 items)

#### sosmt.gov (2 items)

- [ ] **MT, Supreme Court seat numbers (certified list); 2020 results and 2018 retentions** (added 2026-12-05)
  - Open: <https://sosmt.gov/> [Cloudflare firewall block: a person can still open it]
  - Look for: Find the Chief Justice's certified seat-number list (or a statewide canvass printing #6 for Shea, #5 for McKinnon), the 2020 statewide official results (McKinnon over Black, Shea retained) and the 2018 retention of Baker (#4) and Gustafson (#2).
  - We have now: Seat labels from Lewis and Clark County ballots (2020 unofficial, Shea #6 inferred): data/mt.yaml:569-575, 1037-1040, 1094-1101, 1118-1127
  - Found:

- [ ] **MT, Texts of CI-133 and I-194 (2026): whether either changes how an office is chosen** (added 2026-12-04)
  - Open: <https://sosmt.gov/elections/ballot_issues/proposed-2026-ballot-issues/> [Cloudflare firewall block: a person can still open it]
  - Also: <https://sosmt.gov/elections/vip/>
  - Look for: Read CI-133 and I-194 and see whether either changes how a pass-1 office or the legislature is chosen or filled. CI-132 is already covered (data/mt.yaml:545-549, read on mca.legmt.gov).
  - We have now: CI-132 covered: data/mt.yaml:545-549; CI-133 and I-194 open: data/mt.yaml:30-33
  - Second pass: moved from Tier 1: ballot-measure texts; change no holder or term date in the window.
  - Found:

#### dojmt.gov (1 item)

- [ ] **MT, Attorney General Austin Knudsen: still in office, first day, duties text, complaint link** (added 2026-12-04)
  - Open: <https://dojmt.gov/> [Cloudflare challenge; robots.txt also closes it to AI agents (row 589): a person can still open it]
  - Look for: Confirm Knudsen is still Attorney General and his first day (expected 2021-01-04); find the office's own duties text and a consumer complaint page that loads.
  - We have now: From Open States; first day computed 2021-01-04, latest official mention 2026-02-11, no action link: data/mt.yaml:227-242
  - Second pass: moved from Tier 1: Knudsen comes from Open States; first day, duties and complaint link only.
  - Found:

### NC (5 items)

#### appellate.nccourts.org (1 item)

- [ ] **NC, Whether G.S. 7A-4.1 (retention for elected justices) is in force or was struck down** (added 2026-12-06)
  - Open: <https://appellate.nccourts.org/opinions/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find whether G.S. 7A-4.1 retention elections are in force or held unconstitutional (lead: a 2016 ruling), with the order or opinion.
  - We have now: Open question noted; selection contested (data/nc.yaml:525-539)
  - Found:

#### www.ncleg.gov (1 item)

- [ ] **NC, That retired senator Tamara Barringer (Senate District 17) is Justice Barringer** (added 2026-12-06)
  - Open: <https://www.ncleg.gov/Members/Biography/S/368> [HTTP 500: retry in a browser]
  - Look for: Confirm the senator's biography shows she is the same person as Justice Tamara Barringer.
  - We have now: Open States id reused by name match, approved by Joe (data/nc.yaml:911-926)
  - Found:

#### www.ncagr.gov (1 item)

- [ ] **NC, Agriculture Commissioner Steve Troxler's exact first day in office (2005)** (added 2026-12-04)
  - Open: <https://www.ncagr.gov/about-ncdacs/commissioner-agriculture> [page lacks it: look for another official page]
  - Look for: Find the exact day Troxler took office in 2005 (the close 2004 race may have been decided late).
  - We have now: No took_office_on; page gives only "Since taking office in 2005" (data/nc.yaml:682-704)
  - Second pass: moved from Tier 1: first day only.
  - Found:

#### www.nccourts.gov (1 item)

- [ ] **NC, Supreme Court roster and bios: oath days, Riggs's first day, Newby's 2005 start** (added 2026-12-06)
  - Open: <https://www.nccourts.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://nccourts.gov/>
  - Look for: From the court's roster and bios: each justice's oath day, Riggs's first day in 2023 and her 2025 oath, Newby's first day in 2005, and that Newby is Chief Justice.
  - We have now: All term dates computed (data/nc.yaml:770-778); Riggs has no took_office_on (nc.yaml:959-994); Newby 2005-01-01 computed (nc.yaml:799-812); Chief Justice seat from election results (nc.yaml:789-808)
  - Second pass: moved from Tier 1: oath days and first days; term dates are computed.
  - Found:

#### www.sosnc.gov (1 item)

- [ ] **NC, That Secretary of State Elaine F. Marshall won the 2000 election** (added 2026-12-04)
  - Open: <https://www.sosnc.gov/> [Cloudflare challenge: a person can still open it]
  - Look for: Find an official record (e.g. the N.C. Manual) that Marshall won the 2000 Secretary of State race, confirming her unbroken service since 1997.
  - We have now: took_office_on 1997-01-01 computed; 2004-2024 wins read, 2000 not (data/nc.yaml:596-622)
  - Second pass: moved from Tier 1: backs a computed first day only.
  - Found:

### ND (2 items)

#### github.com (1 item)

- [ ] **ND, Open States' "Randel Christmann" (SD 33) is Commissioner Randy Christmann** (added 2026-12-06)
  - Open: <https://github.com/openstates/people/tree/main/data/nd/retired>
  - Look for: Find a Blue Book or legislative history page naming Randy (Randel) Christmann as the former District 33 senator, tying the two names.
  - We have now: Id reused on a name and Senate-service match (data/nd.yaml:984-991)
  - Found:

#### www.ndcourts.gov (1 item)

- [ ] **ND, McEvers' and Jensen's first days on the court** (added 2026-12-06)
  - Open: <https://www.ndcourts.gov/supreme-court/history-of-the-supreme-court> [same host gave a bot challenge: a person can still open it]
  - Look for: Find McEvers' first day (appointed 2013-11-18; likely 2014-01-01) and Jensen's (appointed 2017-07-12; likely 2017-08-01).
  - We have now: took_office_on left out for both (data/nd.yaml:1103-1106, :1155-1158)
  - Second pass: moved from Tier 1: first days only.
  - Found:

### NH (4 items)

#### www.nh.gov (1 item)

- [ ] **NH, Constitution Arts. 46, 73, 78 (judicial appointment, tenure, age 70)** (added 2026-12-05)
  - Open: <https://www.nh.gov/glance/state-constitution> [robots.txt closed to tools (Akamai): a person can still open it]
  - Look for: Current text of Part II Art. 46, Art. 73 and Art. 78.
  - We have now: Court appointed per RSA 490:1 and 4:44 (data/nh.yaml:80-83); Arts. 73 and 78 read only as reprinted in resolutions (data/nh.yaml:84-86)
  - Found:

#### sos.nh.gov (1 item)

- [ ] **NH, Same 2026 Governor result, at the bare host** (added 2026-12-04)
  - Open: <https://sos.nh.gov/> [server unavailable (HTTP 503): use www.sos.nh.gov]
  - Look for: **Needed by 2027-01-06** (returns canvassed; Ayotte's term ends). Same as line 187 (the bare host answered 503; www.sos.nh.gov is the same site).
  - We have now: No 2027 term (data/nh.yaml:49-58)
  - Second pass: moved from Tier 1: the same result as the www.sos.nh.gov item, which stays in Tier 1.
  - Found:

#### www.council.nh.gov (1 item)

- [ ] **NH, Executive Council: members, districts, 2026 results (pass 3)** (added 2026-12-04)
  - Open: <https://www.council.nh.gov/> [robots.txt closed to tools (Akamai): a person can still open it]
  - Also: <https://council.nh.gov/>
  - Look for: The five councilors, their districts and the 2026 results, for pass 3.
  - We have now: Not listed; elected by district (data/nh.yaml:25, 31)
  - Second pass: moved from Tier 1: for pass 3; the Executive Council is not an office in the data yet.
  - Found:

#### www.governor.nh.gov (1 item)

- [ ] **NH, Governor: 2027 inauguration date, office description, contact page** (added 2026-12-04)
  - Open: <https://www.governor.nh.gov/> [robots.txt closed to tools (Akamai): a person can still open it]
  - Look for: **Needed by 2027-01-06** (convening day; Ayotte's term ends). The 2027 inauguration (oath) date; also the office's description and a contact page for an action link.
  - We have now: Convening day 2027-01-06 from House Calendar No. 1 (data/nh.yaml:54-56); the 2025 oath came the day after the canvass (data/nh.yaml:100-104); no action link (data/nh.yaml:117-118)
  - Second pass: moved from Tier 1: the term start is the constitution item, which stays in Tier 1; the rest is description and contact page.
  - Found:

### NM (3 items)

#### electionstats.sos.nm.gov (1 item)

- [ ] **NM, Signed 2026 Certificate of Canvass and official canvass PDFs for 2022 and earlier** (added 2026-12-04)
  - Open: <https://electionstats.sos.nm.gov/document/779> [file host refused (CloudFront): a person can still open it]
  - Also: <https://nm.elstats2.civera.com/>
  - Look for: The signed Certificate of Canvass (2026-11-24) and the statewide canvass PDFs.
  - We have now: Certification on 2026-11-24 from the SOS release at data/nm.yaml:18-29; 2022 and earlier results from Elections Database contest pages (e.g. nm.yaml:641-642)
  - Found:

#### www.nmag.gov (1 item)

- [ ] **NM, Attorney General: duties text, consumer complaint link, Torrez's first day** (added 2026-12-04)
  - Open: <https://www.nmag.gov/> [Cloudflare challenge: a person can still open it]
  - Look for: Find the office's own description of its duties, a consumer complaint page URL for the action link, and Raul Torrez's first day in office (expected 2023-01-01).
  - We have now: Duties from NMSA 8-5-2 at data/nm.yaml:193-197 (nmonesource); no action link (nm.yaml:198-199); took_office_on 2023-01-01 computed (nm.yaml:619-635)
  - Second pass: moved from Tier 1: duties text, action link and a computed first day.
  - Found:

#### www.sos.nm.gov (1 item)

- [ ] **NM, Why and when Toulouse Oliver withdrew as LG nominee; party filing naming Garcia Richard** (added 2026-12-04)
  - Open: <https://www.sos.nm.gov/> [not found on any readable page: may need to ask the SOS or the party]
  - Look for: **Needed by 2027-01-01** (Garcia Richard's LG term begins 2027-01-01). Find the date and reason Maggie Toulouse Oliver withdrew as Democratic nominee for Lieutenant Governor, and the state central committee's filing (NMSA 1-8-8) naming Stephanie Garcia Richard.
  - We have now: Garcia Richard's LG holder-elect row and the "Withdrawn" note at data/nm.yaml:545-572; no withdrawal date, reason or filing
  - Second pass: moved from Tier 1: Garcia Richard's holder-elect row is already in the data; the withdrawal date, reason and filing only back it.
  - Found:

### NV (4 items)

#### nvcourts.gov (2 items)

- [x] **NV, Supreme Court's record of the 2026-11-24 canvass; Seats B and D statewide results** (added 2026-12-04)
  - Open: <https://nvcourts.gov/> [bot challenge: only opens in a browser]
  - Also: <https://www.nvcourts.gov/>
  - Look for: **Needed by 2027-01-04** (Seats B and D current terms end 2027-01-04). Find the court's minutes, order or release on the 2026-11-24 canvass and the statewide results for Seats B (Pickering) and D (Herndon).
  - We have now: County results only; no ends_on or new term for Pickering and Herndon (data/nv.yaml:621-630, :677-691, :748-759)
  - Second pass: moved from Tier 1: the same canvass and Seats B and D results as the silverstateelection.nv.gov and nvsos.gov items, which stay in Tier 1.
  - Found: (Joe, 2026-12-08) The Secretary of State's abstract (https://www.nvsos.gov/home/showpublisheddocument/22548/639317976743400000) records it: "as canvassed by the Justices of the Supreme Court on Tuesday, November 24, 2026"; Seat B Pickering 657,703, Seat D Herndon 657,584.

- [ ] **NV, First days of Justices Lee and Stiglich; current and 2027 chief justice** (added 2026-12-05)
  - Open: <https://nvcourts.gov/supreme/court_information/justices/justice_patricia_lee> [bot challenge: only opens in a browser]
  - Also: <https://nvcourts.gov/supreme/court_information/justices/stiglich,_lidia_s_>, <https://www.nvcourts.gov/>
  - Look for: From the justices' bios, find Patricia Lee's and Lidia S. Stiglich's first days on the court; also the 2026 chief justice, the chief from January 2027, and any vacancy notice.
  - We have now: No took_office_on for Lee or Stiglich (data/nv.yaml:814-815, :843-845); chief known only from the 2025 directory (:476-484)
  - Second pass: moved from Tier 1: first days and a chief-justice note.
  - Found:

#### www.nvsos.gov (1 item)

- [ ] **NV, Aguilar's first day; SOS duties text; voter registration lookup action link** (added 2026-12-04)
  - Open: <https://www.nvsos.gov/> [bot challenge: only opens in a browser]
  - Also: <https://www.nvsos.gov/votersearch/>
  - Look for: **Needed by 2027-01-04** (Aguilar's current term ends 2027-01-04). Find the day Francisco V. Aguilar first took office, the office's own duties text, and confirm the voter registration lookup loads.
  - We have now: Duties from NRS 293.124 and Art. 5, Sec. 20 (data/nv.yaml:192-198); Aguilar's start not stated (:200-205); action link is myballot.nv.gov instead (:223-230)
  - Second pass: moved from Tier 1: first day, duties text and action link.
  - Found:

#### www.nevadatreasurer.gov (1 item)

- [ ] **NV, Conine's first day and current-term start; Treasurer's own text; unclaimed property link** (added 2026-12-04)
  - Open: <https://www.nevadatreasurer.gov/> [bot challenge: only opens in a browser]
  - Look for: **Needed by 2027-01-04** (Conine's term ends 2027-01-04). Confirm Zach Conine took office 2019-01-07 and began the current term 2023-01-02; copy the office's description; confirm the unclaimed property search loads.
  - We have now: took_office_on 2019-01-07 and term start 2023-01-02 computed from the first-Monday rule (data/nv.yaml:519-533); duties from NRS 226.110 (:232-238); no action link (:243-244)
  - Second pass: moved from Tier 1: first day and term start computed from the first-Monday rule; duties and action link.
  - Found:

### NY (1 item)

#### www.governor.ny.gov (1 item)

- [ ] **NY, Governor's About page at its linked address (nothing depends on it)** (added 2026-12-04)
  - Open: <https://www.governor.ny.gov/about> [access denied page: try in a browser]
  - Look for: Confirm the linked About page opens and matches the biography read at /about-governor-hochul.
  - We have now: Hochul's 2021-08-24 start quoted from the governor.ny.gov biography (data/ny.yaml:139-141)
  - Found:

### OH (9 items)

#### codes.ohio.gov (2 items)

- [ ] **OH, Statute fixing the January 1 and January 2 Supreme Court term starts** (added 2026-12-06)
  - Open: <https://codes.ohio.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The statute that starts some justices' terms January 1 and others January 2. The other parts (size, terms, statewide election, age rule, vacancies, S.B. 80 party label, PUCO appointment) are covered.
  - We have now: Size and terms from the court and Guidebook (data/oh.yaml:401-411); age rule (458-460); vacancies (452-456); S.B. 80 via LSC Digest (429-438); PUCO via LSC (383-388); term-start rule "not found as text" (595-597)
  - Found:

- [ ] **OH, Const. Art. III (term start, limits, 17a), Art. XVII, R.C. 3505.33-.35, ch. 3513** (added 2026-12-04)
  - Open: <https://codes.ohio.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (2026 winners' terms begin 2027-01-11 (computed)). Art. III, Sec. 2's "second Monday of January" start and term limits; Sec. 17a (Lt. Governor vacancy); Art. XVII, Sec. 1 (election day); R.C. 3505.33-.35 and Chapter 3513 (primaries). Elected executives and joint ticket are covered.
  - We have now: Six elected executives and joint ticket from the LSC Guidebook (data/oh.yaml:50-54, 114-117); term dates computed (78-95); 17a not read (158); Ch. 3513 not read (65-67)
  - Second pass: moved from Tier 1: the data already applies the term dates from the Cuyahoga list and the second-Monday pattern (data/oh.yaml:78-95); the rest are rules.
  - Found:

#### governor.ohio.gov (2 items)

- [ ] **OH, DeWine's and Tressel's first days; Governor contact link; 2027 inauguration date** (added 2026-12-04)
  - Open: <https://governor.ohio.gov/> [every path answers a 404 error page: a person can try it]
  - Also: <https://governor.ohio.gov/contact>, <https://ohio.gov/>
  - Look for: **Needed by 2027-01-11** (DeWine's and Tressel's terms end 2027-01-11 (computed)). Official bios with first days (DeWine 2019-01-14; Tressel 2025-02-14, appointed), the contact page, and any statement on the 2027 inauguration date.
  - We have now: Dates only from Open States (data/oh.yaml:123-126, 160-162); no action link (136-137); 2027-01-11 computed (78-91)
  - Second pass: moved from Tier 1: the first days already come from Open States; contact link; the inauguration date is computed.
  - Found:

- [ ] **OH, Whether Justice Deters left the bench 2024-12-10 to 2025-01-02** (added 2026-12-06)
  - Open: <https://governor.ohio.gov/> [every path answers a 404 error page: a person can try it]
  - Also: <https://search.supremecourt.ohio.gov/search>
  - Look for: The Governor's January 2023 appointment release and any December 2024 Court News Ohio story showing whether Deters had a break in service; if so took_office_on becomes 2025-01-02.
  - We have now: took_office_on 2023-01-07 from his bio, break possible (data/oh.yaml:741-748)
  - Second pass: moved from Tier 1: first day only.
  - Found:

#### www.legislature.ohio.gov (1 item)

- [ ] **OH, Legislature: vote and member pages, 137th GA start, Senate journal (declaration, Tressel)** (added 2026-12-04)
  - Open: <https://www.legislature.ohio.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.ohiosenate.gov/>, <https://www.ohiohouse.gov/>
  - Look for: **Needed by 2027-01-11** (executive results declared first week of January 2027). Roll-call vote URL pattern and member pages; the 137th General Assembly's start date; in the Senate journal, the President's January declaration of executive results and Lt. Governor Tressel's confirmation date.
  - We have now: Convening 2027-01-04 computed from the LSC Guidebook (data/oh.yaml:335-337); Tressel's 2025-02-14 only from Open States (160-161); no vote links
  - Second pass: moved from Tier 1: URL patterns and session dates; the results declaration follows the canvass item, which stays in Tier 1.
  - Found:

#### www.ohiosos.gov (1 item)

- [x] **OH, Same Supreme Court canvass on the SOS main site, and the certification release** (added 2026-12-06)
  - Open: <https://www.ohiosos.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-01** (Hawkins's term ends 2026-12-31). The official results under "Election Results and Data" for the two 2026 Supreme Court races, and the SOS certification release.
  - We have now: Same as line 462 (data/oh.yaml:608-622)
  - Second pass: moved from Tier 1: the same Supreme Court canvass as the liveresults.ohiosos.gov item, which stays in Tier 1.
  - Found: (Joe, 2026-12-08) Same official canvass as the liveresults.ohiosos.gov item, read at https://publicfiles.ohiosos.gov/election-results/past-elections/2026/General%20Election:%20November%203,%202026/group1/statewide-races-summary.xlsx (linked from https://data.ohiosos.gov/): Zayas and Brunner elected.

#### tos.ohio.gov (1 item)

- [ ] **OH, Treasurer Robert Sprague's first day (2019-01-14)** (added 2026-12-05)
  - Open: <https://tos.ohio.gov/bio/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (computed executive terms end 2027-01-11). The day Sprague took office as Treasurer (expected 2019-01-14), which also anchors the computed second-Monday term dates.
  - We have now: Month only from the LSC copy of the 2019 Annual Report; took_office_on left out (data/oh.yaml:549-556, 84-91)
  - Second pass: moved from Tier 1: first day only.
  - Found:

#### voterlookup.ohiosos.gov (1 item)

- [ ] **OH, Secretary of State: voter lookup action link; Frank LaRose's first day** (added 2026-12-04)
  - Open: <https://voterlookup.ohiosos.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://olvr.ohiosos.gov/>, <https://findmydistrict.ohiosos.gov/>, <https://boe.ohio.gov/>
  - Look for: LaRose's first day in office (lead 2019-01-14), and that the voter registration lookup works as an action link. The office's description is already covered.
  - We have now: Description from the LSC SOS Greenbook (data/oh.yaml:224-230); LaRose from Open States with no start date (232-233); action link is the results site (256-261)
  - Second pass: moved from Tier 1: first day and action link.
  - Found:

#### www.ohioauditor.gov (1 item)

- [ ] **OH, Auditor of State: action link and Keith Faber's first day** (added 2026-12-04)
  - Open: <https://www.ohioauditor.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Faber's first day in office (lead 2019-01-14), and a fraud-reporting or audit-search action link. The office's description is already covered.
  - We have now: Description from the LSC AUD Greenbook (data/oh.yaml:263-267); took_office_on left out (528-531); no action link (276-277)
  - Second pass: moved from Tier 1: first day and action link.
  - Found:

### OK (6 items)

#### govt.westlaw.com (1 item)

- [ ] **OK, Constitution Arts. 5 and 24 and Title 34 as linked by the Secretary of State** (added 2026-12-04)
  - Open: <https://govt.westlaw.com/> [bot block to tools: a person in a browser can open it]
  - Look for: Read Const. Art. 5, Art. 24 and 34 O.S. (initiative and referendum) as hosted on Westlaw; same texts as line 224's oscn.net copies.
  - We have now: Art. 5 Sec. 1 from the Senate's copy, oksenate.gov oc5.pdf (data/ok.yaml:421-422); Art. 24 and Title 34 not read
  - Found:

#### law.justia.com (1 item)

- [ ] **OK, Lead check (unofficial): text of 20 O.S. 2 on Supreme Court districts** (added 2026-12-06)
  - Open: <https://law.justia.com/codes/oklahoma/title-20/section-20-2/> [unofficial source: lead only]
  - Also: <https://law.justia.com/codes/oklahoma/title-20/section-20-3/>, <https://law.justia.com/codes/oklahoma/title-20/section-20-31/>
  - Look for: Read 20 O.S. 2 (Supreme Court districts by 2019 congressional districts; at-large Districts 2, 7, 8, 9) as a lead for the official check in line 469.
  - We have now: Districts 4 and 6 from okjnc.com (data/ok.yaml:542-549); others unread
  - Found:

#### oksenate.gov (1 item)

- [ ] **OK, Date the 2026 Senate class took the oath; Senate floor votes and releases** (added 2026-12-04)
  - Open: <https://oksenate.gov/press-releases> [JavaScript challenge to tools: a person in a browser can open it]
  - Look for: Find the date the 2026 Senate class was sworn in (term start 2026-11-18 per the Terms PDF), and where Senate floor votes and press releases are published.
  - We have now: Term start 2026-11-18 from the Terms PDF (data/ok.yaml:396-408); oath date not read
  - Found:

#### www.oscn.net (1 item)

- [ ] **OK, Constitution Art. 6 (term limits) and election-code rules on oscn.net** (added 2026-12-04)
  - Open: <https://www.oscn.net/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find the term limits in Const. Art. 6 (Secs. 1, 4, 23); optionally confirm 14 O.S. 80.35.14 and 145 and the Title 26 unopposed-candidate and certification rules.
  - We have now: Offices, terms and start days from the Election Board's Terms PDF citing these sections (data/ok.yaml:84-95, 385-433); unopposed rule from Board pages (data/ok.yaml:75-82); term limits not read (data/ok.yaml:95)
  - Found:

#### execleg.sos.ok.gov (1 item)

- [ ] **OK, SQ 845 and SQ 847 texts: did either make the Superintendent appointed?** (added 2026-12-04)
  - Open: <https://execleg.sos.ok.gov/> [robots.txt closed to tools; the sos.ok.gov PDF link is dead: find its new address]
  - Also: <https://www.sos.ok.gov/documents/questions/845.pdf>
  - Look for: Read the texts of SQ 845 and SQ 847 and note whether either makes the Superintendent appointed or changes another elected office; also any executive proclamation of the results.
  - We have now: data/ok.yaml:299-305: whether SQ 845 or 847 changed the Superintendent is a hand check
  - Second pass: moved from Tier 1: ballot-measure texts; change no holder or term date in the window.
  - Found:

#### www.sai.ok.gov (1 item)

- [ ] **OK, State Auditor and Inspector: Cindy Byrd's first day; office description; action link** (added 2026-12-04)
  - Open: <https://www.sai.ok.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2027-01-11** (Byrd's term ends 2027-01-11). Find Cindy Byrd's first day in office (lead 2019-01-14); also an action link (fraud report or audit search) and any welcome for Auditor-elect Melissa Capps. The description is already covered.
  - We have now: Description from the Senate's Const. Art. VI copy and Transparent Oklahoma (data/ok.yaml:285-287); Byrd has no took_office_on (data/ok.yaml:723-738)
  - Second pass: moved from Tier 1: first day and action link.
  - Found:

### OR (3 items)

#### github.com (1 item)

- [ ] **OR, Open States' retired Chris Garrett file is Justice Christopher L. Garrett** (added 2026-12-06)
  - Open: <https://github.com/openstates/people/tree/main/data/or/retired> [not a refusal: two sources disagree on years]
  - Also: <https://apps.oregon.gov/oregon-newsroom/OR/GOV/Posts/Post/governor-brown-appoints-chris-garrett-to-the-oregon-supreme-court-8423>
  - Look for: A legislative history page listing Garrett's House service (District 38), to confirm the file (2011-2014) is the same person the Governor's release says served 2009-2013.
  - We have now: Id reused from that file by Joe's decision, years disagree (data/or.yaml:659-665)
  - Found:

#### records.sos.state.or.us (1 item)

- [x] **OR, Statewide May 2026 primary totals: Garrett (Supreme Court Pos. 4) majority, BOLI winner** (added 2026-12-06)
  - Open: <https://records.sos.state.or.us/ORSOSCMSearch/Search/DocumentStream.ashx?uri=16180585> [server error (HTTP 500): retry later]
  - Also: <https://sos.oregon.gov/elections/Pages/historical-data.aspx>
  - Look for: **Needed by 2027-01-04** (Garrett's and Stephenson's new terms begin 2027-01-04). In the 2026 May Primary Official Results PDF: Garrett's statewide total and that it is a majority for Position 4, and the statewide BOLI Commissioner result (Stephenson).
  - We have now: Both winners taken from Multnomah County's official summary plus the SOS certification release (data/or.yaml:284-302, 641-655); no statewide totals
  - Second pass: moved from Tier 1: vote totals whose winners are already sourced (Multnomah summary and the SOS certification release).
  - Found: (Joe, 2026-12-30) saved both official abstracts; totals are in data/or.yaml.

#### www.courts.oregon.gov (1 item)

- [ ] **OR, Justices' biography table: exact first days, oath dates, Chief Justice selection day** (added 2026-12-06)
  - Open: <https://www.courts.oregon.gov/courts/appellate/supreme/Pages/justices.aspx> [only opens in a browser]
  - Also: <https://www.courts.oregon.gov/courts/Lists/Judges/Supreme.aspx>
  - Look for: In the justices' biography table: each justice's first day or oath date (data uses the Governor's effective dates; the Blue Book gives later 'Appointed' dates) and the day Meagan A. Flynn became Chief Justice.
  - We have now: took_office_on from Governor's release effective dates, Blue Book dates noted (data/or.yaml:548-554 and each row); Chief Justice selection day not read (data/or.yaml:609-611)
  - Second pass: moved from Tier 1: first days and the chief-justice selection day.
  - Found:

### PA (2 items)

#### www.pacodeandbulletin.gov (1 item)

- [ ] **PA, Pa. Bulletin certification notices and Pa. Code election regulations** (added 2026-12-04)
  - Open: <https://www.pacodeandbulletin.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find any Pa. Bulletin notice certifying the 2026 results and the Pa. Code election regulations.
  - We have now: nothing
  - Found:

#### www.pavoterservices.pa.gov (1 item)

- [ ] **PA, Candidate database (2026 nominees and parties) and voter registration lookup** (added 2026-12-04)
  - Open: <https://www.pavoterservices.pa.gov/ElectionInfo/ElectionInfo.aspx> [Incapsula challenge: a person can still open it]
  - Look for: Find the 2026 nominees and their parties in the candidate database, and confirm the voter registration status lookup loads.
  - We have now: Governor running mates and parties from Philadelphia's ballot only: data/pa.yaml:47-51, 137-138
  - Found:

### RI (6 items)

#### www.rilegislature.gov (1 item)

- [ ] **RI, Senate's April 2021 confirmation of Sabina Matos as Lt. Governor** (added 2026-12-04)
  - Open: <https://www.rilegislature.gov/pressrelease/pages/default.aspx> [postback search form: a person can still use it]
  - Also: <https://www.rilegislature.gov/pressrelease/_api/web/lists/getbytitle('PressReleases')/items>
  - Look for: A Senate press release or journal entry giving the day the Senate confirmed Matos in April 2021 (fixes her took_office_on with row 243).
  - We have now: took_office_on left out (data/ri.yaml:356-362)
  - Second pass: moved from Tier 1: first day only.
  - Found:

#### elections.ri.gov (1 item)

- [ ] **RI, Board of Elections' certification of the 2026 general election** (added 2026-12-04)
  - Open: <https://elections.ri.gov/> [bot challenge: a person can still open it]
  - Look for: **Needed by 2027-01-05** (Holders-elect take office 2027-01-05). The Board's certification of the 2026 general (date, certificate or notice), and whether its site links electionresults.ri.gov as the official results.
  - We have now: Taken as certified on electionresults.ri.gov's "isOfficialResults": true flag, approved by Joe (data/ri.yaml:9-24)
  - Second pass: moved from Tier 1: the 'isOfficialResults' flag basis was approved by Joe; this confirms it.
  - Found:

#### governor.ri.gov (1 item)

- [ ] **RI, 2027 inauguration date; Governor contact page; Foulkes transition page** (added 2026-12-04)
  - Open: <https://governor.ri.gov/> [bot challenge: a person can still open it]
  - Look for: **Needed by 2027-01-05** (Foulkes's term begins 2027-01-05). The 2027 inauguration date (data uses 2027-01-05), a contact page for the action link, and any Foulkes transition page.
  - We have now: Foulkes's term 2027-01-05, computed from Art. IV, Sec. 1 (data/ri.yaml:347); no page states the 2027 day (data/ri.yaml:73-74); no action link (data/ri.yaml:136-137)
  - Second pass: moved from Tier 1: the term start is computed from Art. IV, Sec. 1; contact and transition pages.
  - Found:

#### ltgov.ri.gov (1 item)

- [ ] **RI, Sabina Matos's April 2021 swearing-in date; Lt. Governor contact page** (added 2026-12-04)
  - Open: <https://ltgov.ri.gov/> [bot challenge: a person can still open it]
  - Look for: The day Matos was sworn in as Lieutenant Governor in April 2021 (Open States says 2021-04-14), and a contact page for the action link.
  - We have now: took_office_on left out (data/ri.yaml:356-362, 369-372); no action link (data/ri.yaml:162-163)
  - Second pass: moved from Tier 1: first day and contact page.
  - Found:

#### riag.ri.gov (1 item)

- [ ] **RI, Peter Neronha's swearing-in date; AG consumer complaint page** (added 2026-12-04)
  - Open: <https://riag.ri.gov/> [bot challenge: a person can still open it]
  - Look for: **Needed by 2027-01-05** (Neronha's term ends 2027-01-05). The day Neronha was sworn in (data uses 2019-01-01), and a consumer complaint page for the action link.
  - We have now: 2019-01-01, computed from Art. IV, Sec. 1 (data/ri.yaml:409-413, 422); no action link (data/ri.yaml:211-212)
  - Second pass: moved from Tier 1: first day (computed) and action link.
  - Found:

#### treasury.ri.gov (1 item)

- [ ] **RI, General Treasurer James Diossa's official name and start date** (added 2026-12-04)
  - Open: <https://treasury.ri.gov/> [bot challenge: a person can still open it]
  - Look for: How the office writes Diossa's name and the day he took office (data uses 2023-01-03), and that the site links findrimoney.gov.
  - We have now: "James A. Diossa" from the ballot, start 2023-01-03 computed (data/ri.yaml:449-462); findrimoney.gov action link (data/ri.yaml:245-252)
  - Second pass: moved from Tier 1: a name spelling and a computed start date.
  - Found:

### SC (2 items)

#### www.enr-scvotes.org (1 item)

- [ ] **SC, Certified 2026 statewide vote totals for the seven executive contests** (added 2026-12-04)
  - Open: <https://www.enr-scvotes.org/SC/127300/web.345435/#/summary> [robots.txt closed to tools: a person can still open it]
  - Look for: The official certified vote totals for Governor/Lt. Governor (Wilson/Reichenbach), Secretary of State, Attorney General, Treasurer, Comptroller General, Superintendent of Education and Commissioner of Agriculture.
  - We have now: Winners from SEC candidate tracking and certification from the Board of State Canvassers minutes (data/sc.yaml:25-42); no totals
  - Found:

#### ltgov.sc.gov (1 item)

- [ ] **SC, Pamela Evette's first day (2019-01-09); Lt. Governor's duties and action link** (added 2026-12-04)
  - Open: <https://ltgov.sc.gov/> [site did not connect]
  - Also: <https://www.ltgov.sc.gov/>
  - Look for: **Needed by 2027-01-13** (Evette's term ends 2027-01-13). Evette's first day in office (data uses 2019-01-09), what the office does now, and a resident action link.
  - We have now: 2019-01-09 computed and matching Open States (data/sc.yaml:447-459); duties from the constitution (data/sc.yaml:141-147); action link is the Governor's contact page (data/sc.yaml:160-165)
  - Second pass: moved from Tier 1: first day computed and matching Open States; duties and action link.
  - Found:

### SD (2 items)

#### github.com (1 item)

- [ ] **SD, Commissioner-elect Don Haggar is the former District 10 representative** (added 2026-12-06)
  - Open: <https://github.com/openstates/people/tree/main/data/sd/retired> [not a refusal: no official page ties the two]
  - Look for: A PUC or Legislature biography stating that Don Haggar served in the House (District 10, 2013-2018), to back reusing that Open States id.
  - We have now: Id reused by name only, approved by Joe on the Barringer precedent (data/sd.yaml:969-975)
  - Found:

#### sdsos.gov (1 item)

- [ ] **SD, Oath dates for the justices and PUC commissioners (Gusinsky, Hanson); Haggar's 2027 oath** (added 2026-12-06)
  - Open: <https://sdsos.gov/general-information/executive-actions/oaths-of-office/search/Default.aspx> [only opens in a browser]
  - Look for: **Needed by 2027-01-05** (Haggar's term begins 2027-01-05 (computed)). Search the SOS oath records for Gusinsky (2025-12-08 or 2025-12-09), Hanson (2003 start), the other justices and commissioners, and later Haggar's January 2027 oath.
  - We have now: Gusinsky 2025-12-08 from his UJS bio, a later release says Dec. 9 (data/sd.yaml:1148-1158); Hanson's 2003-01-07 computed (927-928); Haggar's start computed (966-968)
  - Second pass: moved from Tier 1: oath days; Haggar's start is computed from the rule.
  - Found:

### TN (11 items)

#### www.capitol.tn.gov (2 items)

- [ ] **TN, General Assembly: constitution, Senate size 33, roll-call URLs, 2027 session and elections** (added 2026-12-04)
  - Open: <https://www.capitol.tn.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://wapp.capitol.tn.gov/>
  - Look for: **Needed by 2027-01-12** (organizational session 2027-01-12 (computed)). Confirm the Senate has 33 members, the 2027 organizational session date, the January 2027 Speaker (Lt. Governor) election and joint-convention elections; note a member's roll-call vote URL pattern.
  - We have now: Senate 33 from Art. II, Sec. 6 reprint and Open States (data/tn.yaml:190-194); session 2027-01-12 computed (tn.yaml:248-250); no roll-call pattern
  - Second pass: moved from Tier 1: seat count already sourced; session date computed; URL pattern.
  - Found:

- [ ] **TN, Const. Art. VI, Secs. 2, 3, 5 and the 2014 amendment as adopted; Hixson's confirmation** (added 2026-12-06)
  - Open: <https://www.capitol.tn.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://criminalcourt.knoxcounty.org/assets/pdfs/Tennessee-Constitution.pdf>
  - Look for: Confirm five justices and the grand-division limit (Sec. 2), eight-year term and retention (Sec. 3), AG appointment (Sec. 5), the 2014 amendment as adopted, and the legislature's confirmation of Hixson.
  - We have now: 2014 Sec. 3 text from Montgomery County's notice (data/tn.yaml:309-320); seats 5 and term 8 are leads (tn.yaml:367-372); AG from the old reprint (tn.yaml:113-116); Hixson confirmation a lead (tn.yaml:519-524)
  - Second pass: moved from Tier 1: court rules and leads; no holder or term date in the window rests on them.
  - Found:

#### www.tn.gov (2 items)

- [ ] **TN, Governor's duties and contact pages, Lee's inauguration dates, 2027 inauguration; AG page** (added 2026-12-04)
  - Open: <https://www.tn.gov/governor> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.tn.gov/governor/contact-us.html>, <https://www.tn.gov/attorneygeneral>
  - Look for: **Needed by 2027-01-15** (Lee's term ends 2027-01-15 (computed)). Find the Governor's duties text, confirm the contact page for the action link, Bill Lee's first inauguration date, the Governor-elect transition and 2027 inauguration date, and the AG's appointment and Skrmetti's start date.
  - We have now: Lee from Open States (2019-01-19 to 2027-01-16) at data/tn.yaml:139-155; no action link (tn.yaml:176-177); AG left out as appointed (tn.yaml:113-116)
  - Second pass: moved from Tier 1: duties and contact pages; the Governor's term-start rule is in the constitution and code items, which stay in Tier 1.
  - Found:

- [ ] **TN, Governor's releases appointing Hixson, Campbell, Tarwater, Wagner; TPUC list and statute** (added 2026-12-06)
  - Open: <https://www.tn.gov/governor/news/2026/1/22/gov--lee-announces-key-judicial-appointments.html> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.tn.gov/tpuc/agency/tra-history-and-leadership.html>
  - Look for: Find the appointment releases for Hixson (2026-01-22) and earlier for Campbell, Tarwater and Wagner; and the TPUC commissioner list and 65-1-101 as tn.gov states it.
  - We have now: Appointments are leads only (data/tn.yaml:470-473, 489-491, 504-507, 519-524); TPUC appointment a lead (tn.yaml:274-280)
  - Second pass: moved from Tier 1: appointment releases (leads) and an appointed commission.
  - Found:

#### tpucdockets.tn.gov (1 item)

- [ ] **TN, TPUC docket orders confirming commissioners are appointed, with names** (added 2026-12-06)
  - Open: <https://tpucdockets.tn.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find an order naming the commissioners and confirming they are appointed.
  - We have now: TPUC left out as appointed, lead only (data/tn.yaml:274-292)
  - Found:

#### www.knoxcounty.org (1 item)

- [ ] **TN, Knox County's official 2026-08-06 retention report (Hixson, Wagner)** (added 2026-12-06)
  - Open: <https://www.knoxcounty.org/election/archive/2026-08-06/cumulative.pdf> [closed under the AI-agent rule: a person can still open it]
  - Look for: Confirm Knox County's counts for the Hixson and Wagner retention questions (pass 1 read Hixson 49,488 69.48%, Wagner 49,272 70.24% Retain).
  - We have now: Knox no longer cited; Shelby and Loudon counts at data/tn.yaml:429-437
  - Found:

#### www.tbpr.org (1 item)

- [ ] **TN, Board of Professional Responsibility: Supreme Court orders naming the sitting justices** (added 2026-12-06)
  - Open: <https://www.tbpr.org/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find a recent Supreme Court order that names the sitting justices.
  - We have now: Roster from county ballot labels (data/tn.yaml:412-424)
  - Found:

#### advance.lexis.com (1 item)

- [ ] **TN, Tenn. Code 65-1-101, 16-3-101/-102, appellate term cycle, 2-3-203, Chief Justice rule** (added 2026-12-06)
  - Open: <https://advance.lexis.com/container?config=014CJAA5ZGVhZjA3NS02MmMzLTRlZWQtOGJjNC00YzQ1MmZlNzc2YWYKAFBvZENhdGFsb2e9zYpNUjTRaIWVfyrur9ud> [only opens in a browser]
  - Look for: Read 65-1-101 (TPUC), 16-3-101/-102 (court size, residence), the appellate term cycle and September 1 start (17-4-114/-115 or wherever), 2-3-203 (August election day) and the Chief Justice selection rule.
  - We have now: Leads only (data/tn.yaml:274-277, 337-346, 374-376)
  - Second pass: moved from Tier 1: statutes and rules for appointed offices and courts.
  - Found:

#### www.tncourts.gov (1 item)

- [ ] **TN, Attorney General appointment by the Supreme Court; statewide 2026-08-06 retention results** (added 2026-12-04)
  - Open: <https://www.tncourts.gov/> [cookie challenge: a person can still open it]
  - Look for: **Needed by 2026-09-01** (retained term would begin 2026-09-01 (lead)). Confirm the Supreme Court appoints the Attorney General, and find the statewide 2026-08-06 retention results for Hixson and Wagner.
  - We have now: AG appointment from the old Blue Book reprint (data/tn.yaml:113-116); retention pending, county counts only (tn.yaml:426-440)
  - Second pass: moved from Tier 1: the same retention results as the sos.tn.gov item, which stays in Tier 1; the AG rule is already applied.
  - Found:

#### criminalcourt.knoxcounty.org (1 item)

- [ ] **TN, Constitution quotes (terms, start days, Governor's election) from an official copy** (added 2026-12-05)
  - Open: <https://criminalcourt.knoxcounty.org/assets/pdfs/Tennessee-Constitution.pdf> [closed under the AI-agent rule (sibling host): a person can still open it]
  - Look for: **Needed by 2027-01-15** (Governor term change rests on these quotes). Confirm the constitution quotes on terms, start days and the Governor's election by the General Assembly's count against an official copy.
  - We have now: Quotes from the reprint, no longer cited, at data/tn.yaml:75-90, 163-171, 198-200
  - Second pass: moved from Tier 1: the same constitution quotes as the publications.tnsosfiles.com item, which stays in Tier 1.
  - Found:

#### tnelectionresults.com (1 item)

- [ ] **TN, Certified 2026 Governor result on the SOS results site** (added 2026-12-04)
  - Open: <https://tnelectionresults.com/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://sos.tn.gov/elections/results>
  - Look for: **Needed by 2027-01-15** (Lee's term ends 2027-01-15 (computed; Open States 2027-01-16)). Same as row 257: the certified statewide 2026 Governor result and Senate districts on the ballot, on the results site.
  - We have now: Only Loudon County's count (data/tn.yaml:157-162)
  - Second pass: moved from Tier 1: the same Governor result as the sos.tn.gov item, which stays in Tier 1.
  - Found:

### TX (5 items)

#### electionresults.sos.state.tx.us (1 item)

- [ ] **TX, Mixed-case spellings of Eckhardt, Flores and Tucker** (added 2026-12-05)
  - Open: <https://electionresults.sos.state.tx.us/results.html> [not a refusal: results print capitals only]
  - Look for: How Sarah Eckhardt, Benjamin Flores and Clayton Tucker spell their names in mixed case, from a certificate or their own official pages once sworn in.
  - We have now: Names only in capitals in comments (data/tx.yaml:344-345, 393-394, 432-433); no holder-elect rows
  - Found:

#### statutes.capitol.texas.gov (1 item)

- [ ] **TX, Constitution Article V (courts: size, six-year terms)** (added 2026-12-03)
  - Open: <https://statutes.capitol.texas.gov/Docs/CN/htm/CN.5.htm> [only opens in a browser]
  - Also: <https://statutes.capitol.texas.gov/Docs/CN/htm/CN.4.htm>, <https://tcss.legis.texas.gov/resources/CN/htm/CN.5.htm>, <https://tcss.legis.texas.gov/resources/CN/htm/CN.4.htm>
  - Look for: Article V's text on the Supreme Court and Court of Criminal Appeals (number of members, election, six-year terms). Article IV is already covered from tcss.legis.texas.gov. Also: Const. Art. IV, Sec. 21: that the Governor appoints the Secretary of State (with Senate consent), quoted.
  - We have now: Art. IV read on tcss.legis.texas.gov (data/tx.yaml:29, 279, 320); court sizes and terms from txcourts.gov (data/tx.yaml:160-163, 176-178); Art. V not cited
  - Found:

#### goelect.txelections.civixapps.com (1 item)

- [ ] **TX, 2026 primary and runoff results for Comptroller and Agriculture Commissioner** (added 2026-12-05)
  - Open: <https://goelect.txelections.civixapps.com/ivis-enr-ui/races> [robots.txt closed to tools: a person can still open it]
  - Look for: Republican primary (2026-03-03) and runoff (2026-05-26) results for Comptroller (Huffines; any Hancock run) and Agriculture Commissioner (how Sheets beat Miller), plus the Democratic primaries.
  - We have now: Only that Sheets is the Republican nominee and how Miller lost is a hand check (data/tx.yaml:429-436)
  - Second pass: moved from Tier 1: primary results that change no holder.
  - Found:

#### tea.texas.gov (1 item)

- [ ] **TX, State Board of Education: 15 districts, partisan, term length, official page** (added 2026-12-03)
  - Open: <https://tea.texas.gov/about-tea/governance/state-board-of-education> [page moved: find its new address]
  - Look for: The SBOE page at its new address: that it has 15 members elected from districts on a partisan ballot, and their term length.
  - We have now: nothing: no State Board of Education office in data/tx.yaml (header data/tx.yaml:7-8 says it is to be added)
  - Second pass: moved from Tier 1: adds a new office; nothing now shown is wrong.
  - Found:

#### www.texasattorneygeneral.gov (1 item)

- [ ] **TX, Ken Paxton's exact first day as Attorney General (2015-01-05)** (added 2026-12-05)
  - Open: <https://www.texasattorneygeneral.gov/about-office> [robots.txt closed to tools: a person can still open it]
  - Look for: The day Paxton was first sworn in as Attorney General (expected 2015-01-05), stated on the page.
  - We have now: took_office_on left out (data/tx.yaml:213-220); House Journal gives only "January of 2015"
  - Second pass: moved from Tier 1: first day only.
  - Found:

### UT (5 items)

#### le.utah.gov (2 items)

- [ ] **UT, Nielsen's Senate confirmation vote (2025-11-19)** (added 2026-12-06)
  - Open: <https://le.utah.gov/sessions/es.jsp> [journal not posted yet]
  - Also: <https://le.utah.gov/Session/ExtraordinarySessions/2025E7-journal.pdf>
  - Look for: The Senate's roll-call vote consenting to John Nielsen, once the 7th Extraordinary Session journal is posted. The date 2025-11-19 is already in the data from a Governor's release.
  - We have now: Date 2025-11-19 from the Governor's release of 2026-03-25 (data/ut.yaml:701-705); the vote not read
  - Found:

- [ ] **UT, Did the Senate consent to a new Chief Justice on 2026-10-21?** (added 2026-12-06)
  - Open: <https://le.utah.gov/sessions/es.jsp> [journal not posted yet]
  - Also: <https://le.utah.gov/Session/ExtraordinarySessions/14thEXSESS26journal.pdf>
  - Look for: Whether the 14th Extraordinary Session (2026-10-21) consented to a Chief Justice or any Supreme Court item, once its journal is posted.
  - We have now: No Chief Justice named (data/ut.yaml:473-475)
  - Found:

#### hotlineform.utah.gov (1 item)

- [ ] **UT, State Auditor's hotline form loads** (added 2026-12-04)
  - Open: <https://hotlineform.utah.gov/>
  - Look for: That the hotline reporting form loads from the Auditor's hotline page.
  - We have now: Action link is the hotline page on auditor.utah.gov (data/ut.yaml:298-303)
  - Found:

#### attorneygeneral.utah.gov (1 item)

- [ ] **UT, Attorney General Derek Brown's oath date (2025-01-06 or 2025-01-09)** (added 2026-12-04)
  - Open: <https://attorneygeneral.utah.gov/>
  - Look for: The day Brown took the oath: 2025-01-06 (the constitutional start) or the 2025-01-09 inauguration.
  - We have now: Holder from Open States, starting 2025-01-07 (data/ut.yaml:214-220)
  - Second pass: moved from Tier 1: oath day only; the holder comes from Open States.
  - Found:

#### www.utcourts.gov (1 item)

- [ ] **UT, Supreme Court roster, each justice's swearing-in date, Chief Justice after Durrant** (added 2026-12-06)
  - Open: <https://www.utcourts.gov/> [refuses tools: a person can still open it]
  - Look for: Confirm the seven sitting justices, each one's swearing-in date, and who is Chief Justice since Durrant retired 2026-08-31.
  - We have now: Seven justices rebuilt from Governor's releases and Senate journals (data/ut.yaml:572-611); took_office_on computed from Senate approval (data/ut.yaml:605-611); no Chief Justice named (data/ut.yaml:473-475)
  - Second pass: moved from Tier 1: the roster is already rebuilt from releases and journals; swearing-in days and a chief-justice note.
  - Found:

### VT (4 items)

#### electionresults.vermont.gov (1 item)

- [ ] **VT, Confirm 2026 official results and six signed canvass reports in a browser** (added 2026-12-04)
  - Open: <https://electionresults.vermont.gov/> [only opens in a browser; canvass PDFs are scans]
  - Look for: That the header reads 'OFFICIAL 11/17/2026 06:58 PM' and that the six signed canvass reports (Reports > Canvass Report, Statewide) match the file's winners and totals.
  - We have now: Winners and totals for all six offices from the rendered site and scanned reports (data/vt.yaml:95-131)
  - Second pass: moved from Tier 1: re-confirms results and reports already read.
  - Found:

#### governor.vermont.gov (1 item)

- [ ] **VT, Governor: 2027 inauguration date and oath, preferred name, contact page** (added 2026-12-04)
  - Open: <https://governor.vermont.gov/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Look for: The 2027 inauguration and oath date; whether the office writes 'Phil' or 'Philip B. Scott'; the office page and a contact page for an action link.
  - We have now: Name 'Phil Scott' from the 2026 canvass (data/vt.yaml:468); 2027 start not known (data/vt.yaml:77-90); no action link (data/vt.yaml:185-186)
  - Second pass: moved from Tier 1: the 2027 start comes with the Joint Assembly item, which stays in Tier 1; the rest is name spelling and contact page.
  - Found:

#### ltgov.vermont.gov (1 item)

- [ ] **VT, Lt. Governor: Rodgers's and Gray's oath dates, office and contact pages** (added 2026-12-04)
  - Open: <https://ltgov.vermont.gov/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Look for: Rodgers's 2025 oath date and Gray's 2027 oath date; the office page and a contact link.
  - We have now: Rodgers took office 2025-01-09, the day the Joint Assembly elected him (data/vt.yaml:480-494); Gray's 2027 term not yet added (data/vt.yaml:113-119); no action link (data/vt.yaml:208-209)
  - Second pass: moved from Tier 1: oath days; Gray's term waits on the Joint Assembly item, which stays in Tier 1.
  - Found:

#### sos.vermont.gov (1 item)

- [ ] **VT, SOS: any 2026 recount, unsigned State certificate, official results links** (added 2026-12-04)
  - Open: <https://sos.vermont.gov/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Look for: Whether any 2026 recount was requested; the unsigned certificate of election prepared under 17 V.S.A. § 2592(k); whether sos.vermont.gov links electionresults and electionarchive as official; also the office and Elections Division pages.
  - We have now: Signed canvass reports certified 2026-11-10 (data/vt.yaml:95-110); results site footer names sos.vermont.gov (data/vt.yaml:279-282); nothing on recounts
  - Second pass: moved from Tier 1: certification already comes from the signed canvass reports.
  - Found:

### WA (7 items)

#### www.sos.wa.gov (3 items)

- [ ] **WA, Secretary of State Steve Hobbs's first day in office (November 2021)** (added 2026-12-04)
  - Open: <https://www.sos.wa.gov/about-office/secretary-state-steve-hobbs> [not a refusal: no readable page gives the day]
  - Look for: The exact day Hobbs took office in November 2021 (Open States says 2021-11-22), from a release or oath record.
  - We have now: took_office_on left out (data/wa.yaml:630-635)
  - Second pass: moved from Tier 1: first day only.
  - Found:

- [ ] **WA, Oath days for the 2025 executive terms and first-term starts (2017, 2021)** (added 2026-12-04)
  - Open: <https://www.sos.wa.gov/elections/voters/helpful-information/elected-officials> [not a refusal: no readable page states an oath day]
  - Look for: Actual oath days for the 2025 terms of the Lt. Governor, SOS, Treasurer, Auditor, AG, Lands Commissioner, Superintendent and Insurance Commissioner, and first-term start days for Heck and Pellicciotti (2021) and McCarthy and Reykdal (2017).
  - We have now: All computed from RCW 43.01.010 (data/wa.yaml:565-568; Heck :610-611, Pellicciotti :664-665, McCarthy :697, Reykdal :763)
  - Second pass: moved from Tier 1: oath days; the terms are computed from RCW 43.01.010.
  - Found:

- [ ] **WA, Re-confirm 2024 statewide canvass lines (pp. 3-4) and 2026 Supreme Court lines (pp. 7-8)** (added 2026-12-04)
  - Open: <https://www.sos.wa.gov/sites/default/files/2026-12/Official%20canvass%20of%20returns%20G2026_Certification%2012%2003%202026.pdf> [scanned PDF]
  - Also: <https://www.sos.wa.gov/sites/default/files/2024-12/Official%20Canvass%20of%20the%20Returns%20G2024_%20Certification%2012%2004%202024.pdf>
  - Look for: Re-read the 2024 canvass statewide lines (pages 3-4): winners, figures and stated party preference. The 2026 Supreme Court part is already cross-checked (see line 498).
  - We have now: 2024 winners and party preferences read from rendered pages (data/wa.yaml:565-574); 2026 court figures cross-checked in official results data (data/wa.yaml:820-825)
  - Second pass: moved from Tier 1: re-confirms canvass lines already read.
  - Found:

#### app.leg.wa.gov (2 items)

- [ ] **WA, Current RCW text of the executive, legislative and election sections used** (added 2026-12-04)
  - Open: <https://app.leg.wa.gov/rcw/> [robots.txt closed to tools: a person can still open it]
  - Look for: That the current RCW text of 43.01.010, 48.02.010/.020, 44.04.010/.021, 29A.04.110, 29A.04.127, 29A.52.112, 29A.52.231, 29A.04.230, 29A.60.250 and 43.17.020 matches the 2026 RCW Archive copies.
  - We have now: All read in the 2026 RCW Archive on lawfilesext.leg.wa.gov (data/wa.yaml:6-14)
  - Found:

- [ ] **WA, Current RCW text of the court and election sections used** (added 2026-12-06)
  - Open: <https://app.leg.wa.gov/rcw/> [robots.txt closed to tools: a person can still open it]
  - Look for: That the current RCW text of 2.04.070, 2.04.071, 2.04.100, 29A.04.133, 29A.04.321, 29A.36.170, 29A.52.220, 29A.52.231 and 80.01.010 matches the 2026 RCW Archive copies.
  - We have now: All read in the 2026 RCW Archive (data/wa.yaml:6-14, 446-448, 461, 500-532)
  - Found:

#### leg.wa.gov (1 item)

- [ ] **WA, Senate term end for seats elected 2024: January 9 vs January 8, 2029** (added 2026-12-04)
  - Open: <https://leg.wa.gov/about-the-legislature/senate/administration/term-expirations/> [not a refusal: two official sources disagree]
  - Look for: Which day the 2024 Senate terms end: leg.wa.gov prints January 9, 2029, while RCW 44.04.021 gives 2029-01-08.
  - We have now: Both noted, unresolved; Senate holders come from Open States (data/wa.yaml:379-382)
  - Found:

#### www.courts.wa.gov (1 item)

- [ ] **WA, Oath days of Justices Melody (Pos. 1) and Angelis (Pos. 5) for their elected terms** (added 2026-12-06)
  - Open: <https://www.courts.wa.gov/newsinfo/?fa=newsinfo.presslist> [not a refusal: not yet published]
  - Look for: The days Colleen Melody and Theo Angelis took the oath for the unexpired terms they won on 2026-11-03 (after the 2026-12-03 certification).
  - We have now: One row each, appointment term to 2029-01-08; elected-term oath day missing (data/wa.yaml:852-857, 1012-1015)
  - Second pass: moved from Tier 1: oath days; the term end is already set.
  - Found:

### WV (4 items)

#### wv.accessgov.com (1 item)

- [ ] **WV, Governor's contact form action link** (added 2026-12-04)
  - Open: <https://wv.accessgov.com/governor/Forms/Page/submitcomment-governor/contact-governor> [drawn by script: only opens in a browser]
  - Look for: Confirm the Governor's comment form loads in a browser.
  - We have now: Action link listed, read in a rendered page (data/wv.yaml:126-132)
  - Found:

#### www.wvunclaimedproperty.gov (1 item)

- [ ] **WV, Treasurer's unclaimed property search action link** (added 2026-12-04)
  - Open: <https://www.wvunclaimedproperty.gov/> [drawn by script: only opens in a browser]
  - Look for: Confirm the unclaimed property search loads in a browser.
  - We have now: Action link listed, read in a rendered page (data/wv.yaml:217-222)
  - Found:

#### apps.sos.wv.gov (1 item)

- [ ] **WV, 2016 Agriculture Commissioner result (Leonhardt's start in January 2017)** (added 2026-12-04)
  - Open: <https://apps.sos.wv.gov/elections/results/> [form postback failed: try in a browser]
  - Look for: Pull the 2016 general result for Commissioner of Agriculture showing Kent Leonhardt elected (and ideally 2020), proving his stretch began with the January 2017 term.
  - We have now: took_office_on 2017-01-16 computed; WVDA release "When my administration took over in 2017" (data/wv.yaml:562-566, :579)
  - Second pass: moved from Tier 1: backs a computed first day only.
  - Found:

#### candidates.wvsos.gov (1 item)

- [ ] **WV, 2026 general candidate listing: nominees and party labels for legislative races** (added 2026-12-04)
  - Open: <https://candidates.wvsos.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: **Needed by 2026-12-01** (2026 class took office 2026-12-01). List the 2026 general nominees and their party labels for every legislative race.
  - We have now: nothing (data/wv.yaml:76-79)
  - Second pass: moved from Tier 1: the official results item (Clarity) and the roster item stay in Tier 1; the candidate list only adds party labels for nominees.
  - Found:

### WY (4 items)

#### governor.wyo.gov (2 items)

- [ ] **WY, Governor's contact form loads; 2027 inauguration date** (added 2026-12-04)
  - Open: <https://governor.wyo.gov/contact/governor> [only opens in a browser]
  - Look for: **Needed by 2027-01-04** (Barlow's term begins 2027-01-04). That the contact form renders, and any announced 2027 inauguration date for Governor-elect Eric Barlow (expected 2027-01-04).
  - We have now: Contact link listed, form unseen (data/wy.yaml:139-145); inauguration not announced, 2027-01-04 computed (data/wy.yaml:84-90, 461)
  - Second pass: moved from Tier 1: the inauguration date is computed from the rule; contact form.
  - Found:

- [ ] **WY, Governor's releases: Hill and Fenn appointments, Kautz retirement, 2026 statements** (added 2026-12-06)
  - Open: <https://governor.wyo.gov/news-releases> [only opens in a browser]
  - Also: <https://governor.wyo.gov/news-releases/governor-gordon-appoints-bridget-hill-to-the-wyoming-supreme-court>, <https://governor.wyo.gov/news-releases/governor-appoints-judge-john-fenn-to-the-wyoming-supreme-court>
  - Look for: Confirm Hill's appointment (released 2025-04-11, effective 2025-05-28), Fenn's (released 2021-12-02, effective 2022-01-17), Kautz's retirement at 70, and the 2026 statements used for 'how it reaches you'.
  - We have now: Read in a rendered page: Fenn took_office_on 2022-01-17 (data/wy.yaml:717-721, 729); Hill 2025-05-28 (data/wy.yaml:740-744, 758)
  - Second pass: moved from Tier 1: re-confirms releases already read in a rendered page.
  - Found:

#### sos.wyo.gov (1 item)

- [ ] **WY, Canvassing Board minutes and signed certificate (2026-11-10) for the 2026 general** (added 2026-12-04, 2026-12-06)
  - Open: <https://sos.wyo.gov/Elections/Docs/2026/Results/General/2026_General_State_Canvassing_Board_Minutes.pdf> [scanned PDF]
  - Look for: **Needed by 2027-01-04** (2026 winners take office 2027-01-04). Re-read the minutes and certificate by eye: certification on 2026-11-10 and the winners' party words. Also: Re-read page 3 ('all judges up for retention votes were retained') and the page 6 certificate dated 2026-11-10.
  - We have now: Certification and party wording read by eye from a local render (data/wy.yaml:22-33, 74-80); party letters also in the text-layer summary
  - Second pass: moved from Tier 1: re-reads minutes and a certificate already read by eye.
  - Found:

#### www.wyocourts.gov (1 item)

- [ ] **WY, Supreme Court: first days of Boomgaarden, Gray, Jarosh; Boomgaarden's Chief Justice start** (added 2026-12-06)
  - Open: <https://www.wyocourts.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://wyocourts.gov/>
  - Look for: took_office_on (appointment or swearing-in day) for Boomgaarden, Gray and Jarosh, and the day Boomgaarden became Chief Justice. The five-justice roster is already backed by the 2026 House Journal.
  - We have now: Roster from the 2026 House Journal (data/wy.yaml:628-633); took_office_on left out for the three (data/wy.yaml:678, 700, 782-783); Chief Justice start not found (data/wy.yaml:674-675)
  - Second pass: moved from Tier 1: first days and a chief-justice start.
  - Found:

## Tier 3: nice to have

### AK (1 item)

#### www.akleg.gov (1 item)

- [ ] **AK, Where legislators' votes are published (URL pattern)** (added 2026-12-04)
  - Open: <https://www.akleg.gov/vote_search/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find the URL pattern for a member's vote record or a roll-call page on akleg.gov.
  - We have now: nothing
  - Found:

### AL (1 item)

#### alaleg.gov (1 item)

- [ ] **AL, Legislature: member page URL pattern and where roll-call votes are published** (added 2026-12-04)
  - Open: <https://alaleg.gov/senate/leaders-and-members/members> [only opens in a browser]
  - Look for: The URL pattern of a legislator's page and the page where a member's roll-call votes are published.
  - We have now: nothing (no member or vote links in data/al.yaml)
  - Found:

### AZ (3 items)

#### apps.azleg.gov (1 item)

- [ ] **AZ, URL pattern for a legislator's roll-call votes** (added 2026-12-04)
  - Open: <https://apps.azleg.gov/>
  - Look for: Find where a member's roll-call votes are published and the URL pattern.
  - We have now: nothing
  - Found:

#### az529.gov (1 item)

- [ ] **AZ, Treasurer's AZ529 college savings page as an alternative action link** (added 2026-12-04)
  - Open: <https://az529.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Confirm the AZ529 page loads and suits an action link.
  - We have now: Treasurer action is the financial education page (data/az.yaml:178-182)
  - Found:

#### my.arizona.vote (1 item)

- [ ] **AZ, Secretary of State's own duties text and Voter Information Portal action link** (added 2026-12-04)
  - Open: <https://my.arizona.vote/WhereToVote.aspx?s=individual> [robots.txt closed to tools: a person can still open it]
  - Also: <https://azsos.gov/>
  - Look for: Confirm the portal loads (for an action link) and copy the office's own description of its duties.
  - We have now: Duties from the Clean Elections guide ("acts as the Chief Election Officer", data/az.yaml:128-131); no action link
  - Found:

### CA (1 item)

#### appellatecases.courtinfo.ca.gov (1 item)

- [ ] **CA, Supreme Court case search as a second action link** (added 2026-12-05)
  - Open: <https://appellatecases.courtinfo.ca.gov/search.cfm?dist=0> [robots.txt closed to tools: a person can still open it]
  - Look for: Confirm the case search loads in a browser.
  - We have now: Not used; opinions link only (data/ca.yaml:301-305, :319-321)
  - Found:

### CO (3 items)

#### ltgovernor.colorado.gov (1 item)

- [ ] **CO, Lieutenant Governor: official page, statutory duties, action link** (added 2026-12-04)
  - Open: <https://ltgovernor.colorado.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The Lieutenant Governor's official page, what the office does by statute, and a resident action link. The holder is already covered.
  - We have now: Holder Primavera from SOS directories (data/co.yaml:389-391); duty only from Const. Art. IV, Sec. 13(1) (data/co.yaml:107-111); no page or action link
  - Found:

#### treasury.colorado.gov (1 item)

- [ ] **CO, State Treasurer: Treasury's own description of the office** (added 2026-12-04)
  - Open: <https://treasury.colorado.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The Treasury's own page describing the office (investments, state cash management) beyond unclaimed property.
  - We have now: Only unclaimed property described (data/co.yaml:146-150)
  - Found:

#### www.coag.gov (1 item)

- [ ] **CO, Attorney General: own duties description, Weiser's page, complaint form loads** (added 2026-12-04)
  - Open: <https://www.coag.gov/> [bot challenge: a person can still open it]
  - Also: <https://coag.gov/file-complaint/>
  - Look for: The office's own description of its duties, Phil Weiser's page, and that the complaint form loads.
  - We have now: Holder from SOS directories (data/co.yaml:488-491); duties only via Stop Fraud Colorado (data/co.yaml:170-174); action link stopfraudcolorado.gov (data/co.yaml:188-194)
  - Found:

### CT (3 items)

#### portaldir.ct.gov (1 item)

- [ ] **CT, Secretary of the State action link: voter registration and polling-place lookup** (added 2026-12-04)
  - Open: <https://portaldir.ct.gov/sots/LookUp.aspx> [bot protection page: a person can still open it]
  - Look for: Confirm the voter lookup loads and works, and quote its heading, so it can replace the MyVote.CT.gov fact sheet as the action link.
  - We have now: Action link is the Voter Fact Sheet page (data/ct.yaml:162-167)
  - Found:

#### voterregistration.ct.gov (1 item)

- [ ] **CT, Online voter registration link (from the SOTS home page) loads** (added 2026-12-04)
  - Open: <https://voterregistration.ct.gov/OLVR/welcome.do> [robots.txt unreachable: a person can still open it]
  - Look for: Confirm the online voter registration page loads and note its heading.
  - We have now: nothing (ct.yaml:163-165 notes it as a hand check)
  - Found:

#### www.cga.ct.gov (1 item)

- [ ] **CT, General Assembly: legislator page URL pattern and bill history to roll-call links** (added 2026-12-04)
  - Open: <https://www.cga.ct.gov/asp/menu/slist.asp> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.cga.ct.gov/asp/menu/hlist.asp>
  - Look for: Note the URL pattern of a legislator's page, and how a bill's status page links to its roll calls (confirm the Senate vote PDF pattern /{year}/VOTE/S/PDF/...SV...).
  - We have now: nothing
  - Found:

### DE (1 item)

#### legis.delaware.gov (1 item)

- [ ] **DE, Legislature roll-call pages as the vote link; per-roll-call URL once GA 154 votes exist** (added 2026-12-04)
  - Open: <https://legis.delaware.gov/RollCall/Senate> [only opens in a browser]
  - Also: <https://legis.delaware.gov/RollCall/House>
  - Look for: Confirm the roll-call pages are the right outbound vote link, and whether a bill page gives a stable URL per roll call once GA 154 votes exist.
  - We have now: nothing (no vote links in data/de.yaml)
  - Found:

### FL (5 items)

#### www.flgov.com (2 items)

- [ ] **FL, Governor's office contact page (action link)** (added 2026-12-05)
  - Open: <https://www.flgov.com/eog/leadership/people/ron-desantis/contact> [robots.txt closes it to Claude-Web: a person can still open it]
  - Look for: A page where a resident can contact the Governor's office (form, email or phone). This address carries DeSantis's name and changes in January 2027.
  - We have now: No action link (data/fl.yaml:86-90)
  - Found:

- [ ] **FL, Lieutenant Governor's office contact page (action link)** (added 2026-12-05)
  - Open: <https://www.flgov.com/eog/leadership/people/jay-collins/contact> [robots.txt closes it to Claude-Web: a person can still open it]
  - Look for: A contact page (form, email or phone) for the Lieutenant Governor's office.
  - We have now: No action link (data/fl.yaml:107-110)
  - Found:

#### acis.flcourts.gov (1 item)

- [ ] **FL, Supreme Court action link: case search or opinions page** (added 2026-12-05)
  - Open: <https://acis.flcourts.gov/> [only opens in a browser]
  - Look for: In a browser, that the case search works, or the address of the court's opinions page, for a resident action link.
  - We have now: No action link (data/fl.yaml:284-288)
  - Found:

#### portal.claimyourcashfl.gov (1 item)

- [ ] **FL, CFO unclaimed property search form loads** (added 2026-12-04)
  - Open: <https://portal.claimyourcashfl.gov/ClaimSearch> [robots.txt answers 'Request Rejected': a person can still open it]
  - Look for: That the unclaimed property search form loads and works (it could replace or back the front-site link).
  - We have now: Action link to the front site https://claimyourcashfl.gov/ (data/fl.yaml:148-154)
  - Found:

#### registration.dos.fl.gov (1 item)

- [ ] **FL, Voter registration lookup link (who runs elections)** (added 2026-12-04)
  - Open: <https://registration.dos.fl.gov/> [robots.txt closed to tools (Cloudflare challenge): a person can still open it]
  - Look for: That the voter registration lookup loads and works, for a 'who runs elections' link (not tied to an elected office).
  - We have now: nothing (Secretary of State is appointed, data/fl.yaml:8-10, 49-52)
  - Found:

### GA (3 items)

#### mvp.sos.ga.gov (1 item)

- [ ] **GA, My Voter Page loads (registration and polling place lookup)** (added 2026-12-04)
  - Open: <https://mvp.sos.ga.gov/s/> [only opens in a browser]
  - Also: <https://mvp.sos.ga.gov/s/mvp-landing-page>
  - Look for: Confirm the My Voter Page loads and lets a voter check registration and polling place, for use as the Secretary of State's action link.
  - We have now: data/ga.yaml:152-172: action is https://georgia.gov/register-vote instead
  - Found:

#### www.gasupreme.gov (1 item)

- [ ] **GA, Supreme Court action link (docket search or opinions) loads** (added 2026-12-05)
  - Open: <https://www.gasupreme.gov/docket-search/>
  - Also: <https://www.gasupreme.gov/2026-opinions/>
  - Look for: Confirm the docket search or 2026 opinions page loads, for use as the Supreme Court's action link.
  - We have now: nothing (data/ga.yaml:461-463: no action link)
  - Found:

#### www.legis.ga.gov (1 item)

- [ ] **GA, Legislature: member page and roll-call URL patterns** (added 2026-12-04)
  - Open: <https://www.legis.ga.gov/> [only opens in a browser]
  - Also: <https://www.legis.ga.gov/votes/house>, <https://www.legis.ga.gov/votes/senate>
  - Look for: Confirm the member page pattern (/members/{chamber}/{memberId}) and roll-call vote pages (/votes/house, /votes/senate); optionally an official sentence giving the 56 and 180 totals.
  - We have now: 56 and 180 seats counted from official ballots on results.sos.ga.gov (data/ga.yaml:309-316); no URL patterns
  - Found:

### IA (4 items)

#### electionresults.iowa.gov (1 item)

- [ ] **IA, Whether the election-night results site is the Secretary of State's official results** (added 2026-12-04)
  - Open: <https://electionresults.iowa.gov/> [robots.txt answered 403: a person can still open it]
  - Look for: See whether the Secretary of State links this site as the official results source.
  - We have now: nothing; 2026 results come from the Board of Canvassers' packet (data/ia.yaml:14-27)
  - Found:

#### www.iowacourts.gov (1 item)

- [ ] **IA, Supreme Court opinions page loads (action link)** (added 2026-12-05)
  - Open: <https://www.iowacourts.gov/iowa-courts/supreme-court/supreme-court-opinions/> [robots.txt closes it to AI agents: a person can still open it]
  - Look for: Confirm the opinions page loads and lists Supreme Court opinions, to use as the action link.
  - We have now: No action link: data/ia.yaml:434-442
  - Found:

#### www.iowacourts.state.ia.us (1 item)

- [ ] **IA, Iowa Courts Online docket search covers Supreme Court cases** (added 2026-12-05)
  - Open: <https://www.iowacourts.state.ia.us/ESAWebApp/SelectAction> [needs a session: start from the landing page /ESAWebApp/DefaultFrame]
  - Also: <https://www.iowacourts.state.ia.us/ESAWebApp/DefaultFrame>
  - Look for: Confirm the docket search covers Supreme Court (appellate) cases, so it can be the court's action link.
  - We have now: Not used: data/ia.yaml:437-442
  - Found:

#### www.legis.iowa.gov (1 item)

- [ ] **IA, Legislature: where roll-call votes are published; per-member or per-bill vote URL** (added 2026-12-04)
  - Open: <https://www.legis.iowa.gov/chambers/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find where House and Senate Journals publish roll-call votes and whether a per-member or per-bill vote URL exists.
  - We have now: nothing
  - Found:

### ID (1 item)

#### votertools.voteidaho.gov (1 item)

- [ ] **ID, SOS voter lookup tool loads** (added 2026-12-04)
  - Open: <https://votertools.voteidaho.gov/TEDElectionLink/VoterServices/voter-search/ovr-voter-search> [robots.txt closed to tools: a person can still open it]
  - Look for: That the voter search tool loads and works (the action link points to voteidaho.gov/voter-registration/ instead).
  - We have now: Action link https://voteidaho.gov/voter-registration/ (data/id.yaml:150-155)
  - Found:

### IL (1 item)

#### icc.illinois.gov (1 item)

- [ ] **IL, ICC commissioners page and consumer complaint page, for an appointed-office note** (added 2026-12-05)
  - Open: <https://icc.illinois.gov/about/commissioners> [robots.txt closed to tools: a person can still open it]
  - Look for: If wanted, note the commissioners' names, terms and appointment wording, and the consumer complaint page URL.
  - We have now: Appointment by the Governor with Senate consent, five-year terms, from a Governor's release (data/il.yaml:245-253); no names or complaint link
  - Found:

### IN (2 items)

#### iga.in.gov (1 item)

- [ ] **IN, Bill pages with roll calls and member pages (vote link pattern)** (added 2026-12-04)
  - Open: <https://iga.in.gov/legislative/2026/bills/senate/2/details> [only opens in a browser]
  - Look for: Find where a bill page shows roll calls and the member page URL pattern, for an outbound vote link.
  - We have now: nothing
  - Found:

#### indianaunclaimed.gov (1 item)

- [ ] **IN, Attorney General's unclaimed property search loads (action link)** (added 2026-12-04)
  - Open: <https://indianaunclaimed.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Confirm the unclaimed property search loads, as a possible "Find Unclaimed Money" action link for the Attorney General.
  - We have now: nothing (data/in.yaml:284-288: consumer complaint link used instead)
  - Found:

### KS (1 item)

#### www.kscourts.gov (1 item)

- [ ] **KS, Supreme Court action link: opinions page or appellate case search** (added 2026-12-05)
  - Open: <https://www.kscourts.gov/> [robots.txt closed to AI agents: a person can still open it]
  - Look for: That the opinions page or the appellate case search (search.kscourts.gov) loads, for the court's action link.
  - We have now: No action link (data/ks.yaml:416-420)
  - Found:

### KY (8 items)

#### appellatepublic.kycourts.net (1 item)

- [ ] **KY, Supreme Court case lookup (action link alternative)** (added 2026-12-05)
  - Open: <https://appellatepublic.kycourts.net/> [robots.txt closed to tools: a person can still open it]
  - Look for: That the appellate case lookup loads, as the court's action link.
  - We have now: No action link (data/ky.yaml:442-446)
  - Found:

#### governor.ky.gov (1 item)

- [ ] **KY, Governor's and Lt. Governor's contact form; Lt. Governor's duties in practice** (added 2026-12-04)
  - Open: <https://governor.ky.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://governor.ky.gov/about/lt-governor-jacqueline-coleman>
  - Look for: A contact form for the action link and what the Lieutenant Governor's page says she does.
  - We have now: No action link (data/ky.yaml:110-111, 141-143); Lt. Governor duties from Const. Sec. 72 (data/ky.yaml:132-134)
  - Found:

#### legislature.ky.gov (1 item)

- [ ] **KY, Legislators' member pages for the outbound link** (added 2026-12-04)
  - Open: <https://legislature.ky.gov/Legislators/senate> [robots.txt closed to tools: a person can still open it]
  - Also: <https://legislature.ky.gov/Legislators/house-of-representatives>
  - Look for: The member page URL pattern for senators and representatives.
  - We have now: nothing
  - Found:

#### treasury.ky.gov (1 item)

- [ ] **KY, Treasurer's unclaimed property search and own page** (added 2026-12-04)
  - Open: <https://treasury.ky.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The unclaimed property search page (action link) and the Treasurer's own page.
  - We have now: No action link (data/ky.yaml:243-245); duty text from KRS 41.020 and 393A (data/ky.yaml:236-241)
  - Found:

#### vrsws.sos.ky.gov (1 item)

- [ ] **KY, Voter registration lookup as the Secretary of State's action link** (added 2026-12-04)
  - Open: <https://vrsws.sos.ky.gov/vic/> [bot firewall: a person can still open it]
  - Look for: That the voter registration lookup loads, so it can replace the candidate-filings link as the Secretary of State's action.
  - We have now: Candidate filings page used instead (data/ky.yaml:180-186)
  - Found:

#### www.ag.ky.gov (1 item)

- [ ] **KY, Attorney General's consumer complaint page and office description** (added 2026-12-04)
  - Open: <https://www.ag.ky.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The consumer complaint page (action link) and the office's own description.
  - We have now: No action link (data/ky.yaml:199-200); duty text from KRS 15.020 (data/ky.yaml:188-191)
  - Found:

#### www.auditor.ky.gov (1 item)

- [ ] **KY, Auditor: fraud hotline or report search link and description** (added 2026-12-04)
  - Open: <https://www.auditor.ky.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: A fraud hotline or audit report search for the action link, and the office's own description.
  - We have now: No action link (data/ky.yaml:222); duty text from KRS 43.050 and 43.070 (data/ky.yaml:213-219)
  - Found:

#### www.sos.ky.gov (1 item)

- [ ] **KY, Secretary of State's own pages: biography, election pages, 2026 amendment page** (added 2026-12-04)
  - Open: <https://www.sos.ky.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Adams's biography, the office's election pages and its 2026 constitutional amendment page, as sources or links.
  - We have now: Office described from KRS (data/ky.yaml:159-163); Adams's row rests on the Executive Journal (data/ky.yaml:526-554)
  - Found:

### LA (3 items)

#### gov.louisiana.gov (1 item)

- [ ] **LA, Governor's executive orders (JML 24-01 and later) as text** (added 2026-12-04)
  - Open: <https://gov.louisiana.gov/assets/ExecutiveOrders/2024/JML-Executive-Order-01.pdf> [scanned PDF]
  - Look for: Read the executive orders' text; nothing waits on this.
  - We have now: nothing
  - Found:

#### www.lasc.org (1 item)

- [ ] **LA, Supreme Court opinions page shows opinions (action link)** (added 2026-12-05)
  - Open: <https://www.lasc.org/Opinions> [only opens in a browser (Blazor app)]
  - Look for: Confirm the page shows the court's opinions, to use as the action link.
  - We have now: No action link: data/la.yaml:590-592
  - Found:

#### www.ltgov.la.gov (1 item)

- [ ] **LA, Lieutenant Governor contact page (action link)** (added 2026-12-05)
  - Open: <https://www.ltgov.la.gov/lt-governor/contact/> [robots.txt closes it to AI agents: a person can still open it]
  - Also: <https://www.crt.state.la.us/>, <https://www.crt.louisiana.gov/>
  - Look for: Confirm a contact page for the Lieutenant Governor's office loads, to use as the action link.
  - We have now: No action link: data/la.yaml:187-190
  - Found:

### MA (2 items)

#### malegislature.gov (1 item)

- [ ] **MA, Senate roll-call PDF address pattern** (added 2026-12-04)
  - Open: <https://malegislature.gov/Journal/Senate> [slow site]
  - Look for: The address pattern of Senate roll-call PDFs (the House one is /RollCall/<session>/HouseRollCall<N>.pdf).
  - We have now: nothing
  - Found:

#### www.sec.state.ma.us (1 item)

- [ ] **MA, Secretary's voter tools load (registration status, polling place)** (added 2026-12-04)
  - Open: <https://www.sec.state.ma.us/VoterRegistrationSearch/MyVoterRegStatus.aspx> [bot protection: a person can still open it]
  - Look for: That the registration status and polling place tools load, so they could replace the mass.gov Voting page as the action link.
  - We have now: Action link is mass.gov's Voting page instead (data/ma.yaml:244-249)
  - Found:

### MD (1 item)

#### casesearch.courts.state.md.us (1 item)

- [ ] **MD, Maryland Judiciary Case Search loads (second court action link)** (added 2026-12-05)
  - Open: <https://casesearch.courts.state.md.us/> [robots.txt closed to tools: a person can still open it]
  - Look for: That Case Search loads, to use as a court action link.
  - We have now: No action link (data/md.yaml:404-406)
  - Found:

### ME (1 item)

#### www.maine.gov (1 item)

- [ ] **ME, Governor's contact page and office description** (added 2026-12-04)
  - Open: <https://www.maine.gov/governor/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Look for: A contact page for an action link and the office's own description. The 2027-01-06 inauguration date is already computed from the constitution; an announcement would only confirm it.
  - We have now: Term start 2027-01-06 computed from Art. V, Part First, Sec. 2 (data/me.yaml:64-71); no action link (data/me.yaml:168-169)
  - Found:

### MI (3 items)

#### www.michigan.gov (2 items)

- [ ] **MI, Governor: resident action link and office description** (added 2026-12-04)
  - Open: <https://www.michigan.gov/whitmer> [robots.txt closed to tools: a person can still open it]
  - Look for: A contact-the-Governor page to use as the action link, and the office's own description of its duties.
  - We have now: No action link (data/mi.yaml:118-119); description from the Michigan Manual (data/mi.yaml:100-101)
  - Found:

- [ ] **MI, Lieutenant Governor: resident action link and office description** (added 2026-12-04)
  - Open: <https://www.michigan.gov/ltgov> [robots.txt closed to tools: a person can still open it]
  - Look for: A contact page for the Lieutenant Governor to use as the action link, and the office's own description.
  - We have now: No action link (data/mi.yaml:154); description from the constitution and Manual (data/mi.yaml:135-138)
  - Found:

#### mvic.sos.state.mi.us (1 item)

- [ ] **MI, Secretary of State: resident action link (voter lookup or online services)** (added 2026-12-04)
  - Open: <https://mvic.sos.state.mi.us/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.expresssos.com/>
  - Look for: That the voter registration lookup or the driver and vehicle online services page loads, to use as the action link.
  - We have now: No action link (data/mi.yaml:190-192)
  - Found:

### MN (4 items)

#### macsnc.courts.state.mn.us (1 item)

- [ ] **MN, Supreme Court action link: opinions page or appellate case search** (added 2026-12-05)
  - Open: <https://macsnc.courts.state.mn.us/ctrack/publicLogin.jsp> [only opens in a browser]
  - Also: <https://mn.gov/law-library/search/index.jsp?v:sources=mn-law-library-opinions>
  - Look for: Confirm the appellate case search or the opinions search loads, for the Supreme Court's action link.
  - We have now: nothing (data/mn.yaml:460-464: no action link)
  - Found:

#### www.mncourts.gov (1 item)

- [ ] **MN, Courts' pages: Canvassing Board judges and Supreme Court facts (nothing waits)** (added 2026-12-04)
  - Open: <https://www.mncourts.gov/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://mncourts.gov/>
  - Look for: Nothing waits on this; if opened, note the State Canvassing Board judges and any Supreme Court facts for pass 2.
  - We have now: nothing
  - Found:

#### www.mnsenate.gov (1 item)

- [ ] **MN, Senate's own member and District Winners pages (nothing waits)** (added 2026-12-04)
  - Open: <https://www.mnsenate.gov/> [only opens in a browser]
  - Look for: Nothing waits on this; Open States supplies senators. If opened, note the member list and District Winners pages.
  - We have now: Senators from Open States (data/mn.yaml:308-309)
  - Found:

#### www.sos.mn.gov (1 item)

- [ ] **MN, Secretary of State's own office description and registration-check page** (added 2026-12-04)
  - Open: <https://www.sos.mn.gov/about-the-office/about-the-office/about-steve-simon/> [bot CAPTCHA to tools: a person in a browser can open it]
  - Look for: Get the office's own description of its duties and confirm the "Check your registration" page links the lookup; Simon's first day is already covered by the LRL.
  - We have now: Simon's first day "2015 January 5" from the LRL (data/mn.yaml:198); duties from statutes (data/mn.yaml:183-192); lookup action loaded directly (data/mn.yaml:220-223)
  - Found:

### MO (2 items)

#### house.mo.gov (1 item)

- [ ] **MO, House member pages: roll-call votes and where House journals are listed** (added 2026-12-04)
  - Open: <https://house.mo.gov/MemberDetails.aspx?district=030&year=2026&code=r> [robots.txt closes query URLs to tools: a person can still open it]
  - Look for: See whether member pages carry roll-call votes (pattern MemberDetails.aspx?district=NNN&year=yyyy&code=R) and where House journals are listed.
  - We have now: nothing
  - Found:

#### www.sos.mo.gov (1 item)

- [ ] **MO, Secretary of State: office's own duties text and voter registration action link** (added 2026-12-04)
  - Open: <https://www.sos.mo.gov/> [Cloudflare challenge on robots.txt: a person can still open it]
  - Also: <https://www.sos.mo.gov/elections/goVoteMissouri/register.aspx>
  - Look for: Find the office's own description of its duties and confirm the voter registration page loads. Hoskins's name and first day (2025-01-13) are already settled by the Senate Journal (data/mo.yaml:479-491).
  - We have now: Duties from the constitution only: data/mo.yaml:153-160; no action link: data/mo.yaml:169-172
  - Found:

### MS (2 items)

#### portal.ago.ms.gov (1 item)

- [ ] **MS, AG consumer complaint form (action link)** (added 2026-12-04)
  - Open: <https://portal.ago.ms.gov/public/?q=node/403> [robots.txt failed (HTTP 520): a person can still open it]
  - Look for: That the complaint form loads, to link it directly instead of the division page.
  - We have now: Action link to the Consumer Protection Division page (data/ms.yaml:262-267)
  - Found:

#### www.ms.gov (1 item)

- [ ] **MS, State portal directory (possible list of elected officials)** (added 2026-12-05)
  - Open: <https://www.ms.gov/> [home page refused (HTTP 403): try in a browser]
  - Look for: Any list of elected officials, as a cross-check only.
  - We have now: Holders already sourced elsewhere; nothing waits on this
  - Found:

### NC (1 item)

#### www.sosnc.gov (1 item)

- [ ] **NC, Secretary of State business search (and charities search) loads, as action link** (added 2026-12-04)
  - Open: <https://www.sosnc.gov/online_services/search/by_title/search_Business_Registration> [Cloudflare challenge: a person can still open it]
  - Look for: Confirm the business registration search loads and works, and note the charities search URL beside it.
  - We have now: No action link (data/nc.yaml:216-219)
  - Found:

### ND (2 items)

#### results.sos.nd.gov (1 item)

- [ ] **ND, 2016 and 2018 Supreme Court vote totals (Tufte, McEvers): backup only** (added 2026-12-06)
  - Open: <https://results.sos.nd.gov/ResultsSW.aspx?text=All&type=SW&map=CTY&eid=bdXDzl1YpEQ.> [redirects to an error page: retry in a browser]
  - Also: <https://results.sos.nd.gov/ResultsSW.aspx?text=All&type=SW&map=CTY&eid=NT3DecKycoM.>
  - Look for: Backup only: read the official 2018 (McEvers) and 2016 (Tufte, McEvers) Supreme Court totals.
  - We have now: Election years from the Blue Book and court bios (data/nd.yaml:1098-1103, :1124-1126); no totals
  - Found:

#### www.ndcourts.gov (1 item)

- [ ] **ND, Supreme Court opinions list loads (action link)** (added 2026-12-06)
  - Open: <https://www.ndcourts.gov/supreme-court/opinions> [bot challenge: only opens in a browser]
  - Look for: Confirm the opinions list loads, for an action link.
  - We have now: No action link (data/nd.yaml:686-689)
  - Found:

### NH (3 items)

#### www.courts.nh.gov (1 item)

- [ ] **NH, How the current Chief Justice was chosen** (added 2026-12-05)
  - Open: <https://www.courts.nh.gov/> [robots.txt closed to tools (Akamai): a person can still open it]
  - Look for: Whether the Chief Justice took the post by RSA 490:1 seniority rotation or a Governor and Council appointment (context only).
  - We have now: nothing (court left out as appointed, data/nh.yaml:80-88)
  - Found:

#### www.puc.nh.gov (1 item)

- [ ] **NH, Public Utilities Commission pages: commissioners, complaint page** (added 2026-12-05)
  - Open: <https://www.puc.nh.gov/> [robots.txt closed to tools (Akamai): a person can still open it]
  - Look for: Commissioners and the complaint page (context only; the PUC is appointed and out of the data).
  - We have now: Left out as appointed, RSA 363:3 (data/nh.yaml:89-92)
  - Found:

#### www.treasury.nh.gov (1 item)

- [ ] **NH, Treasurer and AG pages (appointed holders; out of scope)** (added 2026-12-04)
  - Open: <https://www.treasury.nh.gov/> [robots.txt closed to tools (Akamai): a person can still open it]
  - Also: <https://www.doj.nh.gov/>
  - Look for: Who holds each office now, for the comments only.
  - We have now: Both left out; Treasurer Mezzapelle elected for 2025-2026 per House Journal, AG appointed per RSA 21-M:3 (data/nh.yaml:61-75)
  - Found:

### NJ (4 items)

#### voter.svrs.nj.gov (1 item)

- [ ] **NJ, Voter registration check and polling place search as the Lt. Governor/SOS action link** (added 2026-12-04)
  - Open: <https://voter.svrs.nj.gov/registration-check> [bot protection (Incapsula): a person can still open it]
  - Also: <https://voter.svrs.nj.gov/polling-place-search>
  - Look for: That the registration check and polling place search load in a browser.
  - We have now: No Lt. Governor action link, by decision (data/nj.yaml:173-177)
  - Found:

#### www-njlib.nj.gov (1 item)

- [ ] **NJ, Governor's Contact Us form as the action link** (added 2026-12-04)
  - Open: <https://www-njlib.nj.gov/GOV_TRANS_APPLICANTS/BTCustomServlet> [bot protection (Incapsula): a person can still open it]
  - Look for: That the Governor's Contact Us form loads, to replace the press-list link.
  - We have now: Press list link used instead (data/nj.yaml:136-144)
  - Found:

#### www.njcourts.gov (1 item)

- [ ] **NJ, Supreme Court's own page: justices, appointment dates, opinions link (context only)** (added 2026-12-05)
  - Open: <https://www.njcourts.gov/courts/supreme> [bot protection (Incapsula): a person can still open it]
  - Look for: The sitting justices, their appointment and reappointment dates, and an opinions or case-lookup link, for context only.
  - We have now: Court left out as appointed (data/nj.yaml:102-107)
  - Found:

#### wwwdnet-dos.nj.gov (1 item)

- [ ] **NJ, Governor's Boards and Commissions directory (alternative action link)** (added 2026-12-04)
  - Open: <https://wwwdnet-dos.nj.gov/GOV_APPT/Directory> [bot protection (Incapsula): a person can still open it]
  - Look for: That the Boards and Commissions directory loads, as a possible Governor action link.
  - We have now: Press list link used (data/nj.yaml:136-144)
  - Found:

### NM (2 items)

#### caselookup.nmcourts.gov (1 item)

- [ ] **NM, Supreme Court second action link: statewide case lookup loads and is public** (added 2026-12-06)
  - Open: <https://caselookup.nmcourts.gov/caselookup/> [robots.txt unreachable: a person can still open it]
  - Look for: Confirm the statewide case lookup loads past its disclaimer and is public; note its heading.
  - We have now: Action link is the opinions page (data/nm.yaml:466-468)
  - Found:

#### nmosa.caseiq.app (1 item)

- [ ] **NM, State Auditor: "Report Fraud" portal loads, as an alternative action link** (added 2026-12-04)
  - Open: <https://nmosa.caseiq.app/portal> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.osa.nm.gov/>
  - Look for: Confirm the Report Fraud portal loads publicly and note its heading.
  - We have now: Action link is the audit report search (data/nm.yaml:218-219, 236-239)
  - Found:

### NV (3 items)

#### caseinfo.nvsupremecourt.us (1 item)

- [ ] **NV, One Supreme Court action link (opinions or case lookup) that loads** (added 2026-12-05)
  - Open: <https://caseinfo.nvsupremecourt.us/> [host did not answer: try in a browser]
  - Also: <https://nvcourts.gov/>
  - Look for: Confirm an opinions page or case lookup loads, for an action link.
  - We have now: No action link (data/nv.yaml:486-488)
  - Found:

#### hal.nv.gov (1 item)

- [ ] **NV, Controller's Report Fraud form as an alternative action link** (added 2026-12-04)
  - Open: <https://hal.nv.gov/> [bot challenge: only opens in a browser]
  - Look for: Confirm the Controller's Report Fraud form loads.
  - We have now: Controller action is the debt payment portal (data/nv.yaml:280-285)
  - Found:

#### www.puc.nv.gov (1 item)

- [ ] **NV, Optional: Public Utilities Commission's own description** (added 2026-12-05)
  - Open: <https://www.puc.nv.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Optional: copy the Commission's own description; the appointment is already settled by NRS 703.030.
  - We have now: Left out as appointed, from NRS 703.030 (data/nv.yaml:411-415)
  - Found:

### NY (1 item)

#### www.nycourts.gov (1 item)

- [ ] **NY, Court of Appeals pages: sitting judges, appointment dates, opinions link (context)** (added 2026-12-06)
  - Open: <https://www.nycourts.gov/> [bot challenge: only opens in a browser]
  - Also: <https://nycourts.gov/>
  - Look for: Context only: list the sitting judges and appointment dates and an opinions or case-lookup link under /ctapps/.
  - We have now: Court left out as appointed, from Art. VI, Sec. 2 (data/ny.yaml:111-117)
  - Found:

### OH (1 item)

#### tos.ohio.gov (1 item)

- [ ] **OH, Treasurer action link: Ohio Homebuyer Plus page** (added 2026-12-05)
  - Open: <https://tos.ohio.gov/homebuyerplus/> [robots.txt closed to tools: a person can still open it]
  - Look for: That the Ohio Homebuyer Plus page loads and tells residents how to open an account.
  - We have now: No action link; hand check noted (data/oh.yaml:316-320)
  - Found:

### OK (3 items)

#### filings.okelections.gov (1 item)

- [ ] **OK, Candidate filing search (not needed: Candidate List Book has the data)** (added 2026-12-04)
  - Open: <https://filings.okelections.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Nothing needed; the 2026 Candidate List Book already covers filings.
  - We have now: Candidate List Book PDF (data/ok.yaml:17-21)
  - Found:

#### okvoterportal.okelections.us (1 item)

- [ ] **OK, OK Voter Portal as a voter registration lookup action** (added 2026-12-04)
  - Open: <https://okvoterportal.okelections.us/> [robots.txt closed to tools: a person can still open it]
  - Look for: Confirm the OK Voter Portal loads and offers a registration lookup.
  - We have now: Election Board's /elections/ovp.html info page used instead (per the row)
  - Found:

#### www.oklegislature.gov (1 item)

- [ ] **OK, Legislature site: member vote records, URL pattern, Senate journal, member lists** (added 2026-12-04)
  - Open: <https://www.oklegislature.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Find the per-member vote record URL pattern, the Senate journal, the constitution page (/ok_constitution.aspx) and member lists.
  - We have now: nothing
  - Found:

### OR (1 item)

#### justice.oregon.gov (1 item)

- [ ] **OR, DOJ consumer complaint form as the Attorney General's action link** (added 2026-12-04)
  - Open: <https://justice.oregon.gov/consumercomplaints/> [robots.txt closed to tools: a person can still open it]
  - Look for: That the consumer complaint form loads, as an alternative to the consumer-protection page.
  - We have now: Consumer-protection page used as the action (data/or.yaml:260-264)
  - Found:

### RI (4 items)

#### ripuc.ri.gov (1 item)

- [ ] **RI, Context only: Public Utilities Commission members and complaint page** (added 2026-12-06)
  - Open: <https://ripuc.ri.gov/> [bot challenge: a person can still open it]
  - Look for: Current commissioners and the complaint page (appointed body, not in the data).
  - We have now: Only the appointment statute (data/ri.yaml:114-117)
  - Found:

#### status.rilegislature.gov (1 item)

- [ ] **RI, Bill status pages (not needed for pass 1)** (added 2026-12-04)
  - Open: <https://status.rilegislature.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Bill status page address pattern, if ever needed.
  - We have now: nothing
  - Found:

#### vote.sos.ri.gov (1 item)

- [ ] **RI, Voter registration lookup loads (Secretary of State action link)** (added 2026-12-04)
  - Open: <https://vote.sos.ri.gov/> [bot challenge: a person can still open it]
  - Look for: That the voter registration lookup loads, to use as the Secretary of State's action link.
  - We have now: Action link is the business search instead (data/ri.yaml:195-202)
  - Found:

#### www.courts.ri.gov (1 item)

- [ ] **RI, Context only: Supreme Court roster; Goldberg's departure and Luis Matos's swearing-in** (added 2026-12-06)
  - Open: <https://www.courts.ri.gov/Lists/Justice/AllItems.aspx> [robots.txt closed to tools: a person can still open it]
  - Look for: Today's justices, the day Justice Goldberg left and the day Justice Luis M. Matos was sworn in (appointed court, not in the data).
  - We have now: Only the appointment rule (data/ri.yaml:103-113)
  - Found:

### SC (2 items)

#### www.sccourts.org (1 item)

- [ ] **SC, Context only: Supreme Court justices, description and opinions page** (added 2026-12-06)
  - Open: <https://www.sccourts.org/> [robots.txt closed to tools: a person can still open it]
  - Look for: The five current justices, the court's description and its opinions page (legislature-elected, not in the data).
  - We have now: Only the selection rule (data/sc.yaml:100-103)
  - Found:

#### www.scstatehouse.gov (1 item)

- [ ] **SC, Roll-call vote URL pattern for a member or bill** (added 2026-12-04)
  - Open: <https://www.scstatehouse.gov/votehistory.php> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.scstatehouse.gov/pdfvotehistory.php>
  - Look for: The address pattern of a member's or a bill's roll-call votes.
  - We have now: nothing
  - Found:

### TN (1 item)

#### govotetn.com (1 item)

- [ ] **TN, Voter registration lookup (Secretary of State / Division of Elections action link)** (added 2026-12-04)
  - Open: <https://govotetn.com/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://elections.tn.gov/>
  - Look for: Confirm a public voter registration lookup loads and note its URL and heading.
  - We have now: nothing
  - Found:

### TX (1 item)

#### www.texasattorneygeneral.gov (1 item)

- [ ] **TX, Attorney General: official site and consumer complaint link** (added 2026-12-03)
  - Open: <https://www.texasattorneygeneral.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: The Attorney General's official home page URL to cite, and the consumer complaint page (its URL and that the form loads). Elected and four-year term are already covered.
  - We have now: Elected and 4-year term from the candidate guide (data/tx.yaml:12-14) and Const. Art. IV, Sec. 23 on tcss (data/tx.yaml:320-323); no AG site in sources and no action link (data/tx.yaml:50-62)
  - Found:

### UT (1 item)

#### www.utcourts.gov (1 item)

- [ ] **UT, Supreme Court action link: opinions page or appellate case search** (added 2026-12-06)
  - Open: <https://www.utcourts.gov/> [refuses tools: a person can still open it]
  - Also: <https://legacy.utcourts.gov/opinions/supopin/>
  - Look for: That the opinions page (or appellate case search) loads, to use as the court's action link.
  - We have now: No action link (data/ut.yaml:482-485)
  - Found:

### VA (1 item)

#### lis.virginia.gov (1 item)

- [ ] **VA, Per-member vote page pattern (Senate id format)** (added 2026-12-04)
  - Open: <https://lis.virginia.gov/vote-search/20261/H0173> [only opens in a browser]
  - Look for: In a browser, how a member's votes are addressed, and whether Senate members use an 'S' id.
  - We have now: nothing
  - Found:

### VT (5 items)

#### ago.vermont.gov (1 item)

- [ ] **VT, Attorney General: office page and consumer complaint link** (added 2026-12-04)
  - Open: <https://ago.vermont.gov/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Look for: The office page and a consumer complaint page for an action link.
  - We have now: No action link (data/vt.yaml:316-317)
  - Found:

#### auditor.vermont.gov (1 item)

- [ ] **VT, Auditor: office page, report-a-concern link, Hoffer's and Ashe's names** (added 2026-12-04)
  - Open: <https://auditor.vermont.gov/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Look for: The office page, a fraud/waste hotline or report-a-concern link, and how the office writes Hoffer's and Ashe's names.
  - We have now: No action link (data/vt.yaml:291-292); names from canvasses: 'Doug Hoffer' (data/vt.yaml:559), Tim Ashe (data/vt.yaml:124-128)
  - Found:

#### puc.vermont.gov (1 item)

- [ ] **VT, Public Utility Commission: commissioners and description (context only)** (added 2026-12-06)
  - Open: <https://puc.vermont.gov/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Look for: Current commissioners and the commission's own description; nothing waits on this.
  - We have now: Left out as appointed, 30 V.S.A. Sec. 3(c) (data/vt.yaml:164-166)
  - Found:

#### www.vermont.gov (1 item)

- [ ] **VT, Who appoints the insurance, labor and agriculture heads** (added 2026-12-04)
  - Open: <https://www.vermont.gov/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Also: <https://dfr.vermont.gov/>
  - Look for: The agency directory's statement of who appoints each head (context only).
  - We have now: Not elected: 17 V.S.A. § 2103(33)(A) lists every elected State office (data/vt.yaml:136-151); Agriculture Secretary is a cabinet member (data/vt.yaml:146-149)
  - Found:

#### www.vermonttreasurer.gov (1 item)

- [ ] **VT, Treasurer: office page and unclaimed property search** (added 2026-12-04)
  - Open: <https://www.vermonttreasurer.gov/> [robots.txt closed to tools (CloudFront): a person can still open it]
  - Look for: The office page and the unclaimed property search (action link and how it reaches residents).
  - We have now: No action link (data/vt.yaml:232-233)
  - Found:

### WA (2 items)

#### app.leg.wa.gov (1 item)

- [ ] **WA, Legislature: roll-call vote URL pattern and member page pattern** (added 2026-12-04)
  - Open: <https://app.leg.wa.gov/billsummary/> [robots.txt closed to tools: a person can still open it]
  - Look for: The URL pattern for a bill's roll-call votes (expected app.leg.wa.gov/billsummary?BillNumber=<n>&Year=<yyyy>), any per-member voting record, and a member page pattern.
  - We have now: nothing
  - Found:

#### reportcard.ospi.k12.wa.us (1 item)

- [ ] **WA, OSPI School Report Card as the Superintendent's action link** (added 2026-12-04)
  - Open: <https://reportcard.ospi.k12.wa.us/> [robots.txt closed to tools: a person can still open it]
  - Look for: That the School Report Card loads, as an optional resident action link. Nothing depends on it.
  - We have now: Ask OSPI link used (data/wa.yaml:336-340)
  - Found:

### WI (2 items)

#### county.milwaukee.gov (1 item)

- [ ] **WI, Milwaukee County official canvass as a second county source (nothing needed now)** (added 2026-12-04)
  - Open: <https://county.milwaukee.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Nothing needed now; if opened, find the county's 2026 official canvass for party labels.
  - We have now: Dane County canvass used for party labels (data/wi.yaml:19-25, 66-68)
  - Found:

#### myvote.wi.gov (1 item)

- [ ] **WI, MyVote voter registration lookup (Elections Commission; not an office)** (added 2026-12-04)
  - Open: <https://myvote.wi.gov/en-us/My-Voter-Info> [bot challenge to tools: a person in a browser can open it]
  - Look for: Confirm the MyVote voter info page loads, as a resident action link.
  - We have now: nothing
  - Found:

### WV (4 items)

#### apps.sos.wv.gov (1 item)

- [ ] **WV, Division numbers for Bunn and Trump (2024) and Wooton (2020): nothing depends on it** (added 2026-12-06)
  - Open: <https://apps.sos.wv.gov/elections/candidate-search/> [form postback failed: try in a browser]
  - Look for: Nothing depends on it: the division numbers each ran under.
  - We have now: No seat labels; divisions treated as per-election ballot numbers (data/wv.yaml:411-417)
  - Found:

#### cfrs.wvsos.gov (1 item)

- [ ] **WV, SOS campaign finance and pre-candidate listing (nothing depends on it)** (added 2026-12-04)
  - Open: <https://cfrs.wvsos.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: Nothing depends on it; glance at the campaign finance and pre-candidate listing only if useful.
  - We have now: nothing
  - Found:

#### results.enr.clarityelections.com (1 item)

- [ ] **WV, 2026-05-12 Supreme Court vote counts, Divisions 1 and 2, all candidates** (added 2026-12-06)
  - Open: <https://results.enr.clarityelections.com/WV/126209/web.345435/#/summary> [robots.txt closed to tools: a person can still open it]
  - Also: <https://sos.wv.gov/elections/election-data/historical-election-results-and-turnout>
  - Look for: Read the statewide counts and all candidates for Division 1 (Kirkpatrick) and Division 2 (Flanigan).
  - We have now: Winners and certification sourced from the court and SOS; counts missing (data/wv.yaml:685-698, :718-723)
  - Found:

#### www.psc.state.wv.us (1 item)

- [ ] **WV, PSC pages (nothing depends on it; PSC is appointed)** (added 2026-12-06)
  - Open: <https://www.psc.state.wv.us/> [robots.txt closed to tools: a person can still open it]
  - Look for: Nothing depends on it; glance at the PSC's own pages only if useful.
  - We have now: Left out as appointed, from § 24-1-3 (data/wv.yaml:370-378)
  - Found:

### WY (3 items)

#### courts.state.wy.us (1 item)

- [ ] **WY, Supreme Court address on the old courts.state.wy.us site** (added 2026-12-06)
  - Open: <https://courts.state.wy.us/> [robots.txt closed to tools: a person can still open it]
  - Also: <https://www.courts.state.wy.us/>
  - Look for: The court's address as the State Directory gives it.
  - We have now: nothing
  - Found:

#### www.wyocourts.gov (1 item)

- [ ] **WY, Supreme Court action link: opinions page or case search** (added 2026-12-06)
  - Open: <https://www.wyocourts.gov/> [robots.txt closed to tools: a person can still open it]
  - Look for: That the court's opinions page or case search loads, for the action link.
  - We have now: No action link (data/wy.yaml:396-398)
  - Found:

#### wyoleg.gov (1 item)

- [ ] **WY, Legislature: roll-call vote link pattern on bill pages** (added 2026-12-04)
  - Open: <https://wyoleg.gov/Legislation/2025/HB0001> [only opens in a browser]
  - Look for: Whether the bill page's Votes tab shows roll calls, confirming the pattern https://wyoleg.gov/Legislation/<year>/<billNumber>.
  - We have now: nothing
  - Found:

## Settled from the data

These 31 rows ask for facts that `data/` already states from another official source. Each line gives the file and line and the source quoted there.

- **AK, Regulatory Commission of Alaska commissioners are appointed** (added 2026-12-05): data/ak.yaml:123; https://ltgov.alaska.gov/information/alaskas-constitution/; "its members shall be appointed by the governor"
- **CO, Constitution text on the legislature's designated host** (added 2026-12-04): data/co.yaml:6; https://olls.info/crs/crs2026-title-00.pdf; "the constitution at https://olls.info/crs/crs2026-title-00.pdf"
- **CO, Election-night results (not needed)** (added 2026-12-04): data/co.yaml:345; https://www.coloradosos.gov/pubs/elections/Results/2026/2026GeneralStateAbstractofResultsCast.pdf; "certify that the county abstracts of votes cast"
- **CO, SOS "Find my registration" page loads (not used)** (added 2026-12-04): data/co.yaml:141; https://www.coloradosos.gov/voter/pages/pub/home.xhtml; "Find my registration"
- **CO, State Archives as a source for first-took-office dates (not needed)** (added 2026-12-04): data/co.yaml:354; https://www.coloradosos.gov/pubs/elections/Results/Abstract/2018/directory/governor.html; "Jared Polis | DEM | Boulder | State | 2019-2023"
- **CO, PUC: own description and commissioner list (appointed, not needed)** (added 2026-12-05): data/co.yaml:249; https://olls.info/crs/crs2026-title-40.pdf; "three members appointed by the governor"
- **CO, OJPE list of justices up for retention in 2026 (not needed)** (added 2026-12-05): data/co.yaml:672; https://www.coloradosos.gov/pubs/elections/Results/2026/2026GeneralStateAbstractofResultsCast.pdf; "Justice William W. Hood, III of the Colorado Supreme Court Yes"
- **ID, Bare Controller host sco.idaho.gov (nothing waits)** (added 2026-12-04): data/id.yaml:160; https://www.sco.idaho.gov/LivePages/duties-of-the-state-controller.aspx; "The Controller is the chief fiscal officer"
- **ID, courts.idaho.gov (nothing waits; isc.idaho.gov served)** (added 2026-12-05): data/id.yaml:399; https://isc.idaho.gov/cases-opinions/isc-opinions; "Idaho Supreme Court cited opinions are made available online"
- **IL, Every elected office's term length, partisan ballot and retention rules** (added 2026-12-03): data/il.yaml:15; https://lrb.ilga.gov/Commission/lrb/con5.htm; "shall hold office for four years" (also il.yaml:167, https://www.illinoiscourts.gov/courts/supreme-court/, "elected in partisan elections for 10 years and may be retained")
- **LA, Official 2023 results with party labels for the seven executives** (added 2026-12-04): data/la.yaml:14; https://voterportal.sos.la.gov/Registration/Index/ElectedOfficials?uid=17; "each with 'Party Republican' and 'Expiration Date 01/10/2028'"
- **LA, Supreme Court's own district map page** (added 2026-12-05): data/la.yaml:583; https://redist.legis.la.gov/2024_Files/2024LASSCAct7; "Official map source: the Legislature's page 'LA Supreme Court (SB255)'"
- **MS, Candidate qualifying list (official party labels)** (added 2026-12-04): data/ms.yaml:57-63; https://www.desotocountyms.gov/Archive.aspx?ADID=442; "R Tate Reeves", "D Brandon Presley"
- **MS, Campaign finance filings (another party source)** (added 2026-12-04): data/ms.yaml:57-63; https://www.desotocountyms.gov/Archive.aspx?ADID=442; "R Tate Reeves", "D Brandon Presley"
- **MS, SOS chart of majority and plurality vote rules per office** (added 2026-12-05): data/ms.yaml:46-49; https://billstatus.ls.state.ms.us/documents/2024/html/SB/2100-2199/SB2144SG.htm; "If no candidate receives a majority number of votes cast"
- **MS, Harrison County canvass (District 2 backup for 2026 judicial races)** (added 2026-12-05): data/ms.yaml:684-688; https://www.co.jackson.ms.us/ArchiveCenter/ViewFile/Item/280; "list no Supreme Court race"
- **MS, Hinds and Lamar County results (backups for Districts 1 and 2)** (added 2026-12-05): data/ms.yaml:680-683; https://www.sos.ms.gov/news/2026-election-qualifying-period-begins; "Court of Appeals, Chancery Court Judge, Circuit Court Judge, County Court Judge, and Mississippi Levee Commission"
- **MS, 2026 statewide results, only to show no Supreme Court race** (added 2026-12-05): data/ms.yaml:680-688; https://www.desotocountyms.gov/DocumentCenter/View/11904/Election-Summary-Official; "list no Supreme Court race"
- **MT, State map service: a ready PSC district layer** (added 2026-12-05): data/mt.yaml:476; https://ftpgeoinfo.msl.mt.gov/Data/Spatial/MSDI/AdministrativeBoundaries/MontanaLegislativeDistricts_shp.zip; "The five PSC districts are the House polygons dissolved by the lists above"
- **NH, Supreme Court (pass 2): whether it is elected** (added 2026-12-04): data/nh.yaml:80-81; https://gc.nh.gov/rsa/html/LI/490/490-mrg.htm; "5 justices appointed and commissioned"
- **NY, Party certifications of the 2026 statewide nominees** (added 2026-12-04): data/ny.yaml:150; https://www.vote.nyc/sites/default/files/pdf/election_results/2026/20261103General%20Election/00000500000Citywide%20Governor%20Lieutenant%20Governor%20Citywide%20Recap.csv; "Kathy C. Hochul / Adrienne E. Adams (Democratic)"
- **OH, PUCO: appointed by the Governor (commissioner list optional)** (added 2026-12-06): data/oh.yaml:387; https://www.lsc.ohio.gov/publications/boards-and-commissions/public-utilities-commission-of-ohio; "Appointment Authority Governor"
- **OK, Constitution Art. 7B retention rules (second copy, Senate PDF)** (added 2026-12-06): data/ok.yaml:1079; https://oklahoma.gov/content/dam/ok/en/elections/terms-of-office/2024-terms-of-office.pdf; "will have served 12 months on or before the next general election"
- **PA, Pa. Bulletin notices of the 2025 judicial retention certification** (added 2026-12-06): data/pa.yaml:580; https://www.pa.gov/agencies/dos/newsroom/secretary-certifies-2025-election-results; "certified the results of Pennsylvania's 2025 municipal election today"
- **TX, Comptroller: official page describing what the office does** (added 2026-12-03): data/tx.yaml:75; https://tcss.legis.texas.gov/resources/GV/htm/GV.403.htm; "sole accounting officer of the state"
- **UT, State Auditor bio and about pages (WP REST endpoint refused)** (added 2026-12-04): data/ut.yaml:548; https://auditor.utah.gov/about-us/meet-auditor-tina-cannon/; "sworn into office on January 6, 2025"
- **VA, Results CSV directory (nothing depends on it)** (added 2026-12-04): data/va.yaml:24-28; https://enr.elections.virginia.gov/results/public/virginia/2025-November-General; "isOfficialResults: true"
- **VA, Governor Spanberger's start date (inauguration release)** (added 2026-12-04): data/va.yaml:338, 352; https://www.governor.virginia.gov/media/governorvirginiagov/governor-of-virginia/pdf/eo/EXECUTIVE-ORDER-ONE_1.17.pdf; "this 17th day of January 2026"
- **WA, Re-confirm the 2026 Supreme Court canvass lines (pp. 7-8)** (added 2026-12-06): data/wa.yaml:822; https://results.votewa.gov/results/public/api/elections/washington/20261103/data; "isOfficialResults": true
- **WI, Attorney General site on the bare wisdoj.gov host (nothing needed)** (added 2026-12-04): data/wi.yaml:229; https://www.wisdoj.gov/Pages/home.aspx; "Use www.wisdoj.gov"
- **WY, State Directory's Supreme Court page shows a stale roster (note for its maintainer)** (added 2026-12-06): data/wy.yaml:628-633; https://wyoleg.gov/2026/HouseJournal.pdf; "The Honorable Bridget Hill, Justice"

Moved to "Settled another way" in manual-checks.md on 2026-12-07 (Joe approved).

## Settled in the second pass

These 10 rows were settled on 2026-12-07 without a person: by Open States' current data (openstates/people, shallow clone of commit dc7154a, 2026-12-04) where the state file takes that office from Open States, or by the same fact on an official page that tools may read. Each line gives how, the evidence, and the data file it touches.

- **FL, Jay Collins's start as Lieutenant Governor (2025-08-12), EO 25-209** (added 2026-12-04): Open States. data/fl/executive/Jay-Collins-34dac893-eae3-495e-9237-9689a1114895.yml: role lt_governor, start_date 2025-08-12, end_date 2027-01-05; his upper District 14 role has end_date 2025-08-12 (openstates/people at commit dc7154a (2026-12-04)). data/fl.yaml takes the Lieutenant Governor from Open States, so the date already reaches the data; no change needed.
- **MN, House District 21A: who holds the seat, or since when vacant** (added 2026-12-04): readable copy. https://www.house.mn.gov/members/, read 2026-12-07: under 'House Member Information 2025 - 2026' the list has "Joe Schomacker (21A, R)"; its Members-Elect tab has "Krist Wollum (21A, R)". The seat is not vacant. Open States ended Schomacker's role 2026-06-21 (data/mn/retired/Joe-Schomacker-f08531c2-0974-4606-ab08-f5453ff76edd.yml) with no successor. Data: data/mn.yaml:340-342 needs Schomacker shown in 21A until the 2027-01-04 term change.
- **ND, Members of both chambers seated 2026-12-01 (Open States still lists 2024-2026)** (added 2026-12-04): readable copy. https://ndlegis.gov/assembly/70-2027/regular/members/members-by-district, read 2026-12-07: 47 senators and 94 representatives, 29 marked new, e.g. "NEW New Member Representative Duane Poitra District 9 | Democrat D". Open States still lags (no ND role starting after 2026-08-04). Data: data/nd.yaml:457-466, curate both chambers from this page if Open States has not caught up by mid-December.
- **NH, New 2026-2028 legislators: curate from gc.nh.gov if Open States lags** (added 2026-12-04): readable copy. https://gc.nh.gov/downloads/members.txt (the member download linked from https://gc.nh.gov/house/members/default.aspx; Last-Modified 2026-11-30), read 2026-12-07: 408 members, 384 House and 24 Senate, each with county, district, party and status ("Incumbent" 278, "new" 109, "Former" 19). Open States still lags (latest NH role start 2026-03-25). Data: data/nh.yaml:148-156, 191-194, curate both chambers from it if Open States has not caught up by mid-December.
- **NM, House Districts 37, 41 and 64: who holds each seat, or since when vacant** (added 2026-12-04): readable copy. https://www.nmlegis.gov/Members/Legislator_List?T=R, read 2026-12-07: 69 representatives, including "Lori Martinez - (D) District: 37" and "Yolanda Jaramillo - (D) District: 41", and none for District 64. Open States ended Andi Reeb's District 64 role 2026-10-21 (data/nm/retired/Andrea-Reeb-c4caca3c-faa3-445f-91e0-cce9edd53a5a.yml). Data: data/nm.yaml:340-347 needs Martinez (37) and Jaramillo (41) as holders (first days not on the page) and District 64 vacant since 2026-10-21 (Open States).
- **NV, Senate District 6 and Assembly District 3 vacancies and any appointment** (added 2026-12-04): readable copy. https://www.leg.state.nv.us/App/Legislator/A/Senate/Current, read 2026-12-07: "Vacant No. 6 Clark (Part) Senator Nicole Cannizzaro resigned from the Senate on November 20th, 2026." https://www.leg.state.nv.us/App/Legislator/A/Assembly/Current, read 2026-12-07: "Vacant No. 3 Clark (Part) Assemblymember Selena Torres-Fossett resigned from the Assembly on November 16th, 2026." No one appointed yet. Open States still lists both. Data: data/nv.yaml:344-348, 380-387 need both seats shown vacant.
- **NY, Senate District 12: vacant, and since when** (added 2026-12-04): readable copy. https://www.nysenate.gov/district/12, read 2026-12-07: "NY Senate District 12 Senator Aber Kawas"; https://www.nysenate.gov/senators/aber-kawas, read 2026-12-07: "New York State Senator Aber Kawas ( D ) 12th Senate District". The seat is filled. Open States ended Mike Gianaris 2026-08-07 (data/ny/retired/Michael-Gianaris-b0c3d86b-33ca-4001-a9af-b963fabc06c3.yml) with no successor. Data: data/ny.yaml:295-297 needs Kawas (D) in District 12; his first day is not stated (his About page: "Senators' bios will be released soon.").
- **SC, House members who took office 2026-11-09; Senate District 31 seat** (added 2026-12-04): readable copy. https://www.scstatehouse.gov/member?chamber=H, read 2026-12-07: "Members of the House - Current Session", session "Current 127 (2027 - 2028)", 124 members with district and party, e.g. "District 1 Representative William R. 'Bill' Whitmire (R)" (the page prints Bill in double quotes). https://www.scstatehouse.gov/member?chamber=S, read 2026-12-07: "District 31 Senator Mike Reichenbach (R)", as Open States has it. Open States' House still lags (no SC role starting after 2026-01-13). Data: data/sc.yaml:358-366, curate the House from this page if Open States has not caught up by mid-December; data/sc.yaml:327-330, Reichenbach holds District 31 until he becomes Lieutenant Governor.
- **SD, Legislature: 2026 winners seated 2027-01-12; Open States lists them by then** (added 2026-12-05): readable copy. https://sdlegislature.gov/api/Sessions, read 2026-12-07: SessionId 174, "Year":"2027", "StartDate":"2027-01-12"; https://sdlegislature.gov/api/SessionMembers/Session/174, read 2026-12-07: the 2027 members, 70 House and 35 Senate, with district and party ("Politics"). Open States still lags (no SD role starting after 2025-09-17). Data: data/sd.yaml:340-349, curate both chambers from it if Open States has not caught up by 2027-01-12.
- **TX, State Senate: 31 districts, stated on an official page** (added 2026-12-03): readable copy. https://tcss.legis.texas.gov/resources/CN/htm/CN.3.htm, read 2026-12-07: Art. III, Sec. 2, "The Senate shall consist of thirty-one members. The House of Representatives shall consist of 150 members." Data: data/tx.yaml:132-144 can cite it for the Senate's 31 seats (the same page already backs the House's 150 at data/tx.yaml:157-158).

Moved to "Settled another way" in manual-checks.md on 2026-12-07 (Joe approved). The data updates noted here go in the legislature catch-up PR.

## Appendix: photo terms (optional)

One line per row, by state. A ticked line needs a "Found:" note after it: the copyright, terms or photo-use sentence, quoted.

### AK

- [ ] legislators' portraits on akleg.gov: <https://www.akleg.gov/> (added 2026-12-06). Found:
- [ ] Alaska Statutes on copyright of State works; text of AS 40.25: <https://www.akleg.gov/basis/statutes.asp> (added 2026-12-06). Found:
- [ ] Court system's Terms of Use on copyright and images: <http://doa.alaska.gov/resources/privacy.html> (added 2026-12-06). Found:
- [ ] House Majority Coalition site's member portraits and terms: <https://akhouse.org/> (added 2026-12-06). Found:
- [ ] Governor's office privacy or terms page (after 2026-12-07 change): <https://gov.alaska.gov/privacy-policy/> (added 2026-12-06). Found:

### AR

- [ ] legislators' official photos and arkleg reuse terms: <https://www.arkleg.state.ar.us/> (added 2026-12-06). Found:
- [ ] Arkansas Code on copyright in state works; FOIA public records: <https://www.arkleg.state.ar.us/> (added 2026-12-06). Found:
- [ ] AG FOIA Handbook on copyrighted records and reproduction: <https://media.ark.org/ag/APA-045-2026-FOIA-Handbook-22nd-Edition.pdf> (added 2026-12-06). Found:

### AZ

- [ ] statewide az.gov Terms of Use (and privacy policy): <https://az.gov/policy/term-use-agreement> (added 2026-12-06). Found:
- [ ] Treasurer's Terms of Use PDF: <https://www.aztreasury.gov/_files/ugd/88330d_30927698ae984071bd4ffbaf83c75ded.pdf> (added 2026-12-06). Found:
- [ ] SOS terms page, Fontes portrait, who Katie-4.jpg shows: <https://azsos.gov/> (added 2026-12-06). Found:
- [ ] Dept. of Education terms and Superintendent portrait: <https://www.azed.gov/> (added 2026-12-06). Found:
- [ ] Mine Inspector terms page and portrait: <https://asmi.az.gov/> (added 2026-12-06). Found:
- [ ] State Library Website Policies (state copyright text): <https://www.azlibrary.gov/website-policies> (added 2026-12-06). Found:
- [ ] A.R.S. full-text search for "copyright" and "public domain": <https://www.azleg.gov/search/> (added 2026-12-06). Found:

### CA

- [ ] Controller Cohen's photo page and SCO terms: <https://www.sco.ca.gov/> (added 2026-12-06). Found:
- [ ] FTB Controller bio portrait and FTB reuse terms: <https://www.ftb.ca.gov/about-ftb/bios/Controller.html> (added 2026-12-06). Found:
- [ ] CDE Web Policy and Superintendent's photo page: <https://www.cde.ca.gov/re/di/ws/webpolicy.asp> (added 2026-12-06). Found:
- [ ] Legislature's Privacy and Conditions of Use: <https://leginfo.legislature.ca.gov/faces/privacy.xhtml> (added 2026-12-06). Found:
- [ ] Gov. Code 7920.530/.540/.545, Const. Art. I Sec. 3(b): <https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=7920.530.&lawCode=GOV> (added 2026-12-06). Found:
- [ ] same code sections from the bulk download (alternative to line 531): <https://downloads.leginfo.legislature.ca.gov/pubinfo_2025.zip> (added 2026-12-06). Found:
- [ ] SOS Guidelines for Access to Public Records: <https://admin.cdn.sos.ca.gov/pdf/sos-pra-guidelines.pdf> (added 2026-12-06). Found:
- [ ] State Library Legal Information (governs governors.library.ca.gov): <http://www.library.ca.gov/use/> (added 2026-12-06). Found:

### CO

- [ ] Governor's bio photo and site terms: <https://governor.colorado.gov/> (added 2026-12-06). Found:
- [ ] colorado.gov portal terms (host of Open States' Polis image): <https://www.colorado.gov/> (added 2026-12-06). Found:
- [ ] Lieutenant Governor's portrait and site terms: <https://ltgovernor.colorado.gov/> (added 2026-12-06). Found:
- [ ] Treasurer's portrait and site terms: <https://treasury.colorado.gov/> (added 2026-12-06). Found:
- [ ] Attorney General's portrait and site terms: <https://coag.gov/> (added 2026-12-06). Found:
- [ ] SOS second host (Griswold image) copyright or terms: <https://www.sos.state.co.us/pubs/images/Griswold.png> (added 2026-12-06). Found:
- [ ] SOS Newsroom official photos for media use: <https://www.coloradosos.gov/pubs/newsRoom/index.html> (added 2026-12-06). Found:

### CT

- [ ] General Assembly disclaimer and privacy policy; /legpics/ member photos: <https://www.cga.ct.gov/asp/menu/disclaimer.asp> (added 2026-12-06). Found:
- [ ] General Statutes search for "copyright" in state works: <https://search.cga.state.ct.us/r/statute/> (added 2026-12-06). Found:

### FL

- [ ] Governor and LG portraits, credit lines, site terms: <https://www.flgov.com/eog/leadership/people/ron-desantis> (added 2026-12-06). Found:
- [ ] Attorney General portrait and site terms; state copyright opinion: <https://www.myfloridalegal.com/> (added 2026-12-06). Found:
- [ ] Agriculture Commissioner portrait and site terms: <https://www.fdacs.gov/> (added 2026-12-06). Found:
- [ ] Supreme Court justices page and court terms: <https://supremecourt.flcourts.gov/> (added 2026-12-06). Found:
- [ ] state courts site copyright or terms page: <https://www.flcourts.gov/> (added 2026-12-06). Found:
- [ ] House member portraits and House site terms: <https://www.myfloridahouse.gov/> (added 2026-12-06). Found:
- [ ] Department of State policy on state-held copyrights (286.021): <https://dos.fl.gov/> (added 2026-12-06). Found:
- [ ] Senate Photo Gallery usage notice and senator portraits: <https://flsenate.photoshelter.com/galleries> (added 2026-12-06). Found:

### GA

- [ ] Secretary of State site terms; official portrait of Raffensperger: <https://sos.ga.gov/> (added 2026-12-06). Found:
- [ ] Department of Education Terms of Use on copyright and images: <https://lor2.gadoe.org/gadoe/file/5fc6276c-f96a-4bca-b639-5aecbbaa992a/1/Terms-of-Use.pdf> (added 2026-12-06). Found:
- [ ] Supreme Court privacy statement on copyright and justices' photos: <https://www.gasupreme.gov/privacy-statement/> (added 2026-12-06). Found:

### HI

- [ ] Governor's and Lt. Governor's portraits and media terms: <https://governor.hawaii.gov/media-requests/> (added 2026-12-06). Found:
- [ ] Legislature's site terms and legislators' photo pages: <https://www.capitol.hawaii.gov/> (added 2026-12-06). Found:

### IA

- [ ] Secretary of State's portrait and site copyright or terms: <https://sos.iowa.gov/> (added 2026-12-06). Found:
- [ ] Justices' portraits and courts-site copyright, terms or image statement: <https://www.iowacourts.gov/> (added 2026-12-06). Found:

### IL

- [ ] General Assembly legislators' photos and any copyright or terms statement: <https://ilga.gov/> (added 2026-12-06). Found:
- [ ] Secretary of State's portrait and the site's copyright or terms page: <https://www.ilsos.gov/> (added 2026-12-06). Found:

### KS

- [ ] Governor's and Lt. Governor's portraits and site terms: <https://www.governor.ks.gov/> (added 2026-12-06). Found:
- [ ] Attorney General's portrait and site terms: <https://www.ag.ks.gov/> (added 2026-12-06). Found:
- [ ] Insurance Commissioner's portrait and site terms: <https://www.insurance.kansas.gov/> (added 2026-12-06). Found:
- [ ] legislators' official photos and the Legislature's image terms: <https://www.kslegislature.gov/> (added 2026-12-06). Found:
- [ ] justices' portraits and the judicial branch's terms: <https://kscourts.gov/> (added 2026-12-06). Found:

### KY

- [ ] Governor's and Lt. Governor's portraits and site terms: <https://governor.ky.gov/> (added 2026-12-06). Found:
- [ ] SOS, AG, Auditor and Treasurer portraits and each site's terms: <https://www.sos.ky.gov/> (added 2026-12-06). Found:
- [ ] legislators' official photos and the Legislature's image terms: <https://legislature.ky.gov/> (added 2026-12-06). Found:
- [ ] justices' portraits and the courts site's terms: <https://www.kycourts.gov/> (added 2026-12-06). Found:

### LA

- [ ] Supreme Court site footer copyright, terms page, portrait credits: <https://www.lasc.org/> (added 2026-12-06). Found:
- [ ] Governor's 'Downloadable Seals' page: official portrait download and terms: <https://gov.louisiana.gov/page/governor-landry-and-state-seals> (added 2026-12-06). Found:
- [ ] Lieutenant Governor site footer copyright and terms page: <https://www.ltgov.la.gov/> (added 2026-12-06). Found:
- [ ] Secretary of State site footer copyright and terms page: <https://www.sos.la.gov/> (added 2026-12-06). Found:
- [ ] Insurance Commissioner site footer copyright and terms page: <https://www.ldi.la.gov/> (added 2026-12-06). Found:

### MA

- [ ] mass.gov terms of use and portraits of Governor, Lt. Governor, AG, Auditor: <https://www.mass.gov/massgov-terms-of-use> (added 2026-12-06). Found:
- [ ] Secretary of the Commonwealth: copyright line, terms page, Galvin portrait: <https://www.sec.state.ma.us/> (added 2026-12-06). Found:
- [ ] Terms on the Treasurer's image host (Goldberg's Open States image): <https://static.wixstatic.com/robots.txt> (added 2026-12-06). Found:

### MD

- [ ] Judiciary copyright line, terms page, credits on justices' portraits: <https://www.mdcourts.gov/> (added 2026-12-06). Found:

### ME

- [ ] Governor's site copyright line and maine.gov terms: <https://www.maine.gov/governor/> (added 2026-12-06). Found:

### MI

- [ ] Senate Democrats' site: copyright, terms, grant or credit on portraits: <https://senatedems.com/> (added 2026-12-06). Found:
- [ ] House Republicans' portrait files: credit or license on the image host: <https://dtj5wlj7ond0z.cloudfront.net/> (added 2026-12-06). Found:
- [ ] michigan.gov copyright line and policies page (four executives): <https://www.michigan.gov/> (added 2026-12-06). Found:

### MO

- [ ] Secretary of State's portrait and site copyright or terms: <https://www.sos.mo.gov/> (added 2026-12-06). Found:
- [ ] House member portrait credit or terms; notice on MemberPhoto files: <https://house.mo.gov/MemberDetails.aspx?district=030&year=2026&code=r> (added 2026-12-06). Found:

### MS

- [ ] Secretary of State site disclaimer: <https://www.sos.ms.gov/disclaimer> (added 2026-12-06). Found:
- [ ] PSC commissioners' portraits and site terms: <https://www.psc.ms.gov/> (added 2026-12-06). Found:
- [ ] justices' portraits and courts site terms: <https://courts.ms.gov/> (added 2026-12-06). Found:

### MT

- [ ] Secretary of State's portrait and site copyright or terms: <https://sosmt.gov/> (added 2026-12-06). Found:
- [ ] Attorney General's portrait and site copyright or terms: <https://dojmt.gov/> (added 2026-12-06). Found:

### NC

- [ ] Judicial Branch copyright/terms and Supreme Court justices' portraits: <https://www.nccourts.gov/> (added 2026-12-06). Found:
- [ ] State Library's "State Document Public Domain Notice" and what it covers: <http://digital.ncdcr.gov/cdm/ref/collection/p249901coll22/id/63754> (added 2026-12-06). Found:
- [ ] General Statutes search for "copyright" in State works: <https://www.ncleg.gov/Laws/GeneralStatutes> (added 2026-12-06). Found:
- [ ] files.nc.gov agency portraits carry no credit or terms in the file: <https://files.nc.gov/robots.txt> (added 2026-12-06). Found:

### ND

- [ ] Century Code full-text search for "copyright": <https://ndlegis.gov/search> (added 2026-12-06). Found:

### NE

- [ ] agency photo or reuse terms on six statewide offices' sites: <https://governor.nebraska.gov/> (added 2026-12-06). Found:

### NH

- [ ] Governor's site terms and an official Ayotte portrait: <https://www.governor.nh.gov/> (added 2026-12-06). Found:
- [ ] state privacy and policy page: <https://www.nh.gov/policy/index.htm> (added 2026-12-06). Found:

### NM

- [ ] Attorney General site's copyright/terms and official portrait: <https://www.nmag.gov/> (added 2026-12-06). Found:
- [ ] Attorney General terms and portrait on nmdoj.gov: <https://nmdoj.gov/> (added 2026-12-06). Found:

### NV

- [ ] Secretary of State's portrait and site terms: <https://www.nvsos.gov/> (added 2026-12-06). Found:
- [ ] Treasurer's portrait and site terms: <https://www.nevadatreasurer.gov/> (added 2026-12-06). Found:
- [ ] justices' portraits and courts site terms: <https://nvcourts.gov/> (added 2026-12-06). Found:
- [ ] state privacy policy linked from every agency footer: <http://nv.gov/privacy-policy> (added 2026-12-06). Found:

### NY

- [ ] Senate Copyright Policy verbatim; senator headshot src paths: <https://www.nysenate.gov/copyright-policy> (added 2026-12-06). Found:

### OH

- [ ] Governor's and Lt. Governor's portraits and site terms: <https://governor.ohio.gov/> (added 2026-12-06). Found:
- [ ] Secretary of State's portrait and site terms: <https://www.ohiosos.gov/> (added 2026-12-06). Found:
- [ ] Auditor of State's portrait and site terms: <https://www.ohioauditor.gov/> (added 2026-12-06). Found:
- [ ] Treasurer's portrait and site terms: <https://tos.ohio.gov/> (added 2026-12-06). Found:
- [ ] Senate and House member portraits and chamber terms: <https://www.ohiosenate.gov/> (added 2026-12-06). Found:

### OK

- [ ] State Auditor and Inspector's portrait and site terms: <https://www.sai.ok.gov/> (added 2026-12-06). Found:
- [ ] Senate member portraits and site copyright or linking policy: <https://oksenate.gov/> (added 2026-12-06). Found:
- [ ] Supreme Court justices' portraits and site terms: <https://www.oscn.net/> (added 2026-12-06). Found:

### PA

- [ ] General Assembly member portraits and site copyright or terms: <https://www.palegis.us/> (added 2026-12-06). Found:

### RI

- [ ] Governor's portrait and the site's copyright or policies page: <https://governor.ri.gov/> (added 2026-12-06). Found:
- [ ] Lt. Governor's portrait and the site's copyright or policies page: <https://ltgov.ri.gov/> (added 2026-12-06). Found:
- [ ] Attorney General's portrait and the site's copyright or policies page: <https://riag.ri.gov/> (added 2026-12-06). Found:
- [ ] General Treasurer's portrait and the site's copyright or policies page: <https://treasury.ri.gov/> (added 2026-12-06). Found:

### SD

- [ ] footer "Disclaimer" is the state's KB0010221 disclaimer: <https://sd.gov/disclaim.aspx> (added 2026-12-06). Found:
- [ ] Treasurer Josh Haeder's portrait and site terms: <https://sdtreasurer.gov/> (added 2026-12-06). Found:

### TN

- [ ] Governor's site footer copyright and any photo-use statement: <https://www.tn.gov/governor> (added 2026-12-06). Found:
- [ ] General Assembly footer copyright and member-portrait terms: <https://www.capitol.tn.gov/> (added 2026-12-06). Found:
- [ ] court system footer copyright and justices' portrait terms: <https://www.tncourts.gov/> (added 2026-12-06). Found:

### TX

- [ ] House member photos and House reuse terms: <https://house.texas.gov/members/> (added 2026-12-06). Found:
- [ ] Ken Paxton's official portrait and AG site terms: <https://www.texasattorneygeneral.gov/> (added 2026-12-06). Found:
- [ ] AG opinions on copyright in state works: <https://www.texasattorneygeneral.gov/> (added 2026-12-06). Found:
- [ ] DIR State Website Linking and Privacy Policy on reuse: <https://dir.texas.gov/sites/default/files/2024-08/State%20Website%20Linking%20and%20Privacy%20Policy.2024.pdf> (added 2026-12-06). Found:

### UT

- [ ] Judiciary copyright line and photo-use terms for justices' portraits: <https://www.utcourts.gov/> (added 2026-12-06). Found:
- [ ] State Treasurer's actual terms of use (footer link broken): <https://treasurer.utah.gov/terms-of-use/> (added 2026-12-06). Found:

### VA

- [ ] Governor's and Lt. Governor's web privacy policy: <https://www.governor.virginia.gov/web-policy/> (added 2026-12-06). Found:
- [ ] House of Delegates Terms of Use: <https://house.vga.virginia.gov/terms-of-use> (added 2026-12-06). Found:

### VT

- [ ] footer and terms on each executive office's site: <https://governor.vermont.gov/> (added 2026-12-06). Found:

### WA

- [ ] House Democratic Caucus site's terms for member portraits: <https://housedemocrats.wa.gov/> (added 2026-12-06). Found:
- [ ] current RCW 42.56.010/.070/.080 and a full-text 'copyright' search: <https://app.leg.wa.gov/rcw/> (added 2026-12-06). Found:

### WY

- [ ] Supreme Court's terms and justices' photo reuse statement: <https://www.wyocourts.gov/> (added 2026-12-06). Found:
