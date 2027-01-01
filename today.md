**Where it stands:** Q4 closed 2026-12-31 and Q1 2027 goals are now written: land a full-time offer, keep a weekly chess-review cadence, ship the Blunderbook LinkedIn post this week, HoTake stays parked. The board's lead item is Altura -- HR interview passed 12-31, next is an Excel home task then Oded, and Omri countered HR's 12-13k gross with the researched 14-16k range rather than accepting it. Three other contact threads moved the same day: Iftach Assael (Hapoalim) asked for and got the CV; Naor Kanfi (Enlight) asked for a reminder next week rather than a reply; a BOI student is connecting Omri to a full-time Markets Division economist, a separate and further-along thread than Avigail's Noam introduction. OPC and Energix Project Finance are silent 17 days, Bank of Israel 5 days. **The repo's first full system review also ran today** -- both of today's booked jobs are done, detail in `decisions/log.md`.

# Today - 2027-01-01

**Date:** 2027-01-01
**Updated:** 2027-01-01

---

## Current Priority

**Q1 2027 goals are set; the rest of Career Week closes out this week.**

- **Q1 2027 goals** (`context/goals.md`): (1) land a full-time offer, not just "applications in motion"; (2) chess -- run `/chess-review` at least once a week, all 13 weeks, rating is expected to follow rather than be chased; (3) ship the Blunderbook LinkedIn post by 01-08, it's taking too long for a working public product; HoTake stays parked, no Q1 goal.
- **Altura is the lead item.** HR interview passed 12-31. Next: an Excel home task, then Oded (partner), then Amnon. HR named 12-13k gross; Omri countered with the researched 14-16k range rather than accepting on the spot, open to negotiating a bridge figure later.
- **Three other threads moved 12-31.** **Iftach Assael** (Hapoalim project finance) asked for the CV directly and got it via LinkedIn. **Naor Kanfi** (Enlight) said he's a bit busy, asked for a reminder next week -- friendly, not a brush-off, reminder due the week of 01-05. A **BOI student** in the Markets Division team is connecting Omri to a full-time economist there -- a separate, further-along thread than Avigail's Noam introduction, which is still unused.
- **Applied and silent:** OPC and Energix Project Finance, 17 days. Bank of Israel, 5 days.
- **Ministry of Finance pool, deadline 01-15:** still contact-first, no contact back yet from Avigail's אגף החשב הכללי ask.
- **Sun 01-03 LinkedIn workshop: registered.** Closes Career Week's remaining registrations (Spotlight 2 dropped).
- **Reichman career centre 1:1: 2027-01-27 10:00**, Adv. Vered Danziger, Zoom. CV due to her by email by 01-26.
- **Repo system check -- done.** First one since 2026-07-01. `projects/energy-program/` and `projects/university/` moved to `archives/`; `projects/dnd-campaign/` orphan deleted; `plms-hackathon` marked PARKED; job-search reorganized by company, chess split into Blunderbook vs. own-games, travel split by trip; Notion dropped entirely; a leaked Notion token and a stale live-routine path both found and closed. Detail in `decisions/log.md`. A new `system-review` skill makes this repeatable next quarter.
- **Laptop clock is still on Thailand time (+0700).** Worth fixing before it misdates something that matters.
- **HoTake parked**, API key expired 2026-11-20, `projects/plms-hackathon/tracker.md` still reads as a live hackathon. **Google Workspace email still unread**, nothing breaks before 2027-02-01. **University: degree complete**; a "סגירת תואר" mail from Student Administration on 12-10 is unread.

---

## Booked: Friday 2027-01-01

Two jobs, agreed 2026-12-28. The scheduled `/weekly-review` cloud routine fired that morning -- read at `reviews/weekly-review-2027-01-01.md`.

1. **Write the Q1 2027 goals -- done.** `context/goals.md` now has a Q1 2027 section: full-time offer, weekly chess-review cadence, Blunderbook LinkedIn post this week, HoTake parked.
2. **System check on the whole repo -- done.** First one since 2026-07-01. Full writeup in `decisions/log.md`; new standing skill at `.claude/skills/system-review/SKILL.md` for next quarter.

## Today's Completed

