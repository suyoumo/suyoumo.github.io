#!/usr/bin/env python3
"""Import Artificial Analysis scores from report/grok5/ into llm_leaderboard.yml.

Rules (add-model-to-leaderboard-skill.md):
  - Main table: all benchmark scores are written under their existing category key;
    distinct source_labels are kept side by side on the row.
  - Composite ranking: collections is never modified, and scores for non-collection
    keys do not enter ranking. For an existing Artificial Analysis entry, only a
    higher score replaces it; ranking takes the max across sources.
"""
import argparse
from pathlib import Path

import yaml

from grok5_aa_data import AA_SCORES, AA_SOURCE, NEW_MODEL_SPECS

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'


def find_row(by_mm, model, mode):
    pool = by_mm.get((model, mode), [])
    if not pool:
        return None
    return max(pool, key=lambda r: len(r.get('scores') or {}))


def ensure_model_rows(data, by_mm):
    created = []
    grok47_idx = next(i for i, r in enumerate(data['rows']) if r['model'] == 'Grok 4.7')
    for spec in NEW_MODEL_SPECS.values():
        key = (spec['model'], spec['mode'])
        if find_row(by_mm, *key) is not None:
            continue
        row = dict(spec, sources=[], scores={})
        data['rows'].insert(grok47_idx, row)
        grok47_idx += 1
        by_mm.setdefault(key, []).append(row)
        created.append(f'{spec["model"]} ({spec["mode"]})')
    return created


def apply_scores(data):
    by_mm = {}
    for r in data['rows']:
        by_mm.setdefault((r['model'], r.get('mode') or ''), []).append(r)

    created = ensure_model_rows(data, by_mm)
    stats = {'bench_added': 0, 'source_added': 0, 'aa_updated_higher': 0, 'aa_kept_old_higher_or_equal': 0}
    missing = []

    label, url = AA_SOURCE
    for bench, items in AA_SCORES.items():
        for model, mode, value in items:
            row = find_row(by_mm, model, mode)
            if row is None:
                missing.append((bench, model, mode))
                continue
            value = str(value)
            scores = row.setdefault('scores', {})
            sources = row.setdefault('sources', [])
            if not any(s.get('label') == label and s.get('url') == url for s in sources):
                sources.append({'label': label, 'url': url})

            entry = {'value': value, 'source_label': label, 'source_url': url}
            entries = scores.get(bench)
            if not entries:
                scores[bench] = [entry]
                stats['bench_added'] += 1
                continue
            aa_entries = [e for e in entries if e.get('source_label') == label]
            if not aa_entries:
                entries.append(entry)
                stats['source_added'] += 1
            else:
                old_val = float(str(aa_entries[0]['value']).split('/')[0].strip())
                new_val = float(value.split('/')[0].strip())
                if new_val > old_val:
                    aa_entries[0]['value'] = value
                    stats['aa_updated_higher'] += 1
                else:
                    stats['aa_kept_old_higher_or_equal'] += 1

    assert not missing, missing
    return created, stats


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()

    raw = YML_PATH.read_text(encoding='utf-8')
    data = yaml.safe_load(raw)
    collections_before = yaml.safe_load(yaml.dump(data['collections']))
    categories_before = yaml.safe_load(yaml.dump(data['categories']))

    created, stats = apply_scores(data)

    assert data['collections'] == collections_before, 'collections must not change'
    assert data['categories'] == categories_before, 'all target category keys must already exist'

    print('created rows:', created)
    print('score stats:', stats)
    print('total rows:', len(data['rows']))
    for key in NEW_MODEL_SPECS:
        rows = [r for r in data['rows'] if (r['model'], r.get('mode') or '') == key]
        row = max(rows, key=lambda r: len(r.get('scores') or {}))
        print(f'  {row["model"]} ({row["mode"]}) released={row["released"]}: {len(row["scores"])} benchmarks')

    if not args.dry_run:
        out = yaml.dump(data, default_flow_style=False, allow_unicode=True, sort_keys=False, width=1000)
        YML_PATH.write_text(out, encoding='utf-8')
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
