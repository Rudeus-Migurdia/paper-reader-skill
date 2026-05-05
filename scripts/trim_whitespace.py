#!/usr/bin/env python3
import argparse
import os
import sys

from PIL import Image, ImageChops


def _trim(im: Image.Image, bg_rgba=(255, 255, 255, 0)) -> Image.Image:
    if im.mode != "RGBA":
        im = im.convert("RGBA")
    bg = Image.new("RGBA", im.size, bg_rgba)
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if not bbox:
        return im
    return im.crop(bbox)


def _pad(im: Image.Image, pad: int) -> Image.Image:
    if pad <= 0:
        return im
    if im.mode != "RGBA":
        im = im.convert("RGBA")
    out = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (255, 255, 255, 0))
    out.paste(im, (pad, pad))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Trim whitespace/margins around an image.")
    ap.add_argument("image", help="Input image (PNG recommended)")
    ap.add_argument("--out", default=None, help="Output path (default: <in>-trim.png)")
    ap.add_argument("--pad", type=int, default=12, help="Padding in pixels after trim (default: 12)")
    args = ap.parse_args()

    in_path = os.path.abspath(args.image)
    if not os.path.exists(in_path):
        sys.stderr.write(f"Image not found: {in_path}\n")
        return 2

    if args.out:
        out_path = os.path.abspath(args.out)
    else:
        root, _ext = os.path.splitext(in_path)
        out_path = root + "-trim.png"

    im = Image.open(in_path)
    trimmed = _pad(_trim(im), args.pad)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    trimmed.save(out_path)
    sys.stdout.write(out_path + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
