"""Verify that a job posting URL is actually live before it goes on a target list.

Built 2026-12-13 after three postings on the first target map turned out to be
dead, unfindable, or not actually open. Search-result snippets carry neither a
posting's date nor its status, so a snippet is not evidence that a job exists.

Loads each URL in a real browser (Playwright/Chromium), waits for client-side
rendering, and reports:
  - final URL after redirects, and the HTTP status
  - page title
  - whether any known expired/removed marker appears, in Hebrew or English
  - HOW OLD the posting says it is
  - a screenshot, so the page can be eyeballed rather than trusted

The age check exists because status and markers are not enough. A Nofar Energy
posting served HTTP 200 with no expiry banner and passed the first version of
this script, while the page itself said "לפני 3 שנים" (three years ago). Some
Israeli boards never expire a listing. Anything older than STALE_DAYS is
reported as STALE, which is a different failure from DEAD and just as useless.

Usage:
    python verify_posting.py URL [URL ...]
    python verify_posting.py --out shots/ URL

Exit code is non-zero if any URL looks dead, so this can gate a list.
"""

import argparse
import pathlib
import re
import sys

# Markers that mean "this posting is gone". The Hebrew ones matter most: Israeli
# boards keep dead postings reachable at their original URL with a banner, so a
# 200 response proves nothing on its own.
DEAD_MARKERS = [
    "סומנה ע\"י המעסיק כלא אקטואלית",
    "סומנה על ידי המעסיק כלא אקטואלית",
    "משרה זו אינה פעילה",
    "המשרה אינה פעילה",
    "המשרה הוסרה",
    "לא נמצאו משרות",
    "המשרה פורסמה",  # weak on its own; only counts with a stale date, see below
    "no longer accepting applications",
    "this job is no longer available",
    "position has been filled",
    "job not found",
    "posting is closed",
    "expired",
]

# Treated as dead only alongside another signal, too generic alone.
WEAK_MARKERS = {"expired", "המשרה פורסמה"}

DATE_RE = re.compile(r"\b(\d{1,2})[/.](\d{1,2})[/.](20\d\d)\b")

STALE_DAYS = 90

# "posted X ago" in both languages. Hebrew boards use these constantly and they
# are the only age signal on pages that never expire a listing.
AGE_PATTERNS = [
    (re.compile(r"לפני\s+(\d+)\s+(ימים|יום)"), 1),
    (re.compile(r"לפני\s+(\d+)\s+(שבועות|שבוע)"), 7),
    (re.compile(r"לפני\s+(\d+)\s+(חודשים|חודש)"), 30),
    (re.compile(r"לפני\s+(\d+)\s+(שנים|שנה)"), 365),
    (re.compile(r"(\d+)\s+days?\s+ago", re.I), 1),
    (re.compile(r"(\d+)\s+weeks?\s+ago", re.I), 7),
    (re.compile(r"(\d+)\s+months?\s+ago", re.I), 30),
    (re.compile(r"(\d+)\s+years?\s+ago", re.I), 365),
]
# Singular forms with no number: "לפני שנה", "a year ago".
AGE_BARE = [
    (re.compile(r"לפני\s+חודש(?!\s*\d)"), 30),
    (re.compile(r"לפני\s+שנה(?!\s*\d)"), 365),
    (re.compile(r"\ba (month|year) ago", re.I), None),
]


def posting_age_days(body):
    """Largest age the page claims, in days, or None if it says nothing."""
    best = None
    for rx, mult in AGE_PATTERNS:
        for m in rx.finditer(body):
            try:
                days = int(m.group(1)) * mult
            except (ValueError, IndexError):
                continue
            if best is None or days > best:
                best = days
    if best is None:
        for rx, mult in AGE_BARE:
            m = rx.search(body)
            if m:
                days = mult if mult else (365 if "year" in m.group(0).lower() else 30)
                best = days if best is None else max(best, days)
    return best


def check(page, url, shot_dir, idx):
    result = {"url": url, "status": None, "final_url": None, "title": None,
              "dead_markers": [], "dates": [], "age_days": None,
              "shot": None, "error": None}
    try:
        resp = page.goto(url, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(3500)  # let client-rendered boards paint
        result["status"] = resp.status if resp else None
        result["final_url"] = page.url
        result["title"] = (page.title() or "").strip()
        body = page.inner_text("body")
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
        return result

    low = body.lower()
    for m in DEAD_MARKERS:
        if m in body or m.lower() in low:
            result["dead_markers"].append(m)

    # Dates on the page, useful for spotting an 11-month-old listing.
    result["dates"] = sorted(set("/".join(g) for g in DATE_RE.findall(body)))[:6]
    result["age_days"] = posting_age_days(body)

    if shot_dir:
        shot_dir.mkdir(parents=True, exist_ok=True)
        path = shot_dir / f"posting_{idx:02d}.png"
        try:
            page.screenshot(path=str(path), full_page=False)
            result["shot"] = str(path)
        except Exception:
            pass
    return result


def verdict(r):
    if r["error"]:
        return "ERROR"
    if r["status"] and r["status"] >= 400:
        return "DEAD"
    strong = [m for m in r["dead_markers"] if m not in WEAK_MARKERS]
    if strong:
        return "DEAD"
    if r["dead_markers"]:
        return "SUSPECT"
    if r["age_days"] is not None and r["age_days"] > STALE_DAYS:
        return "STALE"
    return "LIVE"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out", default=None, help="directory for screenshots")
    args = ap.parse_args()

    from playwright.sync_api import sync_playwright

    shot_dir = pathlib.Path(args.out) if args.out else None
    bad = 0

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(
            locale="he-IL",
            user_agent=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) "
                        "Chrome/122.0 Safari/537.36"),
            viewport={"width": 1400, "height": 1000},
        )
        page = ctx.new_page()
        for i, url in enumerate(args.urls, 1):
            r = check(page, url, shot_dir, i)
            v = verdict(r)
            if v != "LIVE":
                bad += 1
            print(f"\n[{v}] {url}")
            if r["error"]:
                print(f"  error: {r['error']}")
                continue
            print(f"  status: {r['status']}  final: {r['final_url']}")
            print(f"  title : {r['title'][:120]}")
            if r["dead_markers"]:
                print(f"  dead  : {r['dead_markers']}")
            if r["age_days"] is not None:
                print(f"  age   : ~{r['age_days']} days as stated on the page")
            if r["dates"]:
                print(f"  dates : {r['dates']}")
            if r["shot"]:
                print(f"  shot  : {r['shot']}")
        browser.close()

    print(f"\n{len(args.urls)} checked, {bad} not clearly live")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
