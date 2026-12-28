# Market and Company Activity

**What this file is:** the half of the picture that has never been written down anywhere. Dated entries on what the sector is doing and what individual companies are doing, kept because a company whose valuation just moved on a regulatory question has an obvious use for someone who models regulatory questions, and because that argument is only available if somebody is tracking it.

**Created 2026-12-28.** Everything below this line existed only scattered in prose across `target-map.md`, `today.md` and `decisions/log.md` before today.

**Rules for this file:** newest first within each section. Every entry dated. **Say where it came from and whether it was verified**, because several entries here came from search snippets rather than primary sources and the difference matters when one of them ends up in a cover letter.

---

## Sector weather

### 2026-12-16: the Electricity Authority's four decisions

Source: EBN regulatory update, forwarded by Omri's father 12-23. Briefed 12-27.

**Two take effect 1 January 2027.** The structurally important one is the **competitive connection mechanism from 2028**, which replaces the grid-connection queue with allocation by tariff bid. That is the direct answer to the constraint Omri's seminar paper modelled: roughly 27,000 MW of connection requests against a 140-day freeze, resolved administratively by queue, now to be resolved by price.

Net system cost is about **₪140M a year**, which is a real number but not a shock. Noted because an earlier read of mine overstated the price effect and was corrected.

**Storage consequence**, which Omri derived himself from the Authority's defensive phrasing on the alpha parameter, correctly: the mechanism changes the economics of co-located storage.

**Why it matters for the search:** this is the single most useful talking point available for any renewables developer, IPP, advisory firm or data-centre employer right now. Every one of them is reorganising around it, and he has already modelled the problem it solves.

### 2026-12-13: equities down, deals heavy

Source: search snippets, **not primary**. Treat the figures as directional.

Two things true at once, and both matter:

- **Israeli renewable energy equities fell hard**, roughly 30% at one point, with green energy stocks dropping specifically on fears that industry benefits would be discontinued. Shikun & Binui Energy swung to a loss in 2025. That is a real hiring headwind.
- **Deal activity is heavy.** Doral and Meshek signed roughly ₪950M of green electricity supply to Fattal and Ashtrom. Melisron is buying Green Electric for about ₪1B. Teralight reportedly in talks to be acquired by Ofer Yanai for over ₪600M.

**Read:** the sector is transacting while its equities are nervous, so the large players are probably still hiring, but it is worth checking rather than assuming.

**And the angle in it:** the share-price drop was driven by *a policy-benefit change*. That is precisely what he spent a year modelling. A company whose valuation just moved on a regulatory question has an obvious use for someone who can model regulatory questions. Real talking point, not a stretch.

---

## Company activity

### Data centres: four independent staffing signals

The pattern that makes the seminar paper a timing advantage rather than a credential. A public renewables developer and a policy research institute began staffing into the exact topic of a July paper before either signal existed.

| Date | Company | Signal |
|---|---|---|
| 2026-12-28 | **Eight segments, ~70 companies** | Sector market map received and mapped into [directions.md](directions.md) direction 5. Confirms that renewables (Nofar, Enlight, Doral), infrastructure capital (the insurers, IIF, the five Israeli banks) and the grid bodies (Noga, IEC, Electricity Authority) are all active in this field. Confidential columns excluded |
| 2026-12-27 | **Altura** | Their own site names **דאטה סנטרס** among project areas, alongside solar. Went into the cover letter on Omri's call |
| 2026-12-13 | **Enlight** | Board carries "PMO - AI Data Center" and "Senior Data Center Engineer", both Israel |
| 2026-12-13 | **Israel Democracy Institute** | Erez Sommer, who heads the Climate Project: the institute is entering the data-centre subject "in the coming months", and passed Omri's approach to his superiors |

### 2026-12-27: Altura's client book

Verified from their own site. "חברות האנרגיה והתשתיות המובילות בישראל" plus institutional bodies. This is what makes them pass the diverse-client-book test, and it is the model for screening every other firm in direction 1.

Two application tracks exist for the same role, a **student** track (`שנה ג׳`, mandatory, which a graduate fails) and a **graduate** track (BA, 80 average). Worth remembering as a general lesson: which copy of an ad you read can decide whether a role looks disqualifying.

### 2026-12-15: Enlight and Energix role shapes

Not company activity exactly, but role-shape intelligence worth keeping. Enlight's Performance Data Analyst is a data-engineering seat asking for a B.Sc. in CS or Engineering. Energix FP&A is pitched mid-senior at minimum 3 years. Both were dropped before applying. The useful generalisation: **inside one renewables company, role shapes vary from feed-the-model to own-and-present, so the employer is never the unit of assessment.**

---

## Hiring-market mechanics

Things that are true about *how* this market hires, as opposed to what it is doing.

- **The Israeli market goes quiet the last week of December and reopens the first week of January.** Direct consequence: 12-28 to 01-04 is the wrong week for application volume and the right week for mapping and connections.
- **Public-sector and regulator roles advertise as מכרזים with hard closing dates**, not rolling listings. Bank of Israel nearly slipped past on its own deadline, which was the day it was found. These need a standing weekly check.
- **Energy, consulting and regulation roles are advertised in Hebrew on Israeli boards.** English searches on LinkedIn and Glassdoor surface mostly senior roles at these firms, or nothing. This is the 12-13 channel finding and it compounds the no-interviews diagnosis: he was competing in the one market where his energy background counts for least.
- **Some Israeli boards never expire a listing.** Nofar's posting serves HTTP 200 with no banner while the page itself says `לפני 3 שנים`. Hence the STALE check in `scripts/verify_posting.py`.
- **Israeli economics departments circulate roles to their own graduates**, largely invisible to public search. OPC #1267 came off TAU's alumni board.

---

## Open: what keeps this file current

**Unresolved as of 2026-12-28, needs Omri's call.** A trends file with no feed goes stale in a fortnight, and a stale one is worse than none because it gets quoted. Candidate mechanisms, not yet chosen:

1. **Fold it into the existing Friday `/weekly-review` cloud routine**, which already runs and already writes reports. Lowest marginal cost; the honest risk is that those reports have a track record of not being read.
2. **A dedicated scheduled routine** that pulls Israeli energy and regulatory news weekly and appends here.
3. **Manual, fed by what Omri reads and what his father forwards.** His father is already the single best source on this list, having supplied the Electricity Authority update and the data-centre table inside six days.

Option 3 is already happening whether or not it is chosen. The question is whether anything automated sits alongside it.
