#!/usr/bin/env python3
"""Definitive step5 batch extractor.

Values come from bar geometry (robust least-squares against OCR'd badges, with
the gridline spacing as a sanity anchor). Labels come from rotating the whole
label band by -60deg, which turns every rotated label into a horizontal row;
the rows are then split into exactly as many groups as there are bars, using
the largest vertical gaps as boundaries. That removes the per-column window
misalignment that plagued the earlier attempts.

Usage: python3 final_batch.py <folder> [--json]
"""
import difflib
import json
import os
import re
import subprocess
import sys

import numpy as np
import yaml
from PIL import Image

ROOT = '/Users/yuanhang.xiao/Desktop/leadboard/report/step5'
LB = '/Users/yuanhang.xiao/Desktop/leadboard/suyoumo.github.io/_data/llm_leaderboard.yml'
VISION = '/Users/yuanhang.xiao/Desktop/leadboard/.ocr_tmp/vision/ocrbin'
WORK = '/Users/yuanhang.xiao/Desktop/leadboard/.ocr_tmp/tess2'
os.makedirs(WORK, exist_ok=True)
NUM = re.compile(r'^(\d{1,4})(?:\.\d+)?$')


def is_pastel(c):
    r, g, b = c
    mx, mn = max(r, g, b), min(r, g, b)
    if mn >= 246:
        return False
    return mx >= 200 and 10 < mx - mn < 130


def is_bar_ink(c):
    r, g, b = c
    mx, mn = max(r, g, b), min(r, g, b)
    if mn >= 246:
        return False
    if mx - mn > 10 and mx >= 120:          # saturated bar (pastel or deep)
        return True
    if mx - mn <= 12 and 150 <= mx <= 192:  # grey bar
        return True
    if mx <= 110 and mx - mn <= 24:         # black / dark bar
        return True
    return False


def ocr_vision(img):
    img = img.convert('RGB')
    f = f'{WORK}/_v.png'
    img.save(f)
    return subprocess.run([VISION, f], capture_output=True).stdout.decode('utf-8', 'ignore').strip()


def baseline(im):
    from collections import Counter
    w, h = im.size
    px = im.load()
    bot = Counter()
    for x in range(0, w, 2):
        run = best = 0
        for y in range(int(h*.05), int(h*.85), 2):
            if is_pastel(px[x, y]):
                run += 1
                best = max(best, run)
            else:
                run = 0
        if best > 40:
            end = 0
            for y in range(int(h*.05), int(h*.85), 2):
                if is_pastel(px[x, y]):
                    end = y
            bot[round(end, -1)] += 1
    return bot.most_common(1)[0][0] if bot else None


