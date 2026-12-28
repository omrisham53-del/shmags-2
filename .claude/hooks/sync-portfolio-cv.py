r"""Stop hook: keep the CV inside portfolio-2.0 matching the latest Canva export.

Omri maintains his CV in Canva and exports a variant per application into
c:\u05e2מרי\u05e2בודה\CV. The portfolio embeds its own copy inside an artifact
bundle, so the two drift silently: a stale MoonActive-era CV sat on the live
site for three weeks while the portfolio URL was going into job applications.

Watched Downloads until 2026-12-28. Moved to the CV folder after an export
with a new GPA line and a new Hebrew language line went straight there,
leaving the portfolio publishing a two-week-old CV with neither.

This runs after every response. It is a no-op unless the export has actually
changed, in which case it swaps the embedded copy and pushes.

Deliberately matches only *CV-Energy*.pdf. The CV folder holds several
variants (Altura, BOI, an Excel/Taglit version weighted for leadership, old
MoonActive exports), and publishing the wrong one is worse than publishing
nothing.
Change CV_GLOB if the portfolio should track a different variant.
"""

import glob
import hashlib
import io
import json
import os
import re
import subprocess
import sys

CV_GLOB = os.environ.get("CV_SYNC_GLOB") or r"c:\עמרי\עבודה\CV\*CV-Energy*.pdf"
PORTFOLIO = os.environ.get("CV_SYNC_PORTFOLIO") or r"c:\עמרי\portfolio-2.0"
PROJECT = os.environ.get("CLAUDE_PROJECT_DIR") or r"c:\עמרי\Shmags 2"
UPDATER = os.path.join(PROJECT, "scripts", "update_portfolio_cv.py")
STATE = os.environ.get("CV_SYNC_STATE") or os.path.join(PROJECT, ".claude", "hooks", ".cv-sync-state")
DRY_RUN = bool(os.environ.get("CV_SYNC_DRY_RUN"))


def quiet_exit():
    sys.exit(0)


def main():
    matches = glob.glob(CV_GLOB)
    if not matches:
        quiet_exit()
    source = max(matches, key=os.path.getmtime)

    try:
        pdf = io.open(source, "rb").read()
    except OSError:
        quiet_exit()
    if pdf[:5] != b"%PDF-":
        quiet_exit()

    digest = hashlib.sha256(pdf).hexdigest()

    # Cheap path: this exact export was already synced.
    if os.path.exists(STATE):
        try:
            if io.open(STATE, encoding="utf-8").read().strip() == digest:
                quiet_exit()
        except OSError:
            pass

    index = os.path.join(PORTFOLIO, "index.html")
    if not (os.path.exists(index) and os.path.exists(UPDATER)):
        quiet_exit()

    # Is the embedded copy already this file? Only now pay for the big read.
    try:
        import base64

        html = io.open(index, encoding="utf-8", newline="").read()
        manifest = json.loads(
            re.search(r'<script type="__bundler/manifest"[^>]*>(.*?)</script>', html, re.S).group(1)
        )
        ext = json.loads(
            re.search(r'<script type="__bundler/ext_resources"[^>]*>(.*?)</script>', html, re.S).group(1)
        )
        uuid = next(e["uuid"] for e in ext if e["id"] == "cv")
        embedded = base64.b64decode(manifest[uuid]["data"])
    except Exception:
        quiet_exit()

    if embedded == pdf:
        io.open(STATE, "w", encoding="utf-8").write(digest)
        quiet_exit()

    cmd = [sys.executable, UPDATER, source, "--repo", PORTFOLIO]
    if not DRY_RUN:
        cmd.append("--commit")
    # encoding is explicit: this box decodes subprocess output as cp1255 by
    # default, and the updater prints a Hebrew path, which killed the reader
    # thread and silently lost stderr (found 2026-12-28).
    result = subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=PROJECT
    )

    name = os.path.basename(source)
    if result.returncode == 0:
        # Never record a dry run as synced. Doing so made the next real run
        # short-circuit on the cheap-path check and leave the live site stale,
        # which is the exact failure this hook exists to prevent (2026-12-28).
        if not DRY_RUN:
            io.open(STATE, "w", encoding="utf-8").write(digest)
        pushed = "swapped locally (dry run, not pushed)" if DRY_RUN else "updated and pushed; Vercel will redeploy"
        msg = f"Portfolio CV {pushed}: now {name} ({len(embedded):,} -> {len(pdf):,} bytes)."
    else:
        tail = (result.stderr or result.stdout or "").strip().splitlines()
        msg = (
            f"Portfolio CV is out of date ({name} differs from the embedded copy) "
            f"and the automatic update failed: {tail[-1] if tail else 'unknown error'}"
        )

    print(json.dumps({"systemMessage": msg}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # A Stop hook must never break the session over a convenience sync.
        sys.exit(0)
