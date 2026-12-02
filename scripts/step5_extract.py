#!/usr/bin/env python3
"""Pass 1: extract every bar (value + label crop) from the step5 report charts.

Writes one JSON per benchmark folder into that folder (extract.json), plus the
cropped value/label images under a sidecar directory so pass 2 can verify the
transcription visually without touching the source screenshots.

Usage:
    python3 scripts/step5_extract.py <report_root> [--force]
"""
import json
import os
import subprocess
import sys

from PIL import Image

TMP_ROOT = '/Users/yuanhang.xiao/Desktop/leadboard/.ocr_tmp/step5_extract'


def is_bar(p):
    """Loose: any coloured ink. Used only on the baseline row, where value
    badges (far above) and gridlines (dashes) cannot be confused with bars."""
    r, g, b = p
    mx, mn = max(r, g, b), min(r, g, b)
    if mx - mn > 18 and mx > 80:
        return True
    return mx <= 205 and mx - mn <= 14


def is_bar_strict(p):
    """Used when walking up a column to find the bar top: accept anything that
    is neither white background, nor a grey gridline, nor grey value text."""
    r, g, b = p
    mx, mn = max(r, g, b), min(r, g, b)
    if mx >= 246:                       # white background
        return False
    if mx - mn < 16 and 70 <= mx <= 192:   # value badge text
        return False
    if mx - mn < 14 and 193 <= mx <= 220:  # gridline
        return False
    return True


def baseline(im):
    """Row with the most coloured runs = the bar baseline."""
    w, h = im.size
    px = im.load()
    best, best_y = [], 0
    for y in range(int(h * 0.28), int(h * 0.88), 3):
        runs, start = [], None
        for x in range(w):
            if is_bar(px[x, y]):
                if start is None:
                    start = x
            else:
                if start is not None and x - start > 22:
                    runs.append((start, x))
                start = None
        if start is not None and w - start > 22:
            runs.append((start, w))
        if len(runs) > len(best):
            best, best_y = runs, y
    return best, best_y


def bar_top(im, a, b, base_y):
    px = im.load()
    cx = (a + b) // 2
    top = base_y
    gap = 0
    for y in range(base_y - 2, max(0, base_y - 2400), -1):
        if is_bar_strict(px[cx, y]):
            top, gap = y, 0
        elif top < base_y:
            gap += 1
            if gap > 40:
                break
    return top


def is_text(p):
    # value badges are mid-grey (~160); gridlines are light grey (~200-210),
    # so the upper bound must stay below the gridline tone.
    r, g, b = p
    mx, mn = max(r, g, b), min(r, g, b)
    return mx - mn < 16 and 70 <= mx <= 192


def value_badge(im, a, b, top, h):
    """Tight bbox of the grey digits sitting above the bar top."""
    px = im.load()
    w, _ = im.size
    y_lo = max(0, top - int(h * 0.22))
    y_hi = max(1, top - 2)
    ys = []
    for y in range(y_lo, y_hi):
        n = sum(1 for x in range(max(0, a - 14), min(w, b + 14)) if is_text(px[x, y]))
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
    y0, y1 = g[0], g[-1]
    xs = [x for x in range(max(0, a - 24), min(w, b + 24))
          for y in range(y0, y1 + 1) if is_text(px[x, y])]
    if not xs:
        return None
    return im.crop((min(xs), y0, max(xs) + 1, y1 + 1))


def ocr_value(crop, tag):
    p = f'{TMP_ROOT}/_v.png'
    a = crop.convert('L')
    a = a.resize((crop.width * 3, crop.height * 3), Image.LANCZOS)
    a.save(p)
    out = subprocess.run(['tesseract', p, 'stdout', '--psm', '7',
                          '-c', 'tessedit_char_whitelist=0123456789.%'],
                         capture_output=True).stdout.decode('utf-8', 'ignore')
    return out.strip().replace('\n', '').replace(' ', '')


def main():
    root = sys.argv[1]
    force = '--force' in sys.argv
    os.makedirs(TMP_ROOT, exist_ok=True)

    for folder in sorted(os.listdir(root)):
        d = os.path.join(root, folder)
        if not os.path.isdir(d):
            continue
        out_json = os.path.join(d, 'extract.json')
        if os.path.exists(out_json) and not force:
            print(f'skip (exists) {folder}')
            continue
        crop_dir = os.path.join(TMP_ROOT, folder.replace(' ', '_').replace('.', ''))
        os.makedirs(crop_dir, exist_ok=True)

        images = []
        for f in sorted(os.listdir(d)):
            if not f.endswith('.png'):
                continue
            im = Image.open(os.path.join(d, f)).convert('RGB')
            w, h = im.size
            bars, base_y = baseline(im)
            cxs = [(a + b) // 2 for a, b in bars]
            entries = []
            for i, (a, b) in enumerate(bars):
                cx = cxs[i]
                left = cx - cxs[i - 1] if i > 0 else (cxs[i + 1] - cx if len(cxs) > 1 else (b - a) * 2)
                right = cxs[i + 1] - cx if i + 1 < len(cxs) else left
                half = max(int(min(left, right) * 0.55), int((b - a) * 0.60), 48)
                top = bar_top(im, a, b, base_y)

                val = value_badge(im, a, b, top, h)
                if val is None:
                    val = im.crop((max(0, a - 26), max(0, top - int(h * 0.10)), min(w, b + 26), max(1, top - 2)))
                lab = im.crop((max(0, cx - half), base_y, min(w, cx + half), h)).rotate(-45, expand=True, fillcolor='white')
                # trim white margins so the card is tight
                import numpy as np
                arr = np.array(lab.convert('L'))
                m = arr < 240
                if m.any():
                    ys, xs = np.where(m)
                    lab = lab.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))

                vp = os.path.join(crop_dir, f'{f[:-4]}_{i:02d}_val.png')
                lp = os.path.join(crop_dir, f'{f[:-4]}_{i:02d}_lab.png')
                val.save(vp)
                lab.save(lp)

                entries.append({
                    'i': i,
                    'x': cx,
                    'bar_top': top,
                    'height_px': base_y - top,
                    'value_ocr': ocr_value(val, f'{f[:-4]}_{i}'),
                    'label_ocr': '',
                    'value': '',
                    'model': '',
                    'val_crop': vp,
                    'lab_crop': lp,
                })
            images.append({'image': f, 'width': w, 'height': h, 'baseline': base_y, 'bars': entries})

        json.dump({'folder': folder, 'images': images}, open(out_json, 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        n = sum(len(im['bars']) for im in images)
        print(f'{folder}: {len(images)} images, {n} bars -> {out_json}')


if __name__ == '__main__':
    main()