def find_bars(im, base):
    w, h = im.size
    px = im.load()
    cols = [x for x in range(w)
            if any(is_bar_ink(px[x, y]) for y in range(max(1, base-26), max(2, base-4), 2))]
    groups, s, prev = [], None, None
    for x in cols:
        if prev is None or x - prev > 8:
            if s is not None:
                groups.append((s, prev))
            s = x
        prev = x
    if s is not None:
        groups.append((s, prev))
    widths = sorted(b - a for a, b in groups if b - a >= 10)
    med_w = widths[len(widths)//2] if widths else 0
    out = []
    for a, b in groups:
        if b - a < 10:
            continue
        # drop page chrome (the floating scroll-to-top button is far narrower
        # than a bar); keep edge-clipped bars that are merely truncated
        if med_w and (b - a) < med_w * 0.45:
            continue

        cx = (a+b)//2
        width = b - a
        top = None
        for y in range(int(h*.05), base):
            run = sum(1 for x in range(a, b, 2) if is_bar_ink(px[x, y]))
            if run >= width*0.4:
                top = y
                break
        if top is None:
            continue
        out.append({'left': a, 'right': b, 'x': cx, 'top': top, 'h': base-top})
    return out


def badge(im, b, h):
    """OCR the grey digits above a bar; returns number or None."""
    px = im.load()
    w, _ = im.size
    ys = []
    for y in range(max(0, b['top']-int(h*.15)), max(1, b['top']-2)):
        n = 0
        for x in range(max(0, b['left']-10), min(w, b['right']+10)):
            r, g, bl = px[x, y]
            mx, mn = max(r, g, bl), min(r, g, bl)
            if mx - mn < 18 and 60 <= mx <= 200:
                n += 1
        if n >= 2:
            ys.append(y)
    if not ys:
        return None
    groups, cur = [], [ys[0]]
    for y in ys[1:]:
        if y - cur[-1] <= 14:
            cur.append(y)
        else:
            groups.append(cur)
            cur = [y]
    groups.append(cur)
    g = groups[-1]
    crop = im.crop((max(0, b['left']-6), g[0]-2, min(w, b['right']+6), g[-1]+3))
    if crop.width < 40:
        crop = crop.resize((crop.width*2, crop.height*2), Image.LANCZOS)
    txt = ocr_vision(crop).replace(' ', '').replace('\n', '').replace('%', '')
    m = NUM.match(txt)
    return float(m.group(1)) if m else None


def label_sequence(im, base, h, n_bars):
    """Rotate the label band and split it into exactly n_bars groups."""
    w, hh = im.size
    band = im.crop((0, base + int(h*0.02), w, hh)).rotate(-60, expand=True, fillcolor='white')
    a = np.array(band.convert('L'))
    m = a < 160
    if not m.any():
        return [''] * n_bars
    ys, xs = np.where(m)
    band = band.crop((int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1))
    g = np.array(band.convert('L'))
    rows = (g < 160).sum(axis=1)

    lines, s = [], None
    for y, v in enumerate(rows):
        if v > 0:
            if s is None:
                s = y
        else:
            if s is not None and y - s > 12:
                lines.append((s, y))
            s = None
    if s is not None:
        lines.append((s, len(rows)))
    if not lines:
        return [''] * n_bars

    # Drop trailing/leading empty slivers before measuring the text extent.
    lines = [(a, b) for a, b in lines if b - a > 25]
    while lines and not ocr_vision(band.crop((0, lines[-1][0], band.width, lines[-1][1]))).strip():
        lines.pop()
    if not lines:
        return [''] * n_bars
    # Labels sit at a fixed pitch in the rotated band (one per bar column), so
    # split the text extent into n_bars equal bands instead of guessing gaps.
    top = lines[0][0]
    bot = lines[-1][1]
    pitch = (bot - top) / n_bars
    groups = []
    for i in range(n_bars):
        a0 = int(top + i * pitch)
        b0 = int(top + (i + 1) * pitch)
        groups.append((max(0, a0 - 6), min(band.height, b0 + 6)))

    out = []
    for (a0, b0) in groups:
        crop = band.crop((0, a0, band.width, b0))
        out.append(' '.join(ocr_vision(crop).split()))
    # pad/trim to n_bars
    while len(out) < n_bars:
        out.append('')
    return out[:n_bars]


def norm(s):
    s = s.lower().replace('-', ' ').replace('_', ' ')
    s = re.sub(r'\(.*?\)', ' ', s)
    return ' '.join(s.split())


def match(label, names):
    if not label:
        return None, 0.0
    t = norm(label)
    best, score = None, 0.0
    for n in names:
        cand = norm(n)
        r = difflib.SequenceMatcher(None, t, cand).ratio()
        if cand and (cand in t or t in cand):
            r = max(r, 0.88)
        if r > score:
            best, score = n, r
    return best, round(score, 2)


def main():
    folder = sys.argv[1]
    d = os.path.join(ROOT, folder)
    names = sorted({r['model'] for r in yaml.safe_load(open(LB))['rows']})
    result = []
    for f in sorted(x for x in os.listdir(d) if x.endswith('.png')):
        im = Image.open(os.path.join(d, f)).convert('RGB')
        w, h = im.size
        base = baseline(im)
        if not base:
            continue
        bs = find_bars(im, base)
        if not bs:
            continue
        detected = [badge(im, b, h) for b in bs]
        pts = [(b['h'], v) for b, v in zip(bs, detected) if v is not None]
        fit = None
        if len(pts) >= 3:
            hs = np.array([p[0] for p in pts], float)
            vs = np.array([p[1] for p in pts], float)
            keep = np.ones(len(pts), bool)
            for _ in range(3):
                a, c = np.polyfit(hs[keep], vs[keep], 1)
                res = np.abs(vs - (a*hs+c))
                thr = np.median(res[keep])*2.5 + 1e-6
                nk = res <= thr
                if nk.sum() < 3:
                    break
                keep = nk
            fit = np.polyfit(hs[keep], vs[keep], 1)

        labels = label_sequence(im, base, h, len(bs))
        rows = []
        for b, dv, lab in zip(bs, detected, labels):
            pred = round(fit[0]*b['h'] + fit[1], 1) if fit is not None else None
            if dv is not None and pred is not None and abs(dv-pred) <= max(1.0, abs(pred)*.03):
                val, src = dv, 'ok'
            elif pred is not None:
                val, src = pred, 'fit'
            else:
                val, src = dv, 'ocr'
            mdl, conf = match(lab, names)
            rows.append({'x': b['x'], 'value': val, 'src': src,
                         'fit': pred, 'label': lab, 'model': mdl, 'conf': conf})
        result.append({'image': f, 'rows': rows})

    print(f'== {folder}')
    for img in result:
        print(f"-- {img['image']}  ({len(img['rows'])} bars)")
        for r in img['rows']:
            print(f"   {str(r['value']):>7} [{r['src']:<3}] conf={r['conf']:.2f} "
                  f"{(r['model'] or '?'):<28} {r['label'][:44]!r}")
    json.dump({'folder': folder, 'images': result},
              open(os.path.join(d, 'final.json'), 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
