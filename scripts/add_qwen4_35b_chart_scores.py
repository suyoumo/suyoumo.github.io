#!/usr/bin/env python3
"""Fill missing scores from the Qwen4-35B-A3B comparison chart without overwriting."""
import argparse
from pathlib import Path

import yaml

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
SOURCE_LABEL = 'Qwen4 report'
SOURCE_URL = 'https://qwen.ai/blog?id=qwen4'
MODELS = ('Qwen4-35B-A3B', 'Qwen3.8-Flash-Next', 'Qwen3.8-27B', 'Inkling 2 Mini')

DATA = {
    'deepswe_1_1': ('61.8', '58.7', '42.2', '48.2'),
    'terminal_bench_4_1_cheating_adjusted': ('21.2', '24.2', '5.6', '5.6'),
    'frontiercode_2_0': ('16.1', '27.1', '14.9', '15.1'),
    'nl2repo': ('51.7', '48.1', '42.3', '41.8'),
    'work360': ('42.9', '43.7', '37.1', '30.4'),
    'apex_agents': ('59.0', '61.0', '47.5', '50.9'),
    'aa_briefcase': ('1486', '1567', '1391', '1263'),
    'automation_bench_aa': ('57.9', '55.9', '48.2', '41.8'),
    'healthbench_pro': ('47.4', '34.8', '29.8', '45.7'),
    'gpqa': ('86.9', '91.7', '89.2', '86.9'),
    'chartography': ('27.8', '24.6', '27.8', '22.1'),
    'video_index': ('52.9', '51.4', '51.9', '44.0'),
}

NEW_BENCHMARKS = {
    'work360': ('General Agent', 'Work360', ()),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    original_row_count = len(data['rows'])
    existing_models = {row['model'] for row in data['rows']}
    for key, (category, label, collections) in NEW_BENCHMARKS.items():
        target = next(c for c in data['categories'] if c['name'] == category)
        if not any(column['key'] == key for column in target['columns']):
            target['columns'].append({'key': key, 'label': label})
        for collection in collections:
            keys = data['collections'][collection]['keys']
            if key not in keys:
                keys.append(key)

    by_model = {}
    for row in data['rows']:
        by_model.setdefault(row['model'], []).append(row)

    added = []
    skipped = []
    missing = []
    for bench, values in DATA.items():
        for model, value in zip(MODELS, values):
            pool = by_model.get(model)
            if not pool:
                missing.append((model, bench))
                continue
            row = max(pool, key=lambda r: len(r.get('scores') or {}))
            if row.get('scores', {}).get(bench):
                skipped.append((model, bench))
                continue
            entry = {'value': value, 'source_label': SOURCE_LABEL, 'source_url': SOURCE_URL}
            row.setdefault('scores', {})[bench] = [entry]
            sources = row.setdefault('sources', [])
            if not any(s.get('label') == SOURCE_LABEL and s.get('url') == SOURCE_URL for s in sources):
                sources.append({'label': SOURCE_LABEL, 'url': SOURCE_URL})
            added.append((model, bench, value))

    for model, bench, value in added:
        row = max(by_model[model], key=lambda r: len(r.get('scores') or {}))
        assert row['scores'][bench] == [{
            'value': value, 'source_label': SOURCE_LABEL, 'source_url': SOURCE_URL,
        }]
    assert len(added) in (0, 21), len(added)
    assert len(added) + len(skipped) == 36
    assert len(missing) == 12, len(missing)
    assert len(data['rows']) == original_row_count
    assert any(column['key'] == 'work360' for column in
               next(c for c in data['categories'] if c['name'] == 'General Agent')['columns'])
    assert all('work360' not in collection['keys'] for collection in data['collections'].values())
    print('added:', len(added))
    for item in added:
        print('  +', *item)
    print('kept existing:', len(skipped))
    for item in skipped:
        print('  =', *item)
    print('skipped because model is absent:', len(missing))
    print('missing models:', sorted({model for model, bench in missing}))
    print('new models:', [])
    if not args.dry_run:
        YML_PATH.write_text(yaml.dump(data, default_flow_style=False, allow_unicode=True,
                                      sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
