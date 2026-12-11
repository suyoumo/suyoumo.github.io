#!/usr/bin/env python3
"""Add the monthly 3DGameAgentBench snapshot to the ranked main board."""
import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BOARD_PATH = ROOT / '_data/llm_leaderboard.yml'
MONTHLY_PATH = ROOT / '_data/llm_monthly_rankings.yml'
KEY = '3d_game_agent_bench'
SOURCE_LABEL = '3DGameAgentBench'
SOURCE_URL = 'https://3dgameagentbench.github.io/'
MODEL_ALIASES = {
    'GPT-5.6': 'GPT-5.6 Sol',
    'MiniMax M3.1 Flash': 'MiniMax-M3.1-Flash',
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    board = yaml.safe_load(BOARD_PATH.read_text(encoding='utf-8'))
    monthly = yaml.safe_load(MONTHLY_PATH.read_text(encoding='utf-8'))
    original_rows = len(board['rows'])

    general = next(category for category in board['categories'] if category['name'] == 'General Agent')
    column = next((column for column in general['columns'] if column['key'] == KEY), None)
    if column is None:
        column = {'key': KEY, 'label': '3DGameAgentBench', 'weight': 2}
        general['columns'].append(column)
    else:
        column['weight'] = 2
    for collection in board['collections'].values():
        collection['keys'] = [key for key in collection.get('keys', []) if key != KEY]
    for collection in ('overall', 'code'):
        board['collections'][collection]['keys'].append(KEY)

    by_model = {}
    for row in board['rows']:
        by_model.setdefault(row['model'], []).append(row)

    added = []
    skipped = []
    for entry in monthly['game_agent_bench']['models']:
        model = MODEL_ALIASES.get(entry['model'], entry['model'])
        pool = by_model.get(model)
        if not pool:
            raise RuntimeError(f'Missing model row: {entry["model"]}')
        row = max(pool, key=lambda r: len(r.get('scores') or {}))
        if row.get('scores', {}).get(KEY):
            skipped.append((model, entry['score']))
            continue
        score = {'value': entry['score'], 'source_label': SOURCE_LABEL, 'source_url': SOURCE_URL}
        row.setdefault('scores', {})[KEY] = [score]
        sources = row.setdefault('sources', [])
        if not any(source.get('label') == SOURCE_LABEL for source in sources):
            sources.append({'label': SOURCE_LABEL, 'url': SOURCE_URL})
        added.append((model, entry['score']))

    assert len(added) in (0, 10)
    assert len(added) + len(skipped) == 10
    assert len(board['rows']) == original_rows
    assert column['weight'] == 2
    assert all(KEY in board['collections'][name]['keys'] for name in ('overall', 'code'))
    assert all(KEY not in board['collections'][name]['keys'] for name in ('general',))
    print('added:', len(added))
    for item in added:
        print('  +', *item)
    print('kept existing:', len(skipped))
    if not args.dry_run:
        BOARD_PATH.write_text(yaml.dump(board, default_flow_style=False, allow_unicode=True,
                                        sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', BOARD_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
