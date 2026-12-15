# Enlight, Performance Data Analyst: cover letter

> **NOT SENT. Role dropped by Omri 2026-12-15**, before applying, on the grounds that it is not in his field or his interest. That is the right call and the tracker explains why. Kept rather than deleted because two pieces of it are reusable for any data-adjacent application: the framing that concedes a credential gap in one sentence to spend the rest on an unusual requirement, and the data-quality incident in paragraph three.

Role: [Comeet 99.006](https://www.comeet.com/jobs/enlightenergy/99.006). Written in English because the posting is. If the form or the recruiter turns out to be Hebrew, say so and it gets translated rather than re-argued.

**The position this letter takes.** The posting asks for a B.Sc. in CS, Information Systems or Engineering and 2-3 years in analytics engineering. Omri has neither, and the CV shows that on its first line, so a letter that talks around it wastes the one chance to answer it. It also asks, unusually, for hands-on experience using AI tools for data analysis, coding, automation and agent-based workflows. Most people applying for an analytics engineering role will not have that. He does, and it is demonstrable rather than claimed. The letter spends its length there and concedes the rest in one sentence.

---

## Draft

Dear Enlight team,

I am applying for the Performance Data Analyst role.

I will be direct about the obvious gap: my degree is in Economics and Sustainability rather than Computer Science, and I have one year as an analyst rather than two or three in analytics engineering. What I want to put in front of you is the requirement most candidates for this role will not meet, which is hands-on use of AI tools to build data and automation workflows.

I build data pipelines with AI coding tools and ship them. The most developed is Blunderbook, a public, open-source analytics tool of seventeen Python modules: it pulls a user's full game history from a REST API, stores it in SQLite, runs a compute-heavy evaluation pass over every record, detects patterns across the archive, and generates the reports a user reads. It is MIT licensed and runs on other people's machines, not only mine. I have also built a working multi-agent system that routes events to specialist agents with timeout and fallback handling.

One experience from that work seems relevant to what this role actually involves. Testing Blunderbook on a clean machine, I found that an entire analysis stage was silently producing nothing: the data loaded, the downstream jobs ran without error, and one table was simply empty, so several reported metrics had no input. Reading the code had not revealed it. Running the pipeline end to end as a new user did. Data quality problems that announce themselves are the easy half.

On the domain, I spent a year as a policy analyst at a techno-economic consultancy with Israel's Ministry of Energy as end client, building NPV, payback and fiscal-cost models for the National Energy Efficiency Programme and writing the chapters delivered to the client. I am new to SCADA and metering data, but not to what generation economics mean or to the regulatory constraints the sector is working around.

Power BI and Azure I would be learning. Given what I have taught myself to build already, I am not concerned about that part, and I would rather say so plainly than imply otherwise.

I would welcome the chance to talk.

Omri Shamgar
[phone] | [email] | github.com/omrisham53-del/Blunderbook

---

## Why it says what it says

- **It names the gap in the first line of the body.** The degree mismatch is visible on the CV, so the reader will find it whether or not he raises it. Raising it first costs one sentence and buys the right to redirect; leaving it unsaid means the reader finds it after the pitch and discounts everything before it.
- **Blunderbook is described in their vocabulary, not chess vocabulary.** API ingestion, a store, a compute pass over every record, pattern detection, generated reports. Every one of those maps to a line in the posting. The word "chess" appears nowhere, because the subject is irrelevant and naming it invites the reader to file it as a hobby.
- **The bug story is the strongest paragraph and it is there on purpose.** Their posting names data quality and root-cause analysis as responsibilities. A real incident, found by running the thing rather than reading it, is evidence of the instinct they are screening for. It also quietly shows he tests his own work against a clean environment, which not everyone does.
- **The domain paragraph claims the right thing.** Not that he knows SCADA, which he does not, but that he knows what the numbers mean commercially. For a performance analyst at a generation company, that is the half that takes longer to teach.
- **Power BI and Azure are conceded rather than finessed.** Claiming tools he has not used is checkable in an interview and would cost more than the gap does.
- **No paragraph about passion for renewable energy.** His actual record carries that, and the stated enthusiasm adds nothing a reader believes.

**Still the right order.** This is the long shot and it stays behind both Energix roles. The letter makes it a stronger long shot, not a better-ranked one.
