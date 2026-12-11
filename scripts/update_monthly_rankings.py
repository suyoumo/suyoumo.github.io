#!/usr/bin/env python3
"""Rebuild the current monthly snapshot from the main leaderboard."""
import argparse
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BOARD_PATH = ROOT / '_data/llm_leaderboard.yml'
MONTHLY_PATH = ROOT / '_data/llm_monthly_rankings.yml'
DOMESTIC_COMPANIES = {
    'Baidu', 'DeepSeek', 'Doubao', 'InclusionAI', 'JD', 'Meituan', 'MiMo',
    'MiniMax', 'Moonshot', 'NaiveAI', 'Qwen', 'RedNote', 'SH_AI_Lab',
    'StepFun', 'Tencent', 'Zhipu AI',
}


def score_map(rows, skip_post_trained=False):
    scores = {}
    meta = {}
    for row in rows:
        mk = f"{row['company']}|{row['model']}"
        info = meta.setdefault(mk, {
            'company': row['company'],
            'model': row['model'],
            'released': '',
            'training_label': '',
        })
        if row.get('released'):
            info['released'] = row['released']
        if row.get('training_label'):
            info['training_label'] = row['training_label']
        if skip_post_trained and row.get('training_label'):
            continue
        current = scores.setdefault(mk, {})
        for bench, entries in (row.get('scores') or {}).items():
            entries = [e for e in entries if not e.get('exclude_from_ranking')]
            if not entries:
                continue
            preferred = [e for e in entries if e.get('preferred')]
            pool = preferred or entries
            values = []
            for entry in pool:
                try:
                    values.append(float(entry['value']))
                except (KeyError, TypeError, ValueError):
                    pass
            if not values:
                continue
            value = max(values)
            if bench not in current or value > current[bench]:
                current[bench] = value
    return scores, meta


def compute_ranking(scores, keys, min_bench, weights=None):
    weights = weights or {}

    def weight_of(bench):
        return weights.get(bench, 1) if weights.get(bench, 1) > 0 else 1

    models = list(scores)
    bench_rank = {}
    bench_pct = {}
    for bench in keys:
        scored = [(mk, scores[mk][bench]) for mk in models if bench in scores[mk]]
        if len(scored) < 4:
            continue
        scored.sort(key=lambda item: item[1], reverse=True)
        bench_rank[bench] = {}
        bench_pct[bench] = {}
        for index, (mk, _) in enumerate(scored):
            bench_rank[bench][mk] = index + 1
            bench_pct[bench][mk] = (index + 1) / len(scored)
    valid_keys = [bench for bench in keys if bench in bench_pct]
    qualified = [
        mk for mk in models
        if sum(bench in bench_pct and mk in bench_pct[bench] for bench in valid_keys) >= min_bench
    ]

    elo = {mk: 1000.0 for mk in qualified}
    wins = {mk: 0 for mk in qualified}
    draws = {mk: 0 for mk in qualified}
    losses = {mk: 0 for mk in qualified}
    match_points = {mk: 0.0 for mk in qualified}
    total_opponents = {mk: 0 for mk in qualified}

    for i, mk_a in enumerate(qualified):
        for mk_b in qualified[i + 1:]:
            shared = []
            for bench in valid_keys:
                if bench.endswith('_aa'):
                    base = bench[:-3]
                    if bench in scores[mk_a] and bench in scores[mk_b]:
                        shared.append(bench)
                    elif base in scores[mk_a] and base in scores[mk_b]:
                        shared.append(base)
                elif bench.endswith('_mmversion'):
                    base = bench[:-10]
                    if bench in scores[mk_a] and bench in scores[mk_b]:
                        shared.append(bench)
                    elif base in scores[mk_a] and base in scores[mk_b]:
                        shared.append(base)
                elif (bench + '_mmversion' not in valid_keys
                      and bench + '_aa' not in valid_keys
                      and bench in scores[mk_a] and bench in scores[mk_b]):
                    shared.append(bench)
            if not shared:
                continue
            total_opponents[mk_a] += 1
            total_opponents[mk_b] += 1
            wins_a = sum(weight_of(bench) for bench in shared
                         if scores[mk_a][bench] > scores[mk_b][bench])
            wins_b = sum(weight_of(bench) for bench in shared
                         if scores[mk_b][bench] > scores[mk_a][bench])
            if wins_a > wins_b:
                wins[mk_a] += 1
                losses[mk_b] += 1
                match_points[mk_a] += 1
                result_a, result_b = 1.0, 0.0
            elif wins_b > wins_a:
                wins[mk_b] += 1
                losses[mk_a] += 1
                match_points[mk_b] += 1
                result_a, result_b = 0.0, 1.0
            else:
                draws[mk_a] += 1
                draws[mk_b] += 1
                match_points[mk_a] += 0.5
                match_points[mk_b] += 0.5
                result_a = result_b = 0.5
            expected_a = 1 / (1 + 10 ** ((elo[mk_b] - elo[mk_a]) / 400))
            expected_b = 1 / (1 + 10 ** ((elo[mk_a] - elo[mk_b]) / 400))
            elo[mk_a] += 32 * (result_a - expected_a)
            elo[mk_b] += 32 * (result_b - expected_b)

    results = []
    for mk in qualified:
        opponents = total_opponents[mk]
        results.append({
            'mk': mk,
            'score_rate': match_points[mk] / opponents if opponents else 0.0,
            'elo': elo[mk],
        })
    results.sort(key=lambda item: (-item['score_rate'], -item['elo']))
    return results


