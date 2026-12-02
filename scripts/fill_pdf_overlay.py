#!/usr/bin/env python3
"""Write text onto a flat (no form fields) one-page PDF, e.g. Annexure D.

usage: fill_pdf_overlay.py IN.pdf OUT.pdf FIELDS.json [--page N] [--pt 8.5]
FIELDS.json: [[x_pt, y_pt, "TEXT"], ...] in PDF points, origin TOP-left,
y = text baseline (≈ label yMax from `pdftotext -bbox` + ~1.5pt).

Needs poppler (pdftoppm) + ImageMagick. Renders at 200 dpi, draws dark-blue
Arial Bold, writes an image PDF. Inspect the output with Read and nudge x
past any label the text collides with.
"""
# ponytail: rasterises the page (no vector overlay) because reportlab isn't installed; fine for print-and-sign forms
import json, subprocess, sys, tempfile, argparse, os

FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

def main():
    a = argparse.ArgumentParser()
    a.add_argument("inp"); a.add_argument("out"); a.add_argument("fields")
    a.add_argument("--page", type=int, default=1); a.add_argument("--pt", type=float, default=8.5)
    o = a.parse_args()
    s = 200 / 72
    with tempfile.TemporaryDirectory() as t:
        png = os.path.join(t, "p")
        subprocess.run(["pdftoppm", "-r", "200", "-png", "-singlefile", "-f", str(o.page), "-l", str(o.page), o.inp, png], check=True)
        cmd = ["magick", png + ".png", "-font", FONT, "-pointsize", str(round(o.pt * s)), "-fill", "#0b2a8a"]
        for x, y, txt in json.load(open(o.fields)):
            # -annotate takes text verbatim (apostrophes OK); only % needs doubling
            cmd += ["-annotate", "+%d+%d" % (round(x * s), round(y * s)), str(txt).replace("%", "%%")]
        cmd += ["-units", "PixelsPerInch", "-density", "200", "-quality", "90", o.out]
        subprocess.run(cmd, check=True)

if __name__ == "__main__":
    main()
