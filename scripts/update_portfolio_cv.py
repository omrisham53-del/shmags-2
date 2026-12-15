"""Swap a downloadable asset inside portfolio-2.0 without hand-editing the bundle.

portfolio-2.0 is a Claude Artifact exported as one self-contained HTML file. The
CV and the reference letter live inside it as base64 blobs in a `__bundler/manifest`
script tag, keyed by UUID, with a small `__bundler/ext_resources` array mapping
friendly ids ("cv", "referenceLetter") to those UUIDs. Updating the CV by hand means
decoding the manifest, finding the right UUID and re-encoding, which is slow and easy
to get wrong. This does it in one command and verifies nothing else moved.

Usage
-----
    python scripts/update_portfolio_cv.py "C:/Users/User/Downloads/Omri shamgar CV-Energy.pdf"
    python scripts/update_portfolio_cv.py <pdf> --resource referenceLetter
    python scripts/update_portfolio_cv.py <pdf> --commit

Verifies before writing: the file is a real PDF, the friendly id exists, and every
other resource plus the page template comes out byte-identical.
"""

import argparse
import base64
import gzip
import io
import json
import re
import subprocess
import sys

DEFAULT_REPO = r"c:\עמרי\portfolio-2.0"
MANIFEST_RE = r'(<script type="__bundler/manifest"[^>]*>)(.*?)(</script>)'
EXT_RE = r'(<script type="__bundler/ext_resources"[^>]*>)(.*?)(</script>)'
TEMPLATE_RE = r'<script type="__bundler/template"[^>]*>(.*?)</script>'


def decode(entry):
    raw = base64.b64decode(entry["data"])
    return gzip.decompress(raw) if entry.get("compressed") else raw


def splice(text, match, payload):
    """Replace a script tag's body, preserving the whitespace that wrapped it."""
    raw = match.group(2)
    lead = raw[: len(raw) - len(raw.lstrip())]
    tail = raw[len(raw.rstrip()) :]
    return text[: match.start(2)] + lead + payload + tail + text[match.end(2) :]


def main():
    ap = argparse.ArgumentParser(description="Update a downloadable asset inside portfolio-2.0.")
    ap.add_argument("pdf", help="Path to the new PDF")
    ap.add_argument("--resource", default="cv", help="Friendly id to replace (default: cv)")
    ap.add_argument("--repo", default=DEFAULT_REPO, help="portfolio-2.0 checkout")
    ap.add_argument("--commit", action="store_true", help="git commit and push when done")
    args = ap.parse_args()

    pdf = io.open(args.pdf, "rb").read()
    if pdf[:5] != b"%PDF-":
        sys.exit(f"Not a PDF: {args.pdf}")
    if len(pdf) > 4_000_000:
        sys.exit(f"Refusing to embed {len(pdf)/1e6:.1f}MB; the whole page would bloat.")

    index = args.repo.rstrip("\\/") + "\\index.html"
    html = io.open(index, encoding="utf-8", newline="").read()

    m_man = re.search(MANIFEST_RE, html, re.S)
    m_ext = re.search(EXT_RE, html, re.S)
    if not (m_man and m_ext):
        sys.exit("Could not find the bundler script tags; is this really an artifact export?")

    manifest = json.loads(m_man.group(2))
    ext = json.loads(m_ext.group(2))
    before_template = re.search(TEMPLATE_RE, html, re.S).group(1)

    hit = next((e for e in ext if e["id"] == args.resource), None)
    if hit is None:
        sys.exit(f"No resource named '{args.resource}'. Known: {[e['id'] for e in ext]}")
    uuid = hit["uuid"]

    old_len = len(decode(manifest[uuid]))
    untouched = {k: decode(v) for k, v in manifest.items() if k != uuid}

    manifest[uuid] = {
        "mime": "application/pdf",
        "compressed": False,
        "data": base64.b64encode(pdf).decode("ascii"),
    }

    out = splice(html, m_man, json.dumps(manifest, ensure_ascii=False, separators=(", ", ": ")))

    # re-verify against what we are about to write, not against what we intended
    check_man = json.loads(re.search(MANIFEST_RE, out, re.S).group(2))
    assert decode(check_man[uuid]) == pdf, "asset did not round-trip"
    for k, original in untouched.items():
        assert decode(check_man[k]) == original, f"resource {k} changed unexpectedly"
    assert re.search(TEMPLATE_RE, out, re.S).group(1) == before_template, "template changed"

    io.open(index, "w", encoding="utf-8", newline="").write(out)

    print(f"Replaced '{args.resource}' in {index}")
    print(f"  {old_len:,} bytes -> {len(pdf):,} bytes")
    print(f"  {len(untouched)} other resources verified unchanged, template unchanged")

    if args.commit:
        msg = f"Update the {args.resource} in the portfolio bundle"
        for cmd in (
            ["git", "add", "index.html"],
            ["git", "-c", "core.safecrlf=false", "commit", "-q", "-m", msg],
            ["git", "push", "-q", "origin", "HEAD"],
        ):
            r = subprocess.run(cmd, cwd=args.repo, capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit(f"git step failed: {' '.join(cmd)}\n{r.stderr}")
        print("  committed and pushed")
    else:
        print("  not committed; re-run with --commit, or commit by hand")


if __name__ == "__main__":
    main()
