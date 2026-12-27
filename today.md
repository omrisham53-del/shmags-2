**Where it stands:** Omri landed in Israel 2026-12-23 and the search is now running from home against a mid-February horizon. Three applications are in and all three are silent (Taglit 13 days with its own deadline passed, OPC 12, Energix Project Finance 12). Probably Good rejected the advising application on 12-21, which closes the item that had been carried as the highest-value thing on the page. The Reichman channel replaced it and then some: a 1:1 consultation is booked for 2027-01-27, and **Reichman's Government and Sustainability Career Week is running right now, 12-27 to 01-04**, with a renewable-energy headhunter tonight and Enlight's project development manager in the room on 12-30. Three finished drafts have been sitting unsent for two weeks, and that is the only part of this picture fully inside Omri's control.

# Today - 2026-12-27

**Date:** 2026-12-27
**Updated:** 2026-12-27

---

## Current Priority

**Career Week is the week.** Reichman is running a Government and Sustainability career week from today to 2027-01-04, it arrived through the university email so the repo never saw it, and it is a better-aimed channel than anything the search has used so far. Everything else this week sequences around it.

- **Tonight, 19:00, Zoom: תפקידים בקיימות.** Hosted by **Ayelet Elbaz, an independent headhunter who specialises in recruiting for renewable energy companies**. That is someone whose job is placing people into Energix, Enlight, Doral, Ellomay and OPC, which is the exact tier the 12-13 target map named. Omri is attending. Registration sits on his university email, so this repo cannot verify it or see the Zoom link.
- **Wed 12-30, 19:00, in person, Daniel Jusidman Conference Center: alumni roundtables.** Registered today. **Naor Kanfi, Project Development Manager at Enlight Renewable Energy** is one of the alumni in the room, which makes this the Ellomay-style alumni route working by itself. There is a CV review desk that needs a **printed copy brought along**, and free professional LinkedIn photos, which the LinkedIn post plan has wanted anyway.
- **Sun 01-03 and Mon 01-04**: LinkedIn workshop and the second company spotlight, billed as carrying real recruitment opportunities. Omri intends to register for both; registration still to do.
- **Reichman career centre 1:1 booked: 2027-01-27 10:00**, Adv. Vered Danziger, Zoom, one hour. Two tails: the **RSVP is unanswered** so it is not on the calendar, and she has asked for the **current CV by email at least a day before**, so by 01-26. Her 12-29 18:30 "Beyond Government" session is a free warm-up with the same person.
- **Three finished drafts, all unsent, all cheap.** The **IDI follow-up was due 12-21** and is six days overdue on the warmest thread on the board. **Doral** and **Ellomay** have sat drafted since 12-13, now 14 days. Verified rather than assumed: Omri has sent exactly two emails since 12-14. This is the only part of the board fully under his own control, and the weekly reviews on 12-18 and 12-25 both flagged it to a file nobody opened.
- **Probably Good: rejected 12-21.** No advising call. They pointed at their Career Guide and How to Get a Job guide. Worth naming the knock-on, because this was logged on 12-12 as the single highest-value item on the whole page: the external, free, direction-specific advice channel is now Reichman alone.
- **New roles are in Notion, not here.** Omri logged them from his phone into the "Job Applications" board. `scripts/sync_jobs.py` already exists for exactly this and is pointed at the right database, but `.env` has no `NOTION_TOKEN`, so the board is invisible from the desktop. Three weekly reviews called that script unused infrastructure; it is actually the missing link between phone capture and desktop work.
- **Direction stays settled** (Q4 Goal 1, closed 2026-12-12): economic/financial modelling analyst who owns and presents his own analysis, energy and climate preferred but not exclusive, Israel-based, career capital first with impact as a tiebreaker. The screening question is still whether a seat owns its output or feeds a model to someone else.
- **Real deadline is mid-February 2027**, roughly seven weeks out, and it is self-funded independent living rather than jeopardy. No short-term bridge work, by Omri's own call.
- **Blunderbook** is public and live. Still owed: the conversion-drills explanation from 12-06, the setup questionnaire flow, and the LinkedIn post, which is the actual point of the exercise.
- **Laptop clock is still on Thailand time (+0700)**, which made every local timestamp read seven hours ahead today. Worth fixing before it misdates something that matters.
- **HoTake parked**, API key expired 2026-11-20, `projects/plms-hackathon/tracker.md` still reads as a live hackathon. **Google Workspace email still unread**, nothing breaks before 2027-02-01. **University: degree complete**; a "סגירת תואר" mail from Student Administration on 12-10 is unread.

