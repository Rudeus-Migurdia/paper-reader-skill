#!/usr/bin/env python3
import argparse
import os
import subprocess
import sys


def main() -> int:
    ap = argparse.ArgumentParser(description="Render a PDF page to a PNG using Ghostscript.")
    ap.add_argument("pdf", help="Input PDF path")
    ap.add_argument("page", type=int, help="1-based page number to render")
    ap.add_argument(
        "--out",
        default=".",
        help="Output directory or output PNG path (default: current directory)",
    )
    ap.add_argument("--dpi", type=int, default=300, help="Render DPI (default: 300)")
    args = ap.parse_args()

    pdf_path = os.path.abspath(args.pdf)
    if not os.path.exists(pdf_path):
        sys.stderr.write(f"PDF not found: {pdf_path}\n")
        return 2

    out = os.path.abspath(args.out)
    if out.lower().endswith(".png"):
        out_path = out
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
    else:
        os.makedirs(out, exist_ok=True)
        base = os.path.splitext(os.path.basename(pdf_path))[0]
        out_path = os.path.join(out, f"{base}-p{args.page}.png")

    gs = "gs"
    cmd = [
        gs,
        "-dSAFER",
        "-dBATCH",
        "-dNOPAUSE",
        f"-r{args.dpi}",
        "-sDEVICE=pngalpha",
        f"-dFirstPage={args.page}",
        f"-dLastPage={args.page}",
        f"-sOutputFile={out_path}",
        pdf_path,
    ]
    try:
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    except FileNotFoundError:
        sys.stderr.write("Ghostscript (gs) not found on PATH.\n")
        return 3
    except subprocess.CalledProcessError as e:
        sys.stderr.write(e.stderr or "Ghostscript failed.\n")
        return 4

    sys.stdout.write(out_path + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