def is_new(released):
    return bool(released and released.startswith('2026-12'))


def make_entry(result, rank, meta, global_rank=None):
    info = meta[result['mk']]
    entry = {'rank': rank}
    if global_rank is not None:
        entry['global_rank'] = global_rank
    entry.update({
        'model': info['model'],
        'company': info['company'],
        'score': f"{result['score_rate'] * 100:.1f}",
    })
    if info['training_label']:
        entry['training_label'] = info['training_label']
    if is_new(info['released']):
        entry['new'] = True
    if info['released']:
        entry['released'] = info['released']
    return entry


def quote(value):
    return json.dumps(value, ensure_ascii=False)


def render_entry(entry):
    parts = []
    for key, value in entry.items():
        if value is True:
            rendered = 'true'
        elif isinstance(value, int):
            rendered = str(value)
        else:
            rendered = quote(str(value))
        parts.append(f'{key}: {rendered}')
    return '      - { ' + ', '.join(parts) + ' }'


def render_monthly(board, previous):
    collections = board['collections']
    labels = {column['key'] for category in board['categories'] for column in category['columns']}
    weights = {
        column['key']: float(column['weight'])
        for category in board['categories'] for column in category['columns']
        if column.get('weight')
    }
    sections = {}
    for key in ('overall', 'code', 'general'):
        config = collections[key]
        keys = [bench for bench in config['keys'] if bench in labels]
        full_scores, meta = score_map(board['rows'])
        ex_scores, _ = score_map(board['rows'], skip_post_trained=True)
        full_results = compute_ranking(full_scores, keys, config['min_bench'], weights)
        ex_results = compute_ranking(ex_scores, keys, config['min_bench'], weights)
        full_top = full_results[:50]
        ex_top = ex_results[:50]
        global_entries = [make_entry(r, i + 1, meta) for i, r in enumerate(full_top)]
        global_ex_entries = [make_entry(r, i + 1, meta) for i, r in enumerate(ex_top)]

        def domestic(results):
            entries = []
            for global_rank, result in enumerate(results, 1):
                info = meta[result['mk']]
                if info['company'] in DOMESTIC_COMPANIES:
                    entries.append(make_entry(result, len(entries) + 1, meta, global_rank))
                    if len(entries) == 50:
                        break
            return entries

        sections[key] = {
            'global': global_entries,
            'global_ex': global_ex_entries,
            'domestic': domestic(full_results),
            'domestic_ex': domestic(ex_results),
        }

    game = previous.get('game_agent_bench')
    if game:
        for entry in game.get('models', []):
            if is_new(entry.get('released')):
                entry['new'] = True
            else:
                entry.pop('new', None)

    lines = [
        f"month: {quote(previous['month'])}",
        f"month_label: {quote(previous['month_label'])}",
        f"as_of: {quote(previous['as_of'])}",
        f"top_n: {previous.get('top_n', 50)}",
    ]
    if game:
        lines.extend([
            'game_agent_bench:',
            f"  title: {quote(game['title'])}",
            f"  eyebrow: {quote(game['eyebrow'])}",
            f"  url: {quote(game['url'])}",
            f"  metric_label: {quote(game['metric_label'])}",
            f"  note: {quote(game['note'])}",
            '  models:',
        ])
        lines.extend(render_entry(entry) for entry in game['models'])
    lines.append('categories:')
    for category in previous['categories']:
        key = category['key']
        lines.extend([
            f"  - key: {key}",
            f"    label: {quote(category['label'])}",
            f"    description: {quote(category['description'])}",
        ])
        for name in ('global', 'global_ex', 'domestic', 'domestic_ex'):
            lines.append(f"    {name}:")
            lines.extend(render_entry(entry) for entry in sections[key][name])
    return '\n'.join(lines) + '\n', sections


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    board = yaml.safe_load(BOARD_PATH.read_text(encoding='utf-8'))
    previous = yaml.safe_load(MONTHLY_PATH.read_text(encoding='utf-8'))
    text, sections = render_monthly(board, previous)
    for key, section in sections.items():
        print(f'{key}: global={len(section["global"])} ex={len(section["global_ex"])} '
              f'domestic={len(section["domestic"])} domestic_ex={len(section["domestic_ex"])}')
        print('  top3:', [(e['model'], e['score']) for e in section['global'][:3]])
        print('  new:', sorted({e['model'] for name in section for e in section[name] if e.get('new')}))
    if args.check:
        unchanged = MONTHLY_PATH.read_text(encoding='utf-8') == text
        print('monthly file is current:', unchanged)
    else:
        MONTHLY_PATH.write_text(text, encoding='utf-8')
        print('updated:', MONTHLY_PATH)


if __name__ == '__main__':
    main()