---

## Today's Completed

1. **Reconstructed 12 days of job-search state from Gmail and Calendar**, because the repo had nothing written since 12-15 and could not answer the question. Found three things nobody had recorded: the **Probably Good rejection** (12-21), the **Reichman 1:1 booking** (2027-01-27 10:00, RSVP still unanswered, CV owed by 01-26), and **Career Week itself**, which the repo knew nothing about because it arrived on the university email. Pulled the full Career Week schedule by rendering the Canva site in Playwright, since it is a JS-built page that WebFetch returns empty.

2. **Established what was and was not sent.** A Gmail `in:sent` query returns exactly two messages since 12-14, so the IDI follow-up due 12-21, the Doral approach and the Ellomay messages are all confirmed unsent rather than merely unrecorded. Separated that from the three silent applications, since only the unsent half is actionable.

3. **Found the real reason the new roles were invisible.** First read was wrong: git was clean so I concluded they had been captured somewhere with no repo connection. Omri corrected it, they are in the Notion board, and `scripts/sync_jobs.py` is already built against the right database with its dependencies installed. Only `NOTION_TOKEN` is missing. **Flagged a live hazard in that script: `pull` regenerates `tracker.md` from scratch and would destroy every paragraph-length note in it.** Not run.

4. **Reconciled `projects/job-search/tracker.md`**: summary block now states silence in days rather than status words, all six affected rows carry the real day counts, and a new Channels and Appointments section holds Probably Good, the Reichman 1:1 and the full Career Week schedule with a relevance verdict per event.

## Recent Work (December 15)

1. **Real job descriptions pulled for all three priority roles**, which had never been done for any of them. **OPC #1267** is confirmed as אנליסט.ת לפיתוח עסקי in Tel Aviv and asks 2-3 years as an analyst **at a consulting firm**, with energy as a יתרון משמעותי: both clauses describe EcoTraders literally, which is why it stays first. The two Energix roles turned out to be **Project Finance Analyst** and **FP&A Analyst**, same building, same finance function. Detail and reasoning in `projects/job-search/application-pack-2026-12-15.md`; tracker rows rewritten with the real titles, links and requirements.

2. **The ranking changed, and it corrects the direction document.** Energix Project Finance Analyst moved to second: it has the **lowest experience bar of the three** (2 years), the degree requirement matches, and financial modelling is his strongest skill. The 2026-12-12 direction had demoted energy project finance as "the most modelling-pure and least presenting," but this posting explicitly includes preparing presentations and management updates, supporting negotiation of key terms, and coordinating with banks, investors and counsel. That demotion was reasoned from the archetype rather than a real JD, the same mistake made with Enlight on 12-13 in the opposite direction.

3. **OPC cover note drafted in Hebrew** (`opc-application-2026-12-15.md`), about 170 words. Leads with the consultancy and the Ministry of Energy as end client, names the actual methods (NPV, payback, fiscal cost), states that he wrote the chapters and presented to decision-makers to pre-empt the junior-support read, and places the data-centre seminar paper as a sector observation rather than a credential. The experience gap is deliberately not mentioned.

4. **OPC application submitted** -- the first of the restarted search, with the energy CV and a portfolio link that now carries Blunderbook. The role asks 2-3 years at a consulting firm with energy as a significant advantage, both of which describe EcoTraders literally, which is why it was sequenced first.

5. **Reichman career centre: route found and email drafted.** This had been the standing highest-leverage item for two days purely because nobody had found how to book. It is `career@runi.ac.il` or 09-9527288, graduates are explicitly eligible, and sessions run by phone or **Zoom**, so Pai is not a blocker. Draft at `reichman-career-centre-2026-12-15.md` asks for employer referrals as well as the consultation, which is the part most people never ask for. **Revised later the same day on Omri's call to name the companies rather than ask the general question** -- a career centre can search its alumni database for a named employer in seconds, while "do you know anyone in energy" is a question nobody answers. Each company line states what stage he is at, since for OPC the ask is a referral that resurfaces an application already in the system, while for Doral and Ellomay there is no posting at all and a graduate contact is the only real route in.

