#!/usr/bin/env python3
"""Merge step5 extraction results into the leaderboard script.

Safety rules (learned the hard way):
  * Only rows whose value came from OCR and whose bar-height fit agrees are used.
  * Model matching must be AMBIGUOUS-FREE: if two leaderboard rows both match a
    label above the threshold, the bar is skipped instead of guessed
    (Qwen3.8-Max vs Qwen3.8-Max-0902 was silently mis-assigned this way).
  * Existing values are only overwritten when the extraction is confident;
    disagreements are reported, never applied silently.

Usage: python3 merge_extract.py [--apply]
"""
import json
import re
import sys

LB_SCRIPT = '/Users/yuanhang.xiao/Desktop/leadboard/suyoumo.github.io/scripts/add_step5_aa_scores.py'
ROOT = '/Users/yuanhang.xiao/Desktop/leadboard/report/step5'

# Chart labels vs leaderboard row names that fuzzy matching gets wrong.
ALIASES = {
    'Qwen3.8-Max': 'Qwen3.8-Max-0902',
    'DeepSeek V3.1': 'DeepSeek V3.1',
    'DeepSeek-V4-Pro': 'DeepSeek-V4-Pro',
    'Claude Opus 5': 'Claude Opus 5',
}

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


def parse_records(text):
    """Return {model_with_mode: value_float} for one DATA block."""
    rec = {}
    for line in text.strip().splitlines():
        if not line.strip():
            continue
        name, val = line.rsplit(':', 1)
        try:
            rec[name.strip()] = float(val.strip().split('/')[0])
        except ValueError:
            pass
    return rec


def fmt(v):
    return str(int(v)) if abs(v - round(v)) < 0.05 else f'{v:g}'


def main():
    apply = '--apply' in sys.argv
    src = open(LB_SCRIPT, encoding='utf-8').read()

    plan = []      # (bench, model_key, old, new, why)
    skipped = []   # (bench, label, reason)

    for folder, bench in MAPPING.items():
        jf = f'{ROOT}/{folder}/final.json'
        try:
            data = json.load(open(jf, encoding='utf-8'))
        except FileNotFoundError:
            continue
        m = re.search(rf"'{bench}': '''(.*?)''',", src, re.S)
        if not m:
            continue
        rec = parse_records(m.group(1))
        rec_models = {k.split('~')[0]: k for k in rec}

        for img in data['images']:
            for r in img['rows']:
                model, val, conf = r.get('model'), r.get('value'), r.get('conf', 0)
                if not model or val is None:
                    continue
                if r.get('src') != 'ok':
                    skipped.append((bench, r.get('label', ''), 'value from geometry only'))
                    continue
                if conf < 0.92:
                    skipped.append((bench, r.get('label', ''), f'low conf {conf}'))
                    continue
                # The charts often label a *variant* (xhigh/high/medium). A row
                # recorded at default config must not be overwritten with a
                # variant's score, so require the label's variant tag to match
                # the recorded key's mode suffix.
                label_variant = None
                for tag in ('xhigh', 'high', 'medium', 'minimal', 'low'):
                    if re.search(rf'\b{tag}\b', (r.get('label') or '').lower()):
                        label_variant = tag
                        break
                model = ALIASES.get(model, model)
                cands = [k for k in rec_models if k == model]
                if not cands:
                    skipped.append((bench, model, 'not recorded'))
                    continue
                key = rec_models[cands[0]]
                key_mode = key.split('~')[1].lower() if '~' in key else ''
                if label_variant and key_mode != label_variant:
                    skipped.append((bench, r.get('label', ''), 'variant mismatch'))
                    continue
                if not label_variant and key_mode and key_mode not in ('', 'max'):
                    skipped.append((bench, r.get('label', ''), 'row has mode but label has none'))
                    continue
                old = rec.get(key)
                if old is not None:
                    if abs(old - val) <= max(1.0, abs(old) * 0.03):
                        continue                   # already correct
                    skipped.append((bench, r.get('label', ''), f'conflict rec={old} got={val}'))
                    continue
                plan.append((bench, key, None, val, img['image']))

    print(f'== {"APPLY" if apply else "DRY RUN"} ==')
    print(f'updates: {len(plan)}   skipped: {len(skipped)}\n')
    by_bench = {}
    for bench, key, old, new, img in plan:
        by_bench.setdefault(bench, []).append((key, old, new, img))
    for bench, items in by_bench.items():
        print(f'-- {bench}')
        for key, old, new, img in items:
            print(f'   {key:<34} {str(old):>8} -> {fmt(new):<8} ({img})')
    if skipped:
        print('\n-- skipped (first 15)')
        for b, lab, why in skipped[:15]:
            print(f'   {b[:28]:<30} {lab[:26]:<28} {why}')

    if apply:
        for bench, key, old, new, img in plan:
            m = re.search(rf"'{bench}': '''(.*?)''',", src, re.S)
            body = m.group(1)
            if f'{key}:' in body:
                body2 = re.sub(rf'^{re.escape(key)}:.*$', f'{key}:{fmt(new)}',
                               body, count=1, flags=re.M)
            else:
                body2 = body.rstrip('\n') + f'\n{key}:{fmt(new)}\n'
            src = src[:m.start(1)] + body2 + src[m.end(1):]
        open(LB_SCRIPT, 'w', encoding='utf-8').write(src)
        print(f'\napplied {len(plan)} updates')


if __name__ == '__main__':
    main()
