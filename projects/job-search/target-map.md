> **SUPERSEDED 2026-12-28 by [directions.md](directions.md).** Kept as a record rather than deleted, in line with how this repo handles superseded plans. Two things in it were wrong and are corrected in the replacement: it marked Tier 1 (economic consultancies) as RULED OUT when only BDO and KPMG were ruled out, and it described Nofar Energy as both the single best-matched role found anywhere and STALE in the same file. Its channel findings and the Nofar role text survive into `directions.md` and `market.md`.

# Target Map (Phase 2)

**Built 2026-12-12.** Real employers and real role titles for the direction settled in [career-direction.md](career-direction.md). Ordered by that direction's own priorities: Fit first (does the seat own and present its output), then energy domain, then modelling depth.

**What is verified and what is not.** The companies, practices, people and role titles below were checked against the organisations' own sites and job aggregators on 2026-12-12. **Whether any given posting is still open was not verified** and has to be checked live before applying. Treat this as a map of where to look, not a list of current vacancies.

---

## VERIFIED STATUS, 2026-12-13 (Omri checked every one of these himself)

My first two passes put postings on this list from search snippets. Three of them were not real. Omri checked each company directly and this table is his result, not mine.

| Employer | Status | Action |
|---|---|---|
| **OPC Energy** | **LIVE** -- economist/analyst, business development | **Apply.** Closest match to what he actually did |
| **Enlight** | **LIVE: Performance Data Analyst only.** Project Finance Analyst is not open | **Apply** to the one live role |
| **Energix** | **LIVE: two relevant roles on LinkedIn** | **Apply to both** |
| **Doral Energy** | No open positions | Send a general approach for a role in his field |
| **Ellomay** | No openings | Message Reichman graduates in key roles there, via LinkedIn |
| **Shikun & Binui Energy** | Nothing relevant | Drop for now |
| **Nofar Energy** | **STALE.** The posting is ~3 years old | Not applicable, but see the note below -- the role text is still useful |
| **BDO, KPMG** | Ruled out by Omri | Do not re-propose |
| Boutique energy consultancy (AllJobs 8433015) | **DEAD.** HTTP 410, employer-marked inactive, dated 15/01/2026 | Gone |

**Four to apply to: OPC, Enlight (Performance Data Analyst), and the two at Energix.** Two to approach without a posting: Doral and Ellomay.

### The verification gap, and the fix

Omri's correction: *"I think it would be best if you could check yourself before giving me a job posting, for example, by taking a screenshot of the page you linked and seeing if it's actually live."* Fair. Built `scripts/verify_posting.py`, which loads a URL in a real browser, follows redirects, screenshots it, and reports three different failure modes:

- **DEAD** -- HTTP 4xx, or a Hebrew/English expiry banner. Caught AllJobs 8433015 at HTTP 410 with `סומנה ע"י המעסיק כלא אקטואלית`.
- **STALE** -- the page states its own age and it is over 90 days. This check only exists because the first version passed Nofar's posting as LIVE: it serves HTTP 200 with no expiry banner while the page itself says `לפני 3 שנים`. Some Israeli boards never expire a listing, so status and banners are not enough.
- **SUSPECT** -- a weak marker only.

**Standing rule: no posting goes on a list until it has been through that script.**

### Why Nofar's stale posting is still worth keeping

The text is the best available description of what an Israeli energy-company economist role actually asks for, and it is worth mirroring in the CV and recognising in live postings. The role was: build the company's financial forecasts; build and maintain project-finance models in Excel and run financing scenarios; collect data from across the company; run sensitivity analysis; **work with company management presenting the models and their results**; interface with legal, engineering and business development.

That bolded line is the own-and-present criterion appearing verbatim in a real Israeli energy job description, which is good evidence the criterion describes a real category of role rather than a thing invented in a brainstorm.

Requirements were: BA in economics, business, accounting, maths or computer science (mandatory); master's an advantage; at least a year in financial modelling a significant advantage; **Excel expertise or strong programming ability, mandatory**; high-level English. Offices in Kfar Saba or Ashdod, not Tel Aviv.