6. **Blunderbook added to portfolio-2.0 and pushed**, so the portfolio link in the OPC email evidences something the CV cannot. Project 03 carries two outbound links (the live Pages site and the public repo), which the project cards had no support for until today. **Reframed on Omri's call to emphasise AI skills rather than analysis**, since the portfolio already has two analytical sheets and a third would compete with them on their own terms rather than adding anything. Title, category, stack and KPIs now lead with the build (17 modules, Claude Code, MIT and public), and the copy leads with the design judgement: every number comes from deterministic code, a model is used only where writing and judgement are needed, and even then it is handed engine-verified evidence rather than trusted to assess a chess position itself. **The chart was dropped**, since a third figure would compete with the two analytical sheets rather than add anything. Two replacements were built as real renders against throwaway copies and shown side by side (https://claude.ai/code/artifact/b7af421d-fcb2-4323-b917-b665f74666f5): a terminal transcript of `/chess-review`, and a screenshot of the live landing page. **Omri picked the screenshot**, and he was right that it is the more appealing of the two. Then refined on his review: the panel is now **full bleed**, with the caption header, caption line and method footer all dropped so the image is the entire frame, and the screenshot itself is a **purpose-rendered hero** carrying only the logo, wordmark and headline rather than the whole landing page scaled down. That last point is what fixed the legibility complaint: composing the source at the panel's own 1.48:1 aspect made the headline roughly 2.4x its previous rendered size, and the asset got *smaller* (59KB from 85KB) because it carries far less detail. The whole panel is now a link to the live site, so the card has somewhere to go, and the image ships as a proper bundle resource with an ext_resources id, the same mechanism the CV already uses, rather than inlined into the component. Verified in Chromium rather than by reading the file: three cards render, card 03 has no chart and five panel rows, 01 and 02 keep theirs, both links resolve, no console errors.

7. **Fixed a pre-existing chart bug while in there.** BarsChart draws each value label 5px above its bar against 4px of top padding, so the tallest bar's label rendered at y=-1 and was clipped out of the SVG. The tallest bar is the highlighted one on every chart, meaning the headline number was always the invisible one: **project 01 has been hiding its 631 since the portfolio went up.** One-line fix, all three charts now clean.

8. **Probably Good: confirmed already submitted** by Omri, correcting the repo, which had carried it as outstanding since 12-13. Awaiting their reply on the advising call.

9. **Blunderbook landing page: hero board scaled up.** At 26px per square it read as an icon beside a display-size headline rather than as the product's own artefact. The square size is now fluid, so the board is **352px at desktop instead of 208px** and scales down smoothly rather than snapping at one breakpoint. One-variable change, since piece size, placement and the gold markers are all already derived from `--sq`. Checked at 1440, 1200, 1000, 760 and 390px: no horizontal overflow anywhere and the headline keeps its room. Mirrored into `projects/chess/landing-page.html` so the private copy does not drift from the public one.

## Recent Work (December 14)

1. **Taglit Excel applied**, ahead of the 2026-12-16 09:00 deadline. Recommended by Tomer. Needed its own CV, re-weighted from the energy version: the weighting inverts, because Excel selects on leadership and Israel/Jewish community work rather than sector depth, so the Jewish Agency and Scouts entries compressed yesterday for energy employers became the strongest ones here. Jewish Agency expanded with a line about working across the Israeli-American gap, since the programme pairs Israeli fellows with North American ones. No essay in the application, so the CV carried the whole case. Kept as a separate Canva file so the energy CV is untouched.

2. **Sent Iddo Katoshevski the seminar paper**, which he asked for directly the same day. The 20-page policy paper on data-centre energy sourcing in Gush Dan, co-authored with Tomer, supervised by Prof. Osnat Lifshitz. The IDI thread stays warm and is still with Sommer's management.

3. **Blunderbook is public: https://github.com/omrisham53-del/Blunderbook.** MIT licensed, 33 files, three commits. Extracted via `git ls-files` so only tracked files came across and nothing gitignored could leak by construction, with a name/username sweep returning nothing. Flattened to the repo root so the double-click launchers work from a plain ZIP, which cost ~45 path rewrites across 14 modules. `chess-review.md` rewritten in second person with the internal references stripped. Verified before pushing: all 17 modules import, the unconfigured path exits with the right setup hint, and the output folder resolves locally rather than into this repo.

4. **The two public pages now ship as GitHub Pages rather than Claude artifacts.** Artifacts are private by default and public sharing was blocked on the account back in July, which is a bad dependency for a project's front page. `docs/index.html` and `docs/setup.html` are in the repo with their links rewired. Caught after the push that the repo was created as `Blunderbook` with a capital B while GitHub Pages paths are case-sensitive, so the lowercase README links would have 404'd.

5. **Pages switched on and confirmed live.** https://omrisham53-del.github.io/Blunderbook/ and /setup.html both render. The Pages API 404s without auth, so verified by loading them in a browser rather than trusting the endpoint.

