#!/usr/bin/env python3
"""Sync the latest 25-model 3DGameAgentBench ranking into the main board and monthly card."""
import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BOARD_PATH = ROOT / '_data/llm_leaderboard.yml'
MONTHLY_PATH = ROOT / '_data/llm_monthly_rankings.yml'
KEY = '3d_game_agent_bench'
SOURCE_LABEL = '3DGameAgentBench'
SOURCE_URL = 'https://3dgameagentbench.github.io/'

ROWS = [
    (1, 'GPT-6.2 Astra', 'GPT-6.2 Astra', 'OpenAI', '55.3', '2026-11-23'),
    (2, 'GPT-6.2 Sol', 'GPT-6.2 Sol', 'OpenAI', '55.0', '2026-11-23'),
    (3, 'MiniMax-M4', 'MiniMax-M4', 'MiniMax', '45.1', '2026-12-01'),
    (4, 'Claude Opus 5.5', 'Claude Opus 5.5', 'Anthropic', '42.1', '2026-09-22'),
    (5, 'GPT-6 Astra', 'GPT-6 Astra', 'OpenAI', '41.6', '2026-09-04'),
    (6, 'Gemini 4 Neon', 'Gemini 4 Neon', 'Google', '40.5', '2026-11-23'),
    (7, 'Kimi K3.1 Pro', 'Kimi K3.1 Pro', 'Moonshot', '38.3', '2026-10-24'),
    (8, 'DeepSeek-V4.1-Flash-1017', 'DeepSeek-V4.1-Flash-1017', 'DeepSeek', '37.0', '2026-10-17'),
    (9, 'GLM-5.3', 'GLM-5.3', 'Zhipu AI', '34.4', '2026-08-14'),
    (10, 'DeepSeek-V4-Flash-Vision-Exp', 'DeepSeek-V4-Flash-Vision-Exp', 'DeepSeek', '33.3', '2026-09-03'),
    (11, 'Qwen3.8-Max-0902', 'Qwen3.8-Max-0902', 'Qwen', '33.2', '2026-09-02'),
    (12, 'GPT-5.6', 'GPT-5.6 Sol', 'OpenAI', '33.0', '2026-07-11'),
    (13, 'Hy4', 'Hy4', 'Tencent', '32.7', '2026-11-04'),
    (14, 'Step 5', 'Step 5', 'StepFun', '31.1', '2026-11-20'),
    (15, 'MiMo-V2.6', 'MiMo-V2.6', 'MiMo', '29.4', '2026-09-22'),
    (16, 'Gemini 3.8 Flash', 'Gemini 3.8 Flash', 'Google', '29.2', '2026-09-03'),
    (17, 'DeepSeek-V4-Pro', 'DeepSeek-V4-Pro', 'DeepSeek', '28.7', '2026-04-24'),
    (18, 'Qwen4-Max', 'Qwen4-Max', 'Qwen', '28.5', '2026-11-11'),
    (19, 'Step 5 Preview', 'Step 5 Preview', 'StepFun', '28.2', '2026-09-20'),
    (20, 'Claude Opus 5', 'Claude Opus 5', 'Anthropic', '26.7', '2026-07-25'),
    (21, 'LongCat-2.5', 'LongCat-2.5', 'Meituan', '25.6', '2026-11-02'),
    (22, 'GLM-5.3-Flash', 'GLM-5.3-Flash', 'Zhipu AI', '25.4', '2026-08-27'),
    (23, 'Kimi K3', 'Kimi K3', 'Moonshot', '24.6', '2026-07-17'),
    (24, 'MiniMax M3.1 Flash', 'MiniMax-M3.1-Flash', 'MiniMax', '23.2', '2026-10-19'),
    (25, 'Qwen3.8-Max', 'Qwen3.8-Max', 'Qwen', '16.1', '2026-08-04'),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    board = yaml.safe_load(BOARD_PATH.read_text(encoding='utf-8'))
    monthly = yaml.safe_load(MONTHLY_PATH.read_text(encoding='utf-8'))
    original_rows = len(board['rows'])

    for row in board['rows']:
        row.get('scores', {}).pop(KEY, None)

    by_model = {}
    for row in board['rows']:
        by_model.setdefault(row['model'], []).append(row)

    if 'MiMo-V2.6' not in by_model:
        new_row = {
            'company': 'MiMo', 'model': 'MiMo-V2.6', 'mode': '',
            'released': '2026-09-22', 'sources': [], 'scores': {},
        }
        board['rows'].append(new_row)
        by_model['MiMo-V2.6'] = [new_row]

    for rank, display_name, main_name, company, score, released in ROWS:
        row = max(by_model[main_name], key=lambda item: len(item.get('scores') or {}))
        assert row['company'] == company, (main_name, row['company'], company)
        row.setdefault('scores', {})[KEY] = [{
            'value': score, 'source_label': SOURCE_LABEL, 'source_url': SOURCE_URL,
        }]
        sources = row.setdefault('sources', [])
        if not any(source.get('label') == SOURCE_LABEL for source in sources):
            sources.append({'label': SOURCE_LABEL, 'url': SOURCE_URL})

    game = monthly['game_agent_bench']
    game['models'] = [
        {
            'rank': rank, 'model': display_name, 'company': company,
            'score': score, 'released': released,
        }
        for rank, display_name, main_name, company, score, released in ROWS
    ]
    monthly['as_of'] = '2026-12-15'
    assert len(game['models']) == 25
    assert [item['rank'] for item in game['models']] == list(range(1, 26))
    assert len(board['rows']) == max(original_rows, original_rows + 1)
    print('3D leaderboard rows:', len(ROWS), 'main rows:', len(board['rows']))
    for item in game['models'][:5]:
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
