#!/usr/bin/env python3
import argparse
import os
import re
import sys
from urllib.parse import urlparse

import requests


_ARXIV_ID_RE = re.compile(r"(?P<id>\d{4}\.\d{4,5})(v\d+)?$")


def _extract_arxiv_id(value: str) -> str:
    value = value.strip()
    m = _ARXIV_ID_RE.search(value)
    if m:
        return m.group("id")

    try:
        parsed = urlparse(value)
    except Exception:
        parsed = None

    if parsed and parsed.scheme in ("http", "https"):
        # https://arxiv.org/abs/2301.01234 or /pdf/2301.01234.pdf
        parts = [p for p in parsed.path.split("/") if p]
        if parts:
            tail = parts[-1]
            tail = tail.removesuffix(".pdf")
            m2 = _ARXIV_ID_RE.search(tail)
            if m2:
                return m2.group("id")

    raise SystemExit(f"Could not parse arXiv id from: {value!r}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Download an arXiv PDF by id or URL.")
    ap.add_argument("arxiv", help="arXiv id (e.g. 2301.01234) or arXiv URL")
    ap.add_argument(
        "--out",
        default=".",
        help="Output directory or output PDF path (default: current directory)",
    )
    ap.add_argument("--timeout", type=float, default=60.0, help="HTTP timeout seconds")
    args = ap.parse_args()

    arxiv_id = _extract_arxiv_id(args.arxiv)
    pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"

    out = os.path.abspath(args.out)
    if out.lower().endswith(".pdf"):
        out_path = out
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
    else:
        os.makedirs(out, exist_ok=True)
        out_path = os.path.join(out, f"{arxiv_id}.pdf")

    headers = {"User-Agent": "paper-reader-skill/1.0 (requests)"}
    with requests.get(pdf_url, stream=True, timeout=args.timeout, headers=headers) as r:
        r.raise_for_status()
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 256):
                if chunk:
                    f.write(chunk)

    sys.stdout.write(out_path + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
