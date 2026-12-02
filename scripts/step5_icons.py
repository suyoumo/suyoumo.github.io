#!/usr/bin/env python3
"""Locate StepFun (Step 5 / Step 5 Preview) and Baidu (ERNIE) bars by icon.

The charts put a vendor logo in a band just under the bar baseline, so the logo
identifies the vendor even when the rotated label is hard to read. Bars whose
icon matches StepFun or Baidu are reported with their value badge and label so
they can be confirmed one by one.

Usage: python3 scripts/step5_icons.py <report_root> [folder]
"""
import json
import os
import sys

import numpy as np
from PIL import Image

OUT = '/Users/yuanhang.xiao/Desktop/leadboard/.ocr_tmp/step5_icons'
os.makedirs(OUT, exist_ok=True)


def is_fill(c):
    r, g, b = c
    mx, mn = max(r, g, b), min(r, g, b)
    return mx >= 200 and 10 < mx - mn < 130


def find_baseline(im):
    """Most common bottom of a *continuous* pastel fill run.

    Bars end on one shared baseline; text and logos below it are not fill runs,
    so taking the modal run-bottom ignores them.
    """
    from collections import Counter
    w, h = im.size
    px = im.load()
    bottoms = Counter()
    for x in range(0, w, 2):
        run = 0
        best = 0
        for y in range(int(h * 0.05), int(h * 0.85), 2):
            if is_fill(px[x, y]):
                run += 1
                best = max(best, run)
            else:
                run = 0
        if best > 40:                     # long vertical fill = a bar
            # locate its bottom again
            end = 0
            for y in range(int(h * 0.05), int(h * 0.85), 2):
                if is_fill(px[x, y]):
                    end = y
            bottoms[round(end, -1)] += 1
    return bottoms.most_common(1)[0][0] if bottoms else 0


def bar_columns(im, baseline):
    """Columns whose fill starts high and ends at the baseline."""
    w, h = im.size
    px = im.load()
    top_limit = max(1, baseline - 12)
    cols = []
    for x in range(w):
        # a bar column has fill near the baseline and white above its top
        if not is_fill(px[x, top_limit]):
            continue
        arr = np.array([1 if is_fill(px[x, y]) else 0
                        for y in range(int(h * 0.05), top_limit)])
        if arr.sum() > 8:
            cols.append(x)
    groups = []
    start = None
    for x in cols:
        if start is None:
            start = x
        elif x - cols[cols.index(x) - 1] > 6 if False else False:
            pass
    # simple grouping by gap
    groups, start, prev = [], None, None
    for x in cols:
        if prev is None or x - prev > 6:
            if start is not None:
                groups.append((start, prev))
            start = x
        prev = x
    if start is not None:
        groups.append((start, prev))
    return [(a, b) for a, b in groups if b - a >= 10]


def icon_stats(im, cx, band):
    px = im.load()
    y0, y1 = band
    cyan = baidu = 0
    for y in range(y0, y1, 2):
        for x in range(cx - 26, cx + 27, 2):
            try:
                r, g, b = px[x, y]
            except Exception:
                continue
            if g > 190 and b > 180 and r < 180 and g - r > 40:
                cyan += 1
            # Baidu paw print is a saturated blue: blue clearly dominant and
            # reasonably bright (excludes black bars, which have b ~ r ~ g).
            if b > 150 and b - r > 70 and b - g > 60:
                baidu += 1
    return cyan, baidu


def main():
    root = sys.argv[1]
    only = sys.argv[2] if len(sys.argv) > 2 else None
    findings = []
    for folder in sorted(os.listdir(root)):
        d = os.path.join(root, folder)
        if not os.path.isdir(d) or (only and folder != only):
            continue
        for f in sorted(x for x in os.listdir(d) if x.endswith('.png')):
            im = Image.open(os.path.join(d, f)).convert('RGB')
            w, h = im.size
            base = find_baseline(im)
            if not base:
                continue
            band = (base + int(h * 0.005), min(h, base + int(h * 0.11)))
            cols = bar_columns(im, base)
            for (a, b) in cols:
                cx = (a + b) // 2
                c, bb = icon_stats(im, cx, band)
                kind = None
                if c >= 6:
                    kind = 'STEPFUN'
                elif bb >= 6:
                    kind = 'BAIDU'
                if not kind:
                    continue
                # value badge: grey text just above the bar top
                top = None
                for y in range(int(h * 0.05), base):
                    if is_fill(px_get(im, cx, y)):
                        top = y
                        break
                card = im.crop((max(0, a - 30), 0, min(w, b + 30), h))
                s = 900 / card.height
                card = card.resize((max(1, int(card.width * s)), 900), Image.LANCZOS)
                p = os.path.join(OUT, f'{folder[:14].replace(" ", "_")}_{f[:-4]}_{cx}.png')
                card.save(p)
                findings.append({'folder': folder, 'image': f, 'x': cx,
                                 'kind': kind, 'card': p, 'cyan': c, 'baidu': bb})
    json.dump(findings, open('/tmp/step5_icons.json', 'w'), ensure_ascii=False, indent=1)
    for r in findings:
        print(f"{r['folder']}/{r['image']} x={r['x']} {r['kind']} ({r['cyan']},{r['baidu']})")
    print(f'\n{len(findings)} candidates')


def px_get(im, x, y):
    return im.getpixel((x, y))


if __name__ == '__main__':
    main()