Worth noting Omri clears every mandatory requirement on that list, including the programming one, which is the Blunderbook argument in a sentence.

### Why the Big Four are out, in Omri's words

*"They are known to be very demanding, especially from their junior workers, and I don't think that's the right fit for me to develop a career path."*

This resolves the puzzle flagged earlier, where consultancy ranked first on Fit and he rejected it. The objection is not to consultancy work, it is to **Big Four working conditions for juniors**. Those are different claims, and the distinction leaves smaller and mid-sized economic consultancies genuinely open rather than ruled out with them. Not pushed, just not closed by this answer.

## The channel finding

## The channel finding (2026-12-13), which matters more than any single posting

**Omri has been searching on the wrong boards.** The nine closed applications were all tech and gaming companies, the kind that advertise in English on LinkedIn and Glassdoor. Searching for the roles this direction actually targets turns up something different: the energy, consulting and regulation roles are advertised **in Hebrew, on Israeli job boards** -- AllJobs, JobMaster, JobNet, Indeed Israel, Jobify, svt.jobs. English searches on LinkedIn and Glassdoor mostly surface senior roles at these firms, or nothing at all.

So this is not only a targeting problem, it is a **channel** problem, and it compounds the no-interviews diagnosis: he was competing in the one market where his energy background counts for least, through the one channel where the roles that value it do not appear.

**Practical consequence: search in Hebrew, on Israeli boards, from here on.** Useful query terms: `כלכלן אנליסט`, `אנליסט אנרגיה מתחדשת`, `כלכלה ורגולציה`, `ייעוץ כלכלי`, `מודלים פיננסיים`, `כלכלן מתחיל`.

Boards that actually carry these roles: **AllJobs, drushim.co.il, JobMaster, JobNet, jobhunt.co.il, Jobify, svt.jobs, Indeed Israel.**

### A second channel, and he has privileged access to it

The OPC business-development economist role was found on **Tel Aviv University's economics department alumni job board** (`econ.tau.ac.il`, under the alumni job-offers section). Israeli economics departments circulate exactly these roles to their own graduates, and those listings are largely invisible to public job search.

**Confirmed 2026-12-13: Reichman's career centre exists and Omri rates it.** His words: *"I looked at the career center at reichman and it's amazing. There is also an option for consultation and help finding jobs."*

So this is now a live channel, not a hypothesis, and it offers more than listings: **consultation and active help finding roles**. For someone whose diagnosed problem is targeting and legibility rather than interview performance, a careers adviser who places graduates into the Israeli market every year is worth more than another ten applications. Book it.

The OPC role was not on it, so it does not replace searching the boards. Use both.

---

## Tier 1: economic consultancies -- RULED OUT by Omri 2026-12-13

**BDO and KPMG: "not interesting to me."** Dropped. Do not re-propose them.

This is worth recording rather than just deleting, because consultancies were ranked **first** on this map by the Fit logic from the direction session, and Omri has now overruled that ranking directly. Either the Fit inference was wrong, or something about consultancy specifically outweighs it. Not re-litigated here, but it is the kind of thing the Probably Good advising call is well placed to probe, since "consultancy should fit you best on paper and you do not want it" is exactly the sort of gap an outside advisor is useful for.

**The boutique energy-consultancy posting is dead.** AllJobs 8433015 is marked by the employer as no longer current and is dated 15/01/2026, roughly eleven months old, and it was a staffing-agency listing rather than the firm itself. I presented it as the best live find without checking either its date or its status, because search snippets carry neither. **Standing rule from here: confirm a posting's date and status before putting it on a list.**

## Tier 1b: the think tank (Omri asked for a preview of this specifically)

### Israel Democracy Institute, Climate Change Project

Sits inside IDI's **Center for Governance and the Economy**. This is a research institute, not a consultancy, so the work is public-facing policy research rather than client work.

**Who is actually there**, which tells you what the seat looks like:

