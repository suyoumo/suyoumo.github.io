#!/usr/bin/env python3
"""Add DeepSeek-V4-Pro's HardBench v3.1 score to the 3D game board and monthly card."""
import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BOARD_PATH = ROOT / '_data/llm_leaderboard.yml'
MONTHLY_PATH = ROOT / '_data/llm_monthly_rankings.yml'
KEY = '3d_game_agent_bench'
MODEL = 'DeepSeek-V4-Pro'
SCORE = '28.7'
SOURCE_LABEL = '3DGameAgentBench'
SOURCE_URL = 'https://3dgameagentbench.github.io/'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    board = yaml.safe_load(BOARD_PATH.read_text(encoding='utf-8'))
    monthly = yaml.safe_load(MONTHLY_PATH.read_text(encoding='utf-8'))
    rows = [row for row in board['rows'] if row['model'] == MODEL]
    if not rows:
        raise RuntimeError(f'Missing model row: {MODEL}')
    row = next((item for item in rows if item.get('mode') == 'Max reasoning effort'), rows[0])
    existing = row.setdefault('scores', {}).get(KEY, [])
    if not existing:
        row['scores'][KEY] = [{
            'value': SCORE, 'source_label': SOURCE_LABEL, 'source_url': SOURCE_URL,
        }]
        sources = row.setdefault('sources', [])
        if not any(source.get('label') == SOURCE_LABEL for source in sources):
            sources.append({'label': SOURCE_LABEL, 'url': SOURCE_URL})

    game = monthly['game_agent_bench']
    entry = next((item for item in game['models'] if item['model'] == MODEL), None)
    if entry is None:
        entry = {
            'model': MODEL, 'company': 'DeepSeek', 'score': SCORE,
            'released': row.get('released') or '2026-04-24',
        }
        game['models'].append(entry)
    else:
        entry['score'] = SCORE
    game['models'].sort(key=lambda item: float(item['score']), reverse=True)
    for rank, item in enumerate(game['models'], 1):
        item['rank'] = rank
    monthly['as_of'] = '2026-12-12'

    assert row['scores'][KEY][0]['value'] == SCORE
    assert next(item for item in game['models'] if item['model'] == MODEL)['rank'] == 6
    assert len(game['models']) == 11
    print('main score:', MODEL, SCORE)
    for item in game['models']:
        print(item['rank'], item['model'], item['score'])
    if not args.dry_run:
        BOARD_PATH.write_text(yaml.dump(board, default_flow_style=False, allow_unicode=True,
                                        sort_keys=False, width=1000), encoding='utf-8')
        MONTHLY_PATH.write_text(yaml.dump(monthly, default_flow_style=False, allow_unicode=True,
                                          sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', BOARD_PATH)
        print('updated:', MONTHLY_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
