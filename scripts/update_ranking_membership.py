#!/usr/bin/env python3
"""Apply display-only benchmark exclusions and the weighted 3D game agent membership."""
import argparse
from pathlib import Path

import yaml

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
DISPLAY_ONLY = {
    'aa_intelligence_index_v5_0_1',
    'vals_index',
    'ai_swe',
    'ai_swe_ultra_long_horizon',
    'ai_swe_code_quality',
    'frontier_ml',
}
GAME_KEY = '3d_game_agent_bench'
GAME_COLLECTIONS = ('overall', 'code')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    removed = {}
    for name, config in data['collections'].items():
        before = config.get('keys', [])
        after = [key for key in before if key not in DISPLAY_ONLY and key != GAME_KEY]
        removed[name] = [key for key in before if key not in after]
        config['keys'] = after
    for name in GAME_COLLECTIONS:
        data['collections'][name]['keys'].append(GAME_KEY)

    game_columns = [
        column for category in data['categories'] for column in category['columns']
        if column['key'] == GAME_KEY
    ]
    assert len(game_columns) == 1
    game_columns[0]['weight'] = 2
    assert all(
        key not in config['keys']
        for config in data['collections'].values()
        for key in DISPLAY_ONLY
    )
    assert all(GAME_KEY in data['collections'][name]['keys'] for name in GAME_COLLECTIONS)
    assert all(
        GAME_KEY not in data['collections'][name]['keys']
        for name in data['collections'] if name not in GAME_COLLECTIONS
    )
    print('removed:', {name: keys for name, keys in removed.items() if keys})
    print('3DGameAgentBench ->', ', '.join(GAME_COLLECTIONS), 'weight=2')
    if not args.dry_run:
        YML_PATH.write_text(yaml.dump(data, default_flow_style=False, allow_unicode=True,
                                      sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
