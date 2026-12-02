#!/usr/bin/env python3
"""Pass 2: re-read every bar independently and cross-check pass 1.

For each bar it re-OCRs the value with different preprocessing (grayscale
threshold sweep + psm variants) and re-OCRs the label, then records:

  value_pass2   second independent reading of the number
  label_pass2   second independent reading of the model name
  agree         value_pass1 == value_pass2

Bars where the two passes disagree are left with value='' so the human review
step (pass 3) sees them explicitly instead of silently trusting one reading.

Usage: python3 scripts/step5_verify.py <report_root>
"""
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

TMP = '/Users/yuanhang.xiao/Desktop/leadboard/.ocr_tmp/step5_verify'
os.makedirs(TMP, exist_ok=True)

NUM = re.compile(r'^\d{1,4}(?:\.\d+)?%?$')


def ocr_variants(crop):
    """Return list of candidate readings for a numeric badge."""
    out = []
    for th in (205, 220, 232, 242):
        a = np.array(crop.convert('L'))
        bw = np.where(a >= th, 255, 0).astype('uint8')
        im = Image.fromarray(bw)
        im = im.resize((im.width * 4, im.height * 4), Image.LANCZOS)
        p = f'{TMP}/v.png'
        im.save(p)
        for psm in ('7', '8'):
            r = subprocess.run(['tesseract', p, 'stdout', '--psm', psm,
                                '-c', 'tessedit_char_whitelist=0123456789.%'],
                               capture_output=True)
            t = r.stdout.decode('utf-8', 'ignore').strip().replace('\n', '').replace(' ', '')
            if t:
                out.append(t)
    return out


def pick_value(candidates):
    """Majority vote among OCR variants, ignoring obvious junk."""
    good = [c for c in candidates if NUM.match(c)]
    if not good:
        return ''
    counts = {}
    for g in good:
        counts[g] = counts.get(g, 0) + 1
    return max(counts.items(), key=lambda kv: kv[1])[0]


def ocr_label(crop):
    p = f'{TMP}/l.png'
    im = crop.convert('L')
    im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    im.save(p)
    r = subprocess.run(['tesseract', p, 'stdout', '--psm', '6'], capture_output=True)
    txt = r.stdout.decode('utf-8', 'ignore')
    lines = [l.strip() for l in txt.splitlines() if l.strip()]
    return ' | '.join(lines[:2])


def main():
    root = sys.argv[1]
    total = agree = 0
    for folder in sorted(os.listdir(root)):
        d = os.path.join(root, folder)
        jf = os.path.join(d, 'extract.json')
        if not os.path.isfile(jf):
            continue
        data = json.load(open(jf, encoding='utf-8'))
        for img in data['images']:
            for bar in img['bars']:
                total += 1
                v2 = pick_value(ocr_variants(Image.open(bar['val_crop'])))
                bar['value_pass2'] = v2
                bar['label_pass2'] = ocr_label(Image.open(bar['lab_crop']))
                bar['agree'] = (bar['value_ocr'] == v2 and v2 != '')
                if bar['agree']:
                    agree += 1
                    bar['value'] = v2
        json.dump(data, open(jf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        bad = sum(1 for im in data['images'] for b in im['bars'] if not b['agree'])
        print(f'{folder}: {bad} bars need review')
    print(f'\ntotal={total} auto-agreed={agree} ({agree*100//max(1,total)}%)')


if __name__ == '__main__':
    main()
