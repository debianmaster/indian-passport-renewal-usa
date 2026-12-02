#!/usr/bin/env python3
"""Prepare an Indian passport photo (or signature/thumb image) for the
mportal.passportindia.gov.in upload.

Photo mode (default): output exactly 630x810 px, white-padded (never
stretched), JPEG <= 240 KB (portal limit 250 KB).
Signature mode (--signature): keeps aspect ratio, max width 630, white
background, JPEG <= 95 KB (portal limit 100 KB).

Usage:
    python3 prepare_photo.py input.jpg output.jpg
    python3 prepare_photo.py thumb.png thumb-out.jpg --signature
"""
import sys
import io
from PIL import Image

PHOTO_W, PHOTO_H = 630, 810


def to_rgb_white(im: Image.Image) -> Image.Image:
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        return bg
    return im.convert("RGB")


def fit_photo(im: Image.Image) -> Image.Image:
    """Fit into 630x810 without distortion.

    Pads with white above the head and replicates the bottom edge (usually
    clothing) below, so faces are never stretched. If the source is already
    taller than 35:45, pad the sides with white instead.
    """
    w, h = im.size
    target_ratio = PHOTO_W / PHOTO_H  # 0.7778
    if w / h > target_ratio:
        # too wide -> extend height: white on top, edge-replicate at bottom
        new_h = round(w / target_ratio)
        pad = new_h - h
        pad_top = round(pad * 0.75)  # most padding above the head (white bg)
        pad_bot = pad - pad_top
        canvas = Image.new("RGB", (w, new_h), (255, 255, 255))
        canvas.paste(im, (0, pad_top))
        if pad_bot > 0:
            bottom_row = im.crop((0, h - 1, w, h)).resize((w, pad_bot))
            canvas.paste(bottom_row, (0, pad_top + h))
    else:
        # too tall -> pad the sides with white, centered
        new_w = round(h * target_ratio)
        canvas = Image.new("RGB", (new_w, h), (255, 255, 255))
        canvas.paste(im, ((new_w - w) // 2, 0))
    return canvas.resize((PHOTO_W, PHOTO_H), Image.LANCZOS)


def fit_signature(im: Image.Image) -> Image.Image:
    if im.width > 630:
        im = im.resize((630, round(im.height * 630 / im.width)), Image.LANCZOS)
    return im


def save_under(im: Image.Image, path: str, limit_bytes: int) -> int:
    for q in range(92, 30, -5):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, dpi=(300, 300))
        if buf.tell() <= limit_bytes:
            with open(path, "wb") as f:
                f.write(buf.getvalue())
            return buf.tell()
    im.save(path, "JPEG", quality=30, dpi=(300, 300))
    return -1


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    signature = "--signature" in sys.argv
    if len(args) != 2:
        print(__doc__)
        sys.exit(1)
    src, dst = args
    im = to_rgb_white(Image.open(src))
    if signature:
        out, limit = fit_signature(im), 95 * 1024
    else:
        out, limit = fit_photo(im), 240 * 1024
    size = save_under(out, dst, limit)
    print(f"{dst}: {out.size[0]}x{out.size[1]}, {size} bytes"
          + (" (WARNING: over limit even at min quality)" if size < 0 else ""))


if __name__ == "__main__":
    main()