| Person | Role |
|---|---|
| Daphna Aviram-Nitzan | Director of the Center for Governance and the Economy; leads the Climate Change Project; also directs the Eli Hurvitz Conference on Economy and Society |
| Erez Sommer | Heads the Climate Change Project |
| Prof. Nathan Sussman | Professor of Economics, Senior Visiting Research Fellow; leads the **macroeconomic** research and the "Israel 2050: Climate Crisis Preparedness" project |
| Jonathan Bezalel | Senior Researcher, economist: public policy, behavioural economics, decision-making under uncertainty |
| Iddo Katoshevski | Researcher, Economic Reform Program **and** Climate Change Project, working on **environmental and climate economics** |
| Prof. Ruslana Rachel Palatnik | Guest Researcher; senior researcher at the Natural Resources and Environmental Research Center, University of Haifa |

**The role to aim at is Katoshevski's shape:** researcher on environmental and climate economics, attached to both the climate project and the broader economic-reform programme. That is a junior-to-mid research seat, not a directorship, and it is the realistic entry point.

**Why it scores well on the settled direction:**

- **Fit is the highest of any employer on this map.** The output *is* the published argument. Researchers there write reports, brief policymakers, appear on panels and podcasts, and the institute's whole purpose is persuading government to act. IDI even publishes a podcast episode on carbon pricing in Israel ("Red Is the New Green"), which is the same subject Omri's own grants chapter was built around.
- **Direct continuity with his actual work.** His EcoTraders chapters were carbon-tax-adjacent industrial support instruments; his seminar paper was data-centre energy sourcing. Sussman's macroeconomic climate-preparedness project and Katoshevski's climate economics are the same conversation.
- **Credibility per year is high.** A published IDI report carries his name in a way a consultancy deliverable for a client never will, which matters for the career-capital route.

**The honest downsides, and they are real given a tight runway:**

- **Think-tank pay is the lowest of any tier here**, usually well below both consultancies and private-sector energy.
- **Research institutes hire rarely and in small numbers.** There may simply be no open seat, and no graduate intake to apply into.
- **Most researchers listed hold or are completing advanced degrees**, several are professors. A BA with one part-time analyst role is a stretch for a research seat, though Katoshevski's title suggests the junior rung exists.
- **It is the purest "direct work" employer on the map**, which Q1 explicitly made the secondary route rather than the lead.

**How to approach it, since there may be no posting:** this is the clearest case on the map for outreach over applications. Email Erez Sommer or Iddo Katoshevski with a specific question about their climate-economics work, referencing his own carbon-tax instrument analysis. Per the Probably Good method, that is testing the hypothesis rather than applying blind, and it costs one email.

- Project page: https://en.idi.org.il/centers/1156/36455
- Parent centre: https://en.idi.org.il/centers/1156
- Experts directory: https://en.idi.org.il/about/experts/

---

## Tier 2: renewables and energy firms -- now the lead tier

With consultancies out, this is where the search actually lives. Researched properly on 2026-12-13 rather than named from memory.

### Nofar Energy -- the single best-matched role found anywhere

**`כלכלנ/ית מתחיל/ה`, an explicitly entry-level economist**, in the finance and risk management department. Listed on jobhunt.co.il; company page at https://www.drushim.co.il/דרושים-2299440-נופר-אנרגיה/

Why this is the strongest lead on the map:

- **The title says entry-level.** Nothing else found says that. Against a profile whose single biggest friction is "no full-time experience," a posting that advertises for a beginner is worth more than a better-fitting role that wants three years.
- Requirements, from the company's comparable listings: a BA in economics, industrial engineering and management, or another analytical field; **1-3 years** as a trading, financial or data analyst; strong Excel **and BI tools**. His year at EcoTraders sits at the bottom of that band, which is in range for a posting that calls itself entry-level.
- **The BI requirement serves the data half of the direction.** Not SQL exactly, but the same move away from Excel-only.
- The company is TASE-listed, global, solar and storage, and describes itself as in an accelerated growth phase, which is where junior seats come from.

Nofar also has an **analyst for global business activities** and an **analyst role building financial models and running economic feasibility analysis**. Three live openings at one company is a strong signal.

