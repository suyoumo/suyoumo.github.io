#!/usr/bin/env python3
"""Import all report folders under report/kimik3.2flash into the leaderboard."""
import argparse
from pathlib import Path
import sys

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from add_kimi32_official_scores import (
    YML_PATH, NEW_CATEGORIES, NEW_MODEL_SPECS, apply_official, upsert_score,
)
from kimi32_aa_data import AA_SCORES
from replace_arenas_1228 import replace_arenas

AA_SOURCE = ('Artificial Analysis', 'https://artificialanalysis.ai')

TOP_SOURCES = [
    ('kimi_k32_flash_report', 'Kimi K3.2 Flash report', 'Kimi K3.2 Flash', 'https://www.kimi.com/'),
    ('ling33_flash_report', 'Ling 3.3 Flash report', 'Ling 3.3 Flash', 'https://huggingface.co/inclusionAI/Ling-3.3-flash'),
    ('claude_opus_56_report', 'Claude Opus 5.6 report', 'Opus 5.6', 'https://www.anthropic.com/'),
    ('claude_sonnet_56_report', 'Claude Sonnet 5.6 report', 'Sonnet 5.6', 'https://www.anthropic.com/'),
]


def apply_aa(data):
    stats = {}
    missing_rows = []
    for bench, items in AA_SCORES.items():
        for model, mode, value in items:
            rows = [r for r in data['rows'] if r['model'] == model and (r.get('mode') or '') == mode]
            if not rows:
                missing_rows.append((bench, model, mode))
                continue
            row = max(rows, key=lambda r: len(r.get('scores') or {}))
            s = upsert_score(row, bench, value, AA_SOURCE)
            stats[s] = stats.get(s, 0) + 1
    assert not missing_rows, missing_rows[:20]
    return stats


def ensure_top_sources(data):
    have = {s.get('id') for s in data.get('sources', [])}
    for sid, label, short, url in TOP_SOURCES:
        if sid not in have:
            data.setdefault('sources', []).append({
                'id': sid, 'label': label, 'short_label': short, 'url': url,
            })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    original_rows = len(data['rows'])

    apply_official(data)
    aa_stats = apply_aa(data)
    replace_arenas(data)
    ensure_top_sources(data)

    print('AA score stats:', aa_stats)
    print('rows before/after:', original_rows, len(data['rows']))
    print('new category keys not in collections:', all(
        k not in c['keys'] for c in data['collections'].values() for k in NEW_CATEGORIES
    ))
    print('total rows:', len(data['rows']))

    if not args.dry_run:
        YML_PATH.write_text(yaml.dump(data, default_flow_style=False, allow_unicode=True,
                                      sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