1. Read the 01-01 weekly review, recorded the Altura interview outcome and three new contact threads (Hapoalim, Enlight, BOI), wrote the Q1 2027 goals.
2. Ran the first full system review: built an ownership/cascade model for how facts get written across the repo (now in CLAUDE.md), a persistent structural ledger at `reviews/open-issues.md`, and a session-start staleness check -- then used them to fix 14 real findings (stale identity files, two finished projects never archived, a dead command, an orphan folder, unsorted job-search files).
3. Reorganized three project folders (job-search by company, chess into Blunderbook-vs-own-games, travel into per-trip subfolders), confirming the organizing principle with Omri first each time; fixed the chess pipeline's output paths in code, not just docs.
4. Audited external integrations: dropped Notion entirely (`sync_jobs.py` archived), decided Gmail MCP over `gws` for email, checked all 4 GitHub repos.
5. Built `.claude/skills/system-review/SKILL.md` to make this repeatable quarterly, fixed a YAML frontmatter bug it surfaced (also present in `dnd-session-prep`, pre-existing).
6. Found and fixed two live infrastructure issues via `RemoteTrigger`: a leaked Notion token in a disabled routine (Omri rotated/deleted it) and the live `weekly-review` routine's stale file path.
7. Confirmed the Gmail MCP connector works end-to-end (read + send) after reconnecting.

Full reasoning for all of the above is in `decisions/log.md`, dated 2027-01-01.

## Recent Work (December 31)

**Altura HR interview passed.** Held 13:00 at Migdal LYFE. They were explicit about the workload and hours; Omri held the willing, no-hedging line agreed on 12-30. Next stage is an Excel home task, then Oded. On salary, HR named 12-13k gross -- Omri countered with the 14-16k range from the 12-30 research rather than accepting it, open to bridging the gap later rather than fighting it now. He's honestly still unsure the hours suit him, and the plan is to keep advancing and decide with a real offer in hand.

Three other contact threads moved the same day. **Iftach Assael** (Hapoalim) asked for the CV directly after the 12-31 LinkedIn message; sent via LinkedIn same day. **Naor Kanfi** (Enlight) replied that he's a bit busy and asked for a reminder next week -- friendly, not a brush-off; reminder due the week of 01-05. And a **new BOI contact thread**: Omri talked with another student working in the Bank of Israel Markets Division team he applied to, who is going to connect him to a full-time economist there -- separate from, and further along than, Avigail's Noam introduction, which Omri hasn't used yet.

## Recent Work (December 29-30)

**Altura became the whole focus.** A call came in on 12-28 inviting Omri to an **HR interview on Thursday 2026-12-31 at 13:00**, in person at Migdal LYFE, Bnei Brak. The connection to Omri Naftali went out on 12-28 and the interview was booked inside a day, which is the connections-first strategy working on its first real test.

1. **The Naftali call gave the inside picture.** Altura is a **two-month-old spinout from Variance**, which moved its renewables and infrastructure projects into a new company. **It has recruited nobody yet and plans to go from about 15 to 30 people within the year.** Clients, projects and reputation carried over. New analysts start on short PV and storage projects in Israel; the long projects are Haifa Port, Dalia 2, the Nofar deal and Europe. Teams are 1-2 analysts plus a project manager and a partner. The role is Excel models, PowerPoint and presenting, with client contact growing over time. Fast pace, official hours 9-18 with staying later expected, and **no remote days at all**. Process is four stages: HR, then **Oded** (partner, professional), an **Excel home task**, then **Amnon** (managing partner).

2. **Researched every project in their book**, in Hebrew at Omri's request so the terminology is ready for the room. `altura-projects-brief-he.md` carries a paragraph per deal plus a prepared answer for "what interested you". Verified against the Israeli press rather than the firm site alone: Haifa Port is Adani-Gadot refinancing a January 2023 acquisition of ₪3.974bn; **Dalia 2** is an 850 MW H-Class plant at ₪4.5bn with ₪780m equity, where **Altura advised the banks**; **Dimona 2** is 265 MW at **under 6.5 agorot/kWh, the lowest tariff ever set in Israel**, EDF Renewables, a 25-year PPP, with Altura again on the **lender side**; Clal put ₪300m into Nofar Israel at a ₪1.3bn pre-money valuation; and the Shapir deal turned out to hold **two different revenue models at once**, with Highway 16 on quarterly indexed availability payments from the state and Highway 6 on tolls.

3. **Built a project finance concepts file** (`project-finance-concepts-he.md`) because Omri wanted to enter the field quickly using the firm's own deals as the worked examples. Covers DSCR, debt sizing, tenor, refinancing, the facility structure, production assumptions and P50 versus P90, and closes on the chain that connects them: revenue mechanism to cash flow to DSCR to debt service to debt size to equity return.

4. **Built the HR interview document** (`altura-hr-interview-he.md`), eleven sections. The hours answer is the centre of it, since the ad's נכונות לעבודה מאומצת is the exact objection that ruled out the Big Four on 12-13. **Omri's call: say he is willing**, because hedging at HR stage is a near-certain filter and he would rather reach Oded and Amnon and decide against real options. Salary researched and set at **14,000-16,000 gross**, revised up after Omri pushed back that 13 anchored too low; he was right, the figures found were for research analysts, which is a cheaper function than transaction advisory.