### OPC Energy -- the best shape-match

**`כלכלן/אנליסט` in the Business Development department.** Wants background in economic analysis, infrastructure projects and project financing, strong analytical skills, and English.

That is almost a transcription of his EcoTraders work, and **business development is a presenting seat rather than a back-room modelling one**, which is the criterion the direction says matters most. OPC also runs trading-analyst roles, which want energy or gas sector experience.

OPC is a larger, more structured electricity producer than the pure renewables players, which usually means a better-defined junior ladder.

### Energix

Company page on JobNet: https://www.jobnet.co.il/jobs?companyid=17182 -- confirmed to exist, no specific role pulled yet. Check directly.

### Checked and found nothing, or complicated

- **Doral Energy** (about ₪13B market cap), **Shikun & Binui Energy**, **Meshek Energy**, **Ellomay**: no job listings surfaced in this pass. Their own careers pages need checking directly; absence from aggregators is not absence of roles.
- **Teralight**: reportedly in talks to be acquired by Ofer Yanai for over ₪600M. Live M&A usually freezes hiring. Deprioritise.
- **Enlight**: covered above. Performance Data Analyst and Project Finance Analyst, which Omri is taking himself.

### Sector weather, stated honestly

Two things are true at once and both matter. **Israeli renewable energy equities have fallen hard**, roughly 30% at one point, and green energy stocks dropped specifically on fears that industry benefits would be discontinued; Shikun & Binui Energy swung to a loss in 2025. That is a real hiring headwind. **But deal activity is heavy**: Doral and Meshek signed roughly ₪950M of green electricity supply to Fattal and Ashtrom, and Melisron is buying Green Electric for about ₪1B.

Read: the sector is transacting even while its equities are nervous, so the big players are probably still hiring, but it is worth checking rather than assuming.

**And there is an angle in it.** The share-price drop was driven by *a policy-benefit change*, which is precisely the thing Omri spent a year modelling. A company whose valuation just moved on a regulatory question has an obvious use for someone who can model regulatory questions. That is a real talking point for an interview or a cold email, not a stretch.

## Tier 3: climatech companies

- **`climatechjobsboard.com`** -- a dedicated Israeli climatech and cleantech board, roughly **147 open roles** across the sector as of October 2026. The single highest-volume starting point on this map. Filter for analyst, strategy, BizOps and commercial titles.

Faster-moving than the tiers above and more likely to touch a real data stack. Less modelling-pure, and startup roles are less structured, which cuts both ways for someone who wants a ladder.

---

## Tier 4: strong modelling roles outside energy

A real part of the search, not a fallback, per Q3 and the tight runway. Not yet mapped. Note the six-item exclusion list in `job_search_preferences` stands unchanged by Omri's call on 2026-12-12 (FinTech, HealthTech, defence, Playtika, Wix, monday.com), so this tier is narrower than it first appears.

---

## Tier 5: energy project finance and infrastructure investment

Apply opportunistically only. Demoted because it is the most modelling-pure and least presenting of the options, so it scores worst on the heaviest-weighted factor, and it is the hardest tier to enter without full-time experience. Note that BDO's Project Finance department puts a version of this inside a Tier 1 employer, which is the efficient way to get exposure to it.

---

## Immediate next steps

**Apply (four verified live roles):**

1. **OPC Energy** -- economist/analyst, business development
2. **Enlight** -- Performance Data Analyst
3. **Energix** -- both relevant LinkedIn roles

**Approach without a posting:**

4. **Doral Energy** -- general approach for a role in his field
5. **Ellomay** -- LinkedIn messages to Reichman graduates in key roles there

**Channels:**

6. **Book the Reichman career centre consultation.** Highest-leverage single item: active placement help aimed at exactly the diagnosed problem
7. Keep searching the Hebrew boards, and run every posting through `scripts/verify_posting.py` before it lands on this list

**Before any of the above goes out:** the CV edits in `cv-edits-2026-12-13.md` need pasting into Canva, since all five approaches attach it.
