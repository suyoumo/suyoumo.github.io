#!/usr/bin/env python3
"""Build one review sheet per benchmark folder from extract.json.

Each card shows one bar: the numeric badge on top, its model label (already
deskewed) underneath, and the bar index, so a human/model reviewer can read
value+model pairs without re-deriving chart geometry.

Usage: python3 scripts/step5_sheet.py <report_root> [folder ...]
"""
import json
import os
import sys

from PIL import Image, ImageDraw

OUT = '/Users/yuanhang.xiao/Desktop/leadboard/.ocr_tmp/step5_sheets'
os.makedirs(OUT, exist_ok=True)

CARD_H = 420
PER_ROW = 6


def build(folder_dir, folder_name, out_path):
    data = json.load(open(os.path.join(folder_dir, 'extract.json'), encoding='utf-8'))
    cards = []  # (tag, image)
    for img in data['images']:
        for bar in img['bars']:
            val = Image.open(bar['val_crop']).convert('RGB')
            lab = Image.open(bar['lab_crop']).convert('RGB')
            # scale both to a readable, uniform-ish size
            if val.height > 170:
                s = 170 / val.height
                val = val.resize((max(1, int(val.width * s)), 170), Image.LANCZOS)
            lh = CARD_H - 200
            if lab.height > lh:
                s = lh / lab.height
                lab = lab.resize((max(1, int(lab.width * s)), lh), Image.LANCZOS)
            W = max(val.width, lab.width)
            card = Image.new('RGB', (W + 8, CARD_H), 'white')
            card.paste(val, ((W + 8 - val.width) // 2, 24))
            card.paste(lab, ((W + 8 - lab.width) // 2, 200))
            cards.append((f"{img['image'][:-4]}#{bar['i']}", card))

    rows = [cards[i:i + PER_ROW] for i in range(0, len(cards), PER_ROW)]
    cw = max(c.width for _, c in cards)
    W = cw * PER_ROW + 12 * PER_ROW + 8
    H = (CARD_H + 26) * len(rows) + 10
    sheet = Image.new('RGB', (W, H), 'white')
    dr = ImageDraw.Draw(sheet)
    for ri, row in enumerate(rows):
        y = ri * (CARD_H + 26) + 20
        for ci, (tag, card) in enumerate(row):
            x = ci * (cw + 12) + 4
            sheet.paste(card, (x, y))
            dr.text((x, y - 14), tag, fill='black')
    if sheet.width > 3000:
        s = 3000 / sheet.width
        sheet = sheet.resize((3000, int(sheet.height * s)), Image.LANCZOS)
    sheet.save(out_path)
    return sheet.size, len(cards)


def main():
    root = sys.argv[1]
    only = set(sys.argv[2:])
    for folder in sorted(os.listdir(root)):
        d = os.path.join(root, folder)
        if not os.path.isdir(d) or not os.path.isfile(os.path.join(d, 'extract.json')):
            continue
        if only and folder not in only:
            continue
        name = folder.replace(' ', '_').replace('.', '').replace('(', '').replace(')', '')
        out = os.path.join(OUT, f'{name}.png')
        size, n = build(d, folder, out)
        print(f'{folder}: {n} cards -> {out} {size}')


if __name__ == '__main__':
    main()