5. **Two corrections from Omri that improved the work.** The Dimona 2 answer was rebuilt around **his** observation, that PPP exists at all for a PV plant, replacing the tariff angle I had written for him. And the overload story was swapped from the sustainability paper, which had plenty of time and got pushed to the last minute, to the EcoTraders closing push, where Daniel added a fourth deliverable on 16 August against a 19 August last day.

6. **Attended the Reichman alumni roundtable** on the evening of 12-30, with Naor Kanfi of Enlight in the room, a CV review desk and free professional LinkedIn photographs.


## Recent Work (December 28)

1. **Restructured the whole job search**, which was Omri's real ask once the tier discussion opened up: *"I want to arrange the job search better so I can understand what directions I'm searching, the status of every job role and field of interest and the trends in the job market and in company activity."* Four files now answer four questions. **New: `directions.md`** (nine directions, each with status, the stated experience bar, an own-and-present read and a next action) and **`market.md`** (sector weather and company activity, which had never been written down anywhere). `README.md` rewritten as the index, having been a year stale describing a gaming-industry data analyst search. `target-map.md` and yesterday's review marked superseded in place.

2. **Three decisions recorded.** Omri named a sixth employer type, **public sector economic work**, plus government energy roles; and reversed how the search filters: **cast wide, screen at the application decision rather than the search query**, in his words *"I would rather search on less filters and apply only on things I like."* He also corrected a real error of mine: the **Bank of Israel is independent of government**, not a government body, which is why the diverse-client-book test never barred this type.

3. **Built the dashboard**, published at https://claude.ai/code/artifact/b016d697-dd91-409d-badf-8081001600e7. Directions table, live roles with a silence meter per role against a 21-day reference, dated market timeline, the week, and the two blockers.

4. **Corrected the repo against reality:** the Reichman 1:1 is on the calendar (the tracker claimed the RSVP was unanswered), the 12-27 headhunter session was not attended, 01-03 is registered and 01-04 is dropped as irrelevant.

5. **The headhunter became an outreach item rather than a lost event.** Ayelet Elbaz places into Energix, Enlight, Doral, Ellomay and OPC; the reasoning for rating her highly does not depend on having sat in her session.

6. **Four connections sent in one day, against zero in the previous fortnight.** **Ayelet Elbaz**, the renewables headhunter, emailed at ayelet.elbaz@ayeletelbaz.com; her own site names **Enlight, Nofar and Volta Solar** as clients, which closed the Nofar question since she represents them and no separate LinkedIn hunt is needed. Reading her site also changed the email: she works for employers rather than candidates, so the ask became being on her radar for live searches. **Doral** emailed at info@doral-energy.com after checking the careers form, which has a Careers dropdown but no CV upload. **Ellomay** via a LinkedIn request to **Itamar Levin, Head of Economics and Operations**, who owns the function rather than sitting beside it, did his bachelor's at Reichman, and shares five mutual connections. Both Doral and Ellomay had been written and unsent for 15 days.

7. **Energy CV corrected before it went out.** The Canva file was two revisions behind: no GPA and English only under Languages. Verified by rendering the design rather than trusting the export. Now carries GPA 93 and Hebrew (Native).

8. **Fixed the portfolio CV chain end to end, and found it was broken in a way nobody would have noticed.** The sync hook watched Downloads, but exports now go straight to `c:\עמרי\עבודה\CV`, so the live site was publishing a two-week-old CV. Hook repointed. Dry-running it first exposed **two real bugs**: a dry run wrote the state file, which would have made the next real run skip and leave the site stale indefinitely; and subprocess output was decoded as cp1255, so the Hebrew path killed the reader thread and any error message with it. Both fixed. Chain then verified by decoding the CV back out of the live page: byte-identical, GPA and Hebrew present.

9. **Found that the only portfolio URL written down anywhere was the wrong one.** `omri-portfolio-topaz.vercel.app` serves the old React portfolio, whose page still calls Omri a student. The live one is **https://portfolio-2-0-six-chi.vercel.app/**, now recorded in memory. The QR code in brand-assets pointed at the stale URL and was **regenerated and verified by decoding it back**; it encodes the address only, so it never needs redoing when the CV changes.

10. **Communication correction taken, twice.** Omri flagged the "it isn't X, it's Y" construction as a major pain point. It was already on the Kill List and I used it again in the same session. The entry now covers every variant and a memory was saved.

## Recent Work (December 27)

1. **Reconstructed 12 days of job-search state from Gmail and Calendar**, because nothing had been written to the repo since 12-15. Three unrecorded facts surfaced: **Probably Good rejected the 1:1 advising application on 12-21**, closing the item carried since 12-12 as the highest-value thing on the page; the **Reichman career consultation is booked for 2027-01-27 10:00** with Vered Danziger over Zoom, RSVP still unanswered and her CV deadline 01-26; and **Reichman Career Week** is running 12-27 to 01-04, which the repo knew nothing about because it reaches his university email.

