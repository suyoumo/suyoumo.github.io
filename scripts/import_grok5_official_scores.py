#!/usr/bin/env python3
"""Import official Grok 5 table scores (report/grok5/official/) into the leaderboard.

Main table: all scores are added with source_label 'Grok 5 report' so they sit
alongside scores from other sources. New benchmarks are added to categories only.
Composite ranking: collections is not modified; ranking takes the max across sources.
"""
import argparse
from pathlib import Path

import yaml

from grok5_official_data import NEW_CATEGORIES, OFFICIAL_COLS, OFFICIAL_ROWS, OFFICIAL_SOURCE, TOP_SOURCE

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'


def find_row(data, model, mode):
    rows = [r for r in data['rows'] if r['model'] == model and (r.get('mode') or '') == mode]
    if not rows:
        raise KeyError(f'Missing model row: {model} | {mode}')
    return max(rows, key=lambda r: len(r.get('scores') or {}))


def upsert_score(row, bench, value, source):
    label, url = source
    value = str(value)
    entry = {'value': value, 'source_label': label, 'source_url': url}
    entries = row.setdefault('scores', {}).setdefault(bench, [])
    matches = [i for i, e in enumerate(entries) if e.get('source_label') == label]
    status = 'unchanged' if matches and entries[matches[0]] == entry else ('updated' if matches else 'added')
    if matches:
        entries[matches[0]] = entry
        for i in reversed(matches[1:]):
            del entries[i]
    else:
        entries.append(entry)
    sources = row.setdefault('sources', [])
    if not any(s.get('label') == label and s.get('url') == url for s in sources):
        sources.append({'label': label, 'url': url})
    return status


def ensure_top_source(data):
    have = {s.get('id') for s in data.get('sources', [])}
    if TOP_SOURCE['id'] not in have:
        data.setdefault('sources', []).append(dict(TOP_SOURCE))
        return True
    return False


def ensure_category_columns(data, new_columns):
    col_lookup = {col['key'] for cat in data['categories'] for col in cat['columns']}
    added = []
    for key, (cat_name, label) in new_columns.items():
        if key not in col_lookup:
            target = next(c for c in data['categories'] if c['name'] == cat_name)
            target['columns'].append({'key': key, 'label': label})
            added.append(key)
            col_lookup.add(key)
    return added


def apply_official(data):
    added_source = ensure_top_source(data)
    added_cols = ensure_category_columns(data, NEW_CATEGORIES)
    stats = {}
    per_model = {}

    for bench, values in OFFICIAL_ROWS:
        assert len(OFFICIAL_COLS) == len(values), (bench, len(OFFICIAL_COLS), len(values))
        for (model, mode), val in zip(OFFICIAL_COLS, values):
            if val is None:
                continue
            row = find_row(data, model, mode)
            s = upsert_score(row, bench, val, OFFICIAL_SOURCE)
            stats[s] = stats.get(s, 0) + 1
            if s != 'unchanged':
                per_model[f'{model} ({mode})'] = per_model.get(f'{model} ({mode})', 0) + 1

    collection_keys = {k for c in data['collections'].values() for k in c.get('keys', [])}
    for key in NEW_CATEGORIES:
        assert key not in collection_keys, key

    return added_source, added_cols, stats, per_model


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()

    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    collections_before = yaml.safe_load(yaml.dump(data['collections']))

    added_source, added_cols, stats, per_model = apply_official(data)
    assert data['collections'] == collections_before, 'collections must not change'

    print('top source added:', added_source)
    print('new category keys:', len(added_cols), added_cols)
    print('score stats:', stats)
    print('changed per model:', per_model)
    print('new keys in collections:', [k for c in data['collections'].values() for k in c['keys'] if k in NEW_CATEGORIES])

    if not args.dry_run:
        YML_PATH.write_text(
            yaml.dump(data, default_flow_style=False, allow_unicode=True, sort_keys=False, width=1000),
            encoding='utf-8',
        )
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