6. **Blunderbook now ships one command, not two.** `/chess-explain` merged into `/chess-review` and deleted, on Omri's call after asking a second time why both existed. The merge exposed why the case could not just be dropped: a first-time player's board is built by the wizard, so their first review finds no new games, stops, and would leave the explanations unwritten forever. That is now an explicit branch at the top of the single command.

7. **Claude Code is now step 6 of the setup guide, framed as required.** It had never been mentioned once, anywhere in the guide, which then signed off by naming `/chess-review`. I proposed framing it as an optional upgrade; Omri overruled that and was right. The folder requirement he insisted on gets its own callout, because Claude Code finds commands through `.claude/commands/` in the directory it was opened in, so starting it elsewhere means the command silently does not exist.

8. **Three manual bugs, all the same shape: the guide describing a context the reader is not in.** It pointed at a `scripts/chess` folder that stopped existing when the repo was flattened; it ended on a command from a tool it never introduced; and step 2 said "On the project's GitHub page" without saying how to get there, which Omri caught. All three surfaced by walking the path rather than reading it.

9. **Stranger test re-run against the published ZIP**, since flattening had invalidated the December 6 one and the shipped artifact had never actually been run. Downloaded from GitHub into a clean folder, dropped in Stockfish, drove it against an unrelated account. 37 files with no personal data, `.claude/` survives the ZIP, the wizard found Stockfish in `engine/`, 162 games fetched, 3 analysed, 15 drills built, board playable. Degradation is real rather than claimed: with 3 games the clock patterns said "not enough games yet" instead of emitting nonsense. Found and fixed the private milestone labels (M0-M6) leaking into reports a stranger reads.

10. **Published the first-run walkthrough** at https://claude.ai/code/artifact/b9d18ae2-a31d-4d6f-9f23-38865356d711, covering the whole path a new person walks, where Claude Code takes over, and the three findings.

10. **Reichman career centre email sent, and the Energix Project Finance application submitted.** Two of the three highest-value items on the week's list closed in one afternoon. The Energix letter went with the energy CV and the portfolio link; the Reichman email went with the named-company referral list.

11. **Portfolio CV updated to the energy version, and the update automated.** The swap itself is now `scripts/update_portfolio_cv.py`, which finds the CV inside the artifact bundle by name and refuses to write unless every other resource and the page template come out byte-identical. Then automated properly on Omri's push-back that a script you have to remember to run is not automation: `.claude/hooks/sync-portfolio-cv.py` is a `Stop` hook that hashes the newest `*CV-Energy*.pdf` export, does nothing when it is unchanged, and otherwise swaps and pushes. It deliberately ignores the Taglit CV variant, since publishing the wrong CV is worse than publishing a stale one.

12. **Found and fixed a dead LinkedIn link that had been live for three weeks.** Commit `a616257` on 2026-11-24 changed the portfolio's URL from the hyphenated form to the unhyphenated one and called it a fix. It was backwards. Omri's own CV had the right one the whole time, and LinkedIn returns HTTP 999 to automated checks, so only a human clicking it could settle it.

**Where it stands:** Blunderbook is public and Omri is sending the landing page to a human tester before the LinkedIn post. The CV's Blunderbook line can now carry a real URL. Still owed on the project: the conversion-drills explanation from 2026-12-06, and the setup questionnaire flow he deliberately left for last.

## Recent Work (December 13)

1. **CV repositioned and finished.** Omri applied the edits in Canva into a new energy-specific version. Subtitle moved from a degree restatement to **Economic & Financial Analyst | Energy and Climate**; the profile now closes on delivering end-to-end analysis directly to decision makers; all three EcoTraders bullets rewritten to lead with the modelling and to **name the Ministry of Energy as end client**, which is the credibility marker this audience actually reads; youth work compressed rather than deleted; Blunderbook added to Projects, shortened at his request to read as a self-taught data-analysis project built with AI coding tools. Recommended against putting "vibe coding" on the page literally, since his readers are energy finance leads and research directors rather than a tech audience.

2. **IDI replied within half an hour, from both people, and the reply changed the picture.** Katoshevski offered a call and asked what scale of role Omri wants; **Erez Sommer, who heads the Climate Project, wrote that the institute is entering the subject of data centres in Israel in the coming months** and has passed the approach to his superiors, with contact possible within days. That is the exact subject of Omri's distinction-track seminar paper. Reply sent the same day: 100% on scale, the paper offered unconditionally rather than as a bargaining chip, call accepted.

