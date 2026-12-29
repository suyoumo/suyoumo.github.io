#!/usr/bin/env python3
"""Sync the 25-model 3DGameAgentBench 1.0 leaderboard into main board and December card."""
import argparse
import json
from pathlib import Path
import urllib.request

import yaml

ROOT = Path(__file__).resolve().parents[1]
BOARD_PATH = ROOT / '_data/llm_leaderboard.yml'
MONTHLY_PATH = ROOT / '_data/llm_monthly_rankings.yml'
KEY = '3d_game_agent_bench'
SOURCE_LABEL = '3DGameAgentBench'
SOURCE_URL = 'https://3dgameagentbench.github.io/'
JSON_URL = 'https://raw.githubusercontent.com/3DGameAgentBench/3DGameAgentBench.github.io/main/assets/data/leaderboard-1.0.json'

MODEL_MAP = {
    'GPT-6.3-Astra': 'GPT-6.3 Astra',
    'GPT-6.2-Astra': 'GPT-6.2 Astra',
    'GPT-6.2-Sol': 'GPT-6.2 Sol',
    'Gemini-4-Neon': 'Gemini 4 Neon',
    'GPT-6-Astra': 'GPT-6 Astra',
    'DeepSeek-V4.1-Flash-1214': 'DeepSeek-V4.1-Flash-1214',
    'Claude-Opus-5.5': 'Claude Opus 5.5',
    'Kimi-K3.1-Pro': 'Kimi K3.1 Pro',
    'MiniMax-M4': 'MiniMax-M4',
    'GLM-5.4': 'GLM-5.4',
    'Step-5': 'Step 5',
    'DeepSeek-V4.1-Flash-1017': 'DeepSeek-V4.1-Flash-1017',
    'GLM-5.3': 'GLM-5.3',
    'Step-5-Preview': 'Step 5 Preview',
    'Qwen4-Max': 'Qwen4-Max',
    'Qwen3.8-Max-0902': 'Qwen3.8-Max-0902',
    'GPT-5.6-Sol': 'GPT-5.6 Sol',
    'Hy4': 'Hy4',
    'GLM-5.3-Flash': 'GLM-5.3-Flash',
    'DeepSeek-V4-Flash-Vision-Exp': 'DeepSeek-V4-Flash-Vision-Exp',
    'DeepSeek-V4-Pro': 'DeepSeek-V4-Pro',
    'MiniMax-M3.1-Flash-Preview': 'MiniMax-M3.1-Flash',
    'MiMo-V2.6-Pro': 'MiMo-V2.6-Pro',
    'Kimi-K3': 'Kimi K3',
    'LongCat-2.5-Preview': 'LongCat-2.5',
}


def fmt(value):
    return f'{float(value):.2f}'.rstrip('0').rstrip('.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--json-path', default=None)
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()

    if args.json_path:
        raw = Path(args.json_path).read_text(encoding='utf-8')
    else:
        with urllib.request.urlopen(JSON_URL, timeout=30) as resp:
            raw = resp.read().decode('utf-8')
    data = json.loads(raw)
    models = data['models']
    assert data['version'] == '1.0'
    assert len(models) == 25
    overall_scores = [float(m['scores']['overall']) for m in models]
    assert overall_scores == sorted(overall_scores, reverse=True)

    board = yaml.safe_load(BOARD_PATH.read_text(encoding='utf-8'))
    monthly = yaml.safe_load(MONTHLY_PATH.read_text(encoding='utf-8'))
    original_rows = len(board['rows'])

    for row in board['rows']:
        row.get('scores', {}).pop(KEY, None)

    by_model = {}
    for row in board['rows']:
        by_model.setdefault(row['model'], []).append(row)

    card_models = []
    for rank, m in enumerate(models, 1):
        main_name = MODEL_MAP[m['model']]
        assert main_name in by_model, main_name
        pool = by_model[main_name]
        row = max(pool, key=lambda r: len(r.get('scores') or {}))
        score = fmt(m['scores']['overall'])
        row.setdefault('scores', {})[KEY] = [{
            'value': score, 'source_label': SOURCE_LABEL, 'source_url': SOURCE_URL,
        }]
        sources = row.setdefault('sources', [])
        if not any(s.get('label') == SOURCE_LABEL for s in sources):
            sources.append({'label': SOURCE_LABEL, 'url': SOURCE_URL})
        company = row['company']
        released = next((r.get('released') for r in pool if r.get('released')), '')
        card_models.append({
            'rank': rank,
            'model': main_name,
            'company': company,
            'score': score,
            'released': released,
        })

    game = monthly['game_agent_bench']
    game['title'] = '3DGameAgentBench'
    game['eyebrow'] = '3D GAME AGENT 1.0'
    game['url'] = SOURCE_URL
    game['metric_label'] = 'Overall Module Score (%)'
    game['note'] = '3DGameAgentBench 1.0 · 65 款游戏 · 1,071 项测试'
    game['models'] = card_models
    monthly['as_of'] = '2026-12-29'

    assert len(board['rows']) == original_rows
    assert sum(1 for r in board['rows'] if KEY in r.get('scores', {})) == 25
    for cat in board['categories']:
        for col in cat['columns']:
            if col['key'] == KEY:
                assert col.get('weight') == 2

    print('Synced 3DGameAgentBench 1.0 models:', len(card_models))
    print('Top 5:', [(m['rank'], m['model'], m['score']) for m in card_models[:5]])
    if not args.dry_run:
        BOARD_PATH.write_text(yaml.dump(board, default_flow_style=False, allow_unicode=True,
                                        sort_keys=False, width=1000), encoding='utf-8')
        MONTHLY_PATH.write_text(yaml.dump(monthly, default_flow_style=False, allow_unicode=True,
                                          sort_keys=False, width=1000), encoding='utf-8')
        print('updated board and monthly data')
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