2. **Established what had and had not been sent.** An `in:sent` query returned exactly two messages since 12-14, confirming the IDI follow-up due 12-21, the Doral approach and the Ellomay messages were all genuinely unsent rather than merely unlogged.

3. **Found why the new roles were invisible, and it was not a sync failure.** Omri captures leads into a **Notion** board from his phone. `scripts/sync_jobs.py` already targets the right database with its dependencies installed; only `NOTION_TOKEN` is missing. Flagged a live hazard: `pull` regenerates `tracker.md` from scratch and would destroy every paragraph-length note. Not run.

4. **Bank of Israel applied, on its deadline.** Requisition 26/95 (5358), Global Markets Unit. The deadline was 27/12/2026 and only surfaced by pulling the JD. Built a BOI CV variant, a Hebrew cover letter, and attached Ron's signed reference letter. The posting sets **no experience requirement at all**, so for the first time this month the letter spent nothing on the experience gap.

5. **Altura applied.** `אנליסט/ית למימון פרויקטים`, to hr@altura.co.il. **The near-miss is the story:** the ad Omri had was the firm's student track (`שנה ג׳`, mandatory) which he fails as a graduate, while the live graduate track asks for a BA with an 80 average, which his 93 clears. A role that read as disqualifying was a direct match. A third variant from Altura's own site then named **דאטה סנטרס** and **פרויקטים סולאריים**, so the seminar paper went into the letter on Omri's call.

6. **Four CV variants now exist and all landed correctly.** GPA 93 added (a stated Altura requirement, and absent until today), Hebrew and English language lines, profile retargeted per employer, bullets reordered per employer. **LinkedIn URL settled permanently** as the hyphenated form, verified three ways after a PDF dehyphenation artifact caused a false alarm.

7. **IDI follow-up sent**, seven days after it was due, asking Katoshevski for a call.

8. **Briefed the four Electricity Authority decisions of 16 December**, from the EBN update Omri's father forwarded on 12-23. Two take effect 1 January. The competitive connection mechanism from 2028 replaces the grid-connection queue with allocation by tariff bid, which is the structural answer to the freeze his seminar paper modelled. Corrected my own overstatement of the price effect: net system cost is about ₪140M a year, not a shock. **Omri derived the storage consequence himself** from the Authority's defensive phrasing on the alpha parameter, correctly.

9. **Mapped the search directions for the coming weeks**, at Omri's request to look at the search on a larger scale. Written to `projects/job-search/search-directions-2026-12-27.md` and **deliberately parked: Omri asked to discuss it first thing on 12-28 before anything is acted on.** Headline finding is that `target-map.md` is wrong where it marks Tier 1 (economic consultancies) as ruled out, since only BDO and KPMG were ruled out and Altura, applied to today and rated the best fit on the board, is that tier exactly. Three directions have never been touched at all: regulators and public-sector מכרזים (Bank of Israel exposed the structural edge, no experience requirement), climatech (147 roles, zero applications ever), and data centres as their own category (called a timing advantage on 12-13, never actioned). Also surfaced a two-week-old contradiction inside the map, where Nofar is called the single best-matched role found anywhere and simultaneously marked STALE.

---

## This Week's Focus (to 2027-01-08)

1. **System check on the whole repo** -- today's second booked job, still open. Work through the weekly review's cruft list.
2. **Ship the Blunderbook LinkedIn post**, by 01-08. Q1 Goal 3. Conversion-drills explanation and the setup questionnaire flow still owed first.
3. **Remind Naor Kanfi** (Enlight) the week of 01-05.
4. **Call Noam** (via Avigail, Markets Division) -- still unused since she gave the contact on 12-31.
5. **Sun 01-03 LinkedIn workshop**, registered. Closes Career Week.
6. **Watch the 01-15 Ministry of Finance deadline** -- still needs a contact before applying; Avigail's אגף החשב הכללי ask hasn't come back yet.
7. **Market reopens 01-05** per the 12-28 decision -- worth a check-in on OPC and Energix Project Finance (17 days silent) once it does.

**Explicitly not this week:** HoTake.

## Quick Links

**Active Projects:**
- [Job Search](projects/job-search/)
- [Chess / Blunderbook](projects/chess/)
- [Travel](projects/travel/)
- [HoTake / PLMS Hackathon](projects/plms-hackathon/) (parked)
- [Claude Code Lessons](projects/claude-code-lessons/)

**Archived (finished):**
- [Energy Program](archives/energy-program/)
- [University](archives/university/)

**Workflows & References:**
- [Trip Planning (Norway 2026)](projects/travel/norway-2026/tracker.md)
- [Equipment List](projects/travel/norway-2026/equipment-list.md)
- [Daily Routine](routine.md)
- [Current Priorities](context/current-priorities.md)
- [Job Tracker](projects/job-search/tracker.md)