3. **The pattern behind it, which is worth more than the single thread.** Enlight's own board also carries "PMO - AI Data Center" and "Senior Data Center Engineer", both Israel. A public renewables developer and a policy research institute are independently staffing into the topic of a paper he wrote in July, before either signal existed. That makes the seminar paper a timing advantage rather than a credential, and it belongs in the Doral and Ellomay outreach and as its own search category.

4. **Six live targets, every one verified by Omri himself.** OPC Energy (economist/analyst, business development, the best fit on the board), Enlight Performance Data Analyst, two Energix roles on LinkedIn, plus direct approaches to Doral (whose careers page explicitly invites them) and Ellomay (no careers page at all, so the route is Reichman graduates). Hebrew outreach drafted for both.

5. **Two channel findings that reframe the whole search.** First, **he had been searching the wrong market**: the nine closed applications were tech and gaming companies advertising in English on LinkedIn, while energy, consulting and regulation roles live in Hebrew on Israeli boards. That compounds the no-interviews diagnosis. Second, **Reichman's career centre offers consultation and active placement help**, which attacks the diagnosed targeting problem far more directly than another application does. Still unbooked, and still the highest-leverage item on the list.

6. **Built `scripts/verify_posting.py` after three of my leads turned out not to exist.** Omri's correction was that I should check a posting is live before handing it over. Loads the page in Playwright/Chromium, screenshots it, and separates DEAD (4xx or an expiry banner) from STALE (the page states its own age, over 90 days) from SUSPECT. The STALE check exists because the first version passed a Nofar posting that serves HTTP 200 with no banner while saying `לפני 3 שנים`.

7. **Corrected my own Enlight recommendation after reading the real JD.** I had called the Performance Data Analyst the one role serving the data half of the direction. It is actually a data-engineering seat asking for a B.Sc. in CS or Engineering and 2-3 years in analytics engineering, and it is a feed-the-model role rather than an own-and-present one. Demoted to a long shot, with one genuine edge: it explicitly wants hands-on AI tooling, where Blunderbook and HoTake make him stronger than most of the field.

8. **Probably Good**: newsletter re-subscription confirmed, and the advising application rewritten against the real form questions once Omri supplied them. Q1 deliberately states that impact is a tiebreaker rather than a constraint, since inflating it would produce advice calibrated to someone else.

**Still to do from this batch:** submit the Probably Good application, send the four applications and two approaches, and book the Reichman career centre.

---

## This Week's Focus (to 2027-01-04, Career Week)

1. **Attend Career Week.** Tonight 19:00 (renewable-energy headhunter) and Wed 12-30 19:00 in person (alumni roundtables, Enlight in the room, bring a printed CV). Register for Sun 01-03 and Mon 01-04. Optional warm-up: Tue 12-29 18:30 with Vered Danziger before the 01-27 1:1.
2. **Send the three drafts.** IDI follow-up first, six days overdue on the warmest thread. Then Doral, then Ellomay. All three are written and have been for 14 days. Nothing blocks them.
3. **Close the Reichman loop.** Accept the 01-27 invite so it lands on the calendar, and send Vered the energy CV by 01-26 as she asked.
4. **Get the Notion board readable.** Add `NOTION_TOKEN` to `.env`, then pull the new roles across. Do not run `sync_jobs.py pull` as written, it would flatten the tracker.
5. **Process the new roles** once visible: real JDs, `verify_posting.py` on each, screen against the own-and-present test before writing a line of cover letter.

**Also live:** the Bank of Israel careers site had a password reset today against requisition 5358, so there is an application in progress there. Note BOI rejected Omri in May 2026 after a filmed interview, which is context rather than a bar.

**Explicitly not this week:** HoTake, the Workspace email, the chess review backlog.

**Q4 ends 2026-12-31.** Q1 2027 goals are not yet written in `context/goals.md`.

## Quick Links

**Work Projects:**
- [Energy Program](projects/energy-program/)
- [Travel](projects/travel/)
- [Job Search](projects/job-search/)
- [University](projects/university/)
- [Chess](projects/chess/)
- [HoTake / PLMS Hackathon](projects/plms-hackathon/)
- [Claude Code Lessons](projects/claude-code-lessons/)

**Workflows & References:**
- [Trip Planning](projects/travel/tracker.md)
- [Equipment List](projects/travel/equipment-list.md)
- [Daily Routine](routine.md)
- [Current Priorities](context/current-priorities.md)
- [Job Tracker](projects/job-search/tracker.md)
