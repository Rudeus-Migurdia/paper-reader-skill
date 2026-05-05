#!/usr/bin/env python3
import argparse
import sys
from urllib.parse import quote

import requests


def main() -> int:
    ap = argparse.ArgumentParser(description="Fetch BibTeX for a DOI via Crossref.")
    ap.add_argument("doi", help="DOI (e.g. 10.1145/1234567.8901234)")
    ap.add_argument("--timeout", type=float, default=30.0, help="HTTP timeout seconds")
    args = ap.parse_args()

    doi = args.doi.strip()
    # Crossref content negotiation for BibTeX
    url = f"https://api.crossref.org/works/{quote(doi)}/transform/application/x-bibtex"
    headers = {"User-Agent": "paper-reader-skill/1.0 (mailto:unknown)", "Accept": "application/x-bibtex"}
    r = requests.get(url, timeout=args.timeout, headers=headers)
    if r.status_code == 404:
        sys.stderr.write("DOI not found in Crossref.\n")
        return 2
    r.raise_for_status()
    sys.stdout.write(r.text.rstrip() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
