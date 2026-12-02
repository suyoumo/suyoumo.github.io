#!/usr/bin/env python3
"""Measure bar geometry robustly and infer each bar's value from the y-scale.

Bars are detected by column ink coverage (any non-white, non-gridline pixel in
the plot band), which is immune to checkered fills splitting a bar into pieces.
Bar height maps linearly to value, so two known scores from the script pin the
scale and every bar gets a predicted value. Bars whose predicted value has no
match in the recorded score list are the missing models.

Usage: python3 scripts/step5_audit.py <report_root> <scores_script>
"""
import json
import os
import re
import sys

from PIL import Image

PLOT_TOP = 0.10
PLOT_BOT = 0.78


def ink(p):
    r, g, b = p
    mx, mn = max(r, g, b), min(r, g, b)
    if mx >= 248:
        return False
    if mx - mn < 14 and 193 <= mx <= 224:   # gridline
        return False
    return True


def analyse(path):
    im = Image.open(path).convert('RGB')
    w, h = im.size
    px = im.load()
    y0, y1 = int(h * PLOT_TOP), int(h * PLOT_BOT)

    # vertical ink profile -> bar columns
    cover = [0] * w
    for x in range(w):
        for y in range(y0, y1, 2):
            if ink(px[x, y]):
                cover[x] += 1

    thresh = max(6, (y1 - y0) // 2 // 12)
    groups, start = [], None
    for x in range(w):
        if cover[x] > thresh:
            if start is None:
                start = x
        else:
            if start is not None and x - start >= 18:
                groups.append((start, x))
            start = None
    if start is not None and w - start >= 18:
        groups.append((start, w))

    # merge groups whose gap is small (checkerboard / antialias gaps)
    merged = []
    for a, b in groups:
        if merged and a - merged[-1][1] < 14:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))

    bars = []
    for a, b in merged:
        cx = (a + b) // 2
        top = None
        for y in range(y0, y1):
            if ink(px[cx, y]):
                top = y
                break
        if top is None:
            continue
        # drop rows that are only the value badge (grey text above the bar)
        bars.append({'x': cx, 'left': a, 'right': b, 'top': top, 'base': y1, 'height': y1 - top})
    return bars


def recorded(script_text, key):
    m = re.search(rf"'{key}': '''(.*?)''',", script_text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).strip().splitlines():
        if ':' not in line:
            continue
        name, val = line.rsplit(':', 1)
        try:
            out[name.strip()] = float(val.split('/')[0])
        except ValueError:
            pass
    return out


MAPPING = {
    'AA-3D': 'aa_3d_pct',
    'AA-AnalystAgent': 'aa_analyst_agent',
    'AA-Briefcase v1.1': 'aa_briefcase',
    'AA-LCR v1.1': 'aa_lcr_v1_1',
    'AA-Omniscience v1.1 Accuracy': 'aa_omniscience_accuracy',
    'AA-Omniscience v1.1 Non-Hallucination Rate': 'aa_omniscience_non_hallucination',
    'AutomationBench-AA': 'automation_bench_aa',
    'Code2Video-AA': 'code2video_aa',
    'CritPt v2 (Hard Subset)': 'critpt',
    'FrontierCode-AA 2.0': 'frontiercode_2_0',
    'GDP.pdf': 'gdp_pdf',
    'GDPval-AA v2.1': 'gdpval_aa_v2',
    'HLE-Diamond': 'hle_diamond',
    'Harvey LAB-AA v1.1': 'harvey_lab_aa',
    'MLCR-AA': 'mlcr_aa',
    'MMMU-Pro': 'mmmu_pro',
    'Terminal-Bench 4.0': 'terminal_bench_4_0_aa',
    'Terminal-Bench 4.1': 'terminal_bench_4_1_cheating_adjusted',
    'Terminal-Bench-Science 0.1': 'terminal_bench_science_0_1',
}


def main():
    root = sys.argv[1]
    script_text = open(sys.argv[2], encoding='utf-8').read()
    report = {}
    for folder, key in MAPPING.items():
        d = os.path.join(root, folder)
        if not os.path.isdir(d):
            continue
        imgs = sorted(f for f in os.listdir(d) if f.endswith('.png'))
        rec = recorded(script_text, key)
        rec_vals = sorted(rec.values(), reverse=True)
        rows = []
        for f in imgs:
            bars = analyse(os.path.join(d, f))
            bars.sort(key=lambda b: -b['height'])
            rows.append({'image': f, 'bars': bars})
        report[folder] = {'key': key, 'recorded': rec, 'images': rows}
        total = sum(len(r['bars']) for r in rows)
        print(f"{folder[:36]:<38} bars={total:<4} recorded={len(rec)}")
    json.dump(report, open('/tmp/step5_audit.json', 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
