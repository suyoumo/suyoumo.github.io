#!/usr/bin/env python3
"""Import Artificial Analysis Agent Index scores from agentindex screenshots."""
import argparse
from pathlib import Path

import yaml

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
SOURCE = ('Artificial Analysis (Agent Index)', 'https://artificialanalysis.ai')
BENCHMARKS = {
    'frontier': 'frontiercode_2_0',
    'terminal': 'terminal_bench_4_1_cheating_adjusted',
    'swe_qna': 'swe_atlas_qna',
}

# agent | model | mode | frontier | terminal | swe_qna
CHART = '''
Antigravity CLI|Gemini 4 Neon|High|43|65|68
Claude Code|Claude Opus 5.5|Max with fallback|44|65|66
Claude Code|Claude Sonnet 5.5|Max with fallback|39|66|64
Claude Code|Claude Fable 5.2|Max|44|63|60
Antigravity CLI|Gemini 4 Carbon|High|38|65|64
Codex|GPT-6.3 Astra|Max|45|66|55
Muse Code|Muse Wonder Full|Max|35|60|69
GitHub Copilot|MAI Code 2.1|Max|39|54|68
Codex|GPT-6.2 Astra|Max reasoning effort|42|64|55
Codex|GPT-6 Astra|Max reasoning effort|43|58|59
Claude Code|Claude Fable 5.1|Max with fallback|33|58|66
Antigravity CLI|Gemini 4 Hydrogen|High|37|60|60
Codex|GPT-6.1 Sol||42|54|60
DSH|DeepSeek-V4.1-Flash-1214||29|54|63
Codex|GPT-6.1 Terra|Max|41|51|54
Kimi Code CLI|Kimi K3.1 Pro|Max thinking effort|22|67|57
Codex|GPT-6.2 Sol|Max reasoning effort|42|58|46
Muse Code|Muse Ember 1.1|Max|28|49|61
Antigravity CLI|Gemini 4 Argon|High|25|57|55
Muse Code|Muse Wonder|Max|24|47|62
Grok Build|Grok 4.7|xHigh|30|32|63
Mistral Vibe|Mistral Large 4|High|20|42|59
OpenCode|GLM-5.3||21|40|59
Muse Code|Muse Ember|Max|21|43|55
GitHub Copilot|MAI Code 2||34|27|56
DSH|DeepSeek-V4.1-Flash-1017||21|28|62
ZCode|GLM-5.3-Flash||18|38|55
Muse Code|Muse Spark 1.3|Max|22|30|59
Claude Code|Step 5 Preview|High|18|30|59
Claude Code|ERNIE 5.5 Flash Preview||10|38|55
Claude Code|Qwen3.8-Max||25|17|56
Claude Code|Claude Haiku 5.5|Max|23|32|34
Codex|GPT-6 Luna||24|15|38
'''

NEW_MODELS = {
    ('MAI Code 2.1', 'Max'): {'company': 'Microsoft', 'model': 'MAI Code 2.1',
                              'mode': 'Max', 'released': ''},
    ('MAI Code 2', ''): {'company': 'Microsoft', 'model': 'MAI Code 2',
                         'mode': '', 'released': ''},
}


def parse_chart():
    by_model = {}
    for line in CHART.strip().splitlines():
        agent, model, mode, frontier, terminal, swe_qna = line.strip().split('|')
        entry = by_model.setdefault((model, mode), {
            'model': model, 'mode': mode, 'agents': {},
        })
        entry['agents'][agent] = {
            BENCHMARKS['frontier']: frontier,
            BENCHMARKS['terminal']: terminal,
            BENCHMARKS['swe_qna']: swe_qna,
        }
    result = {}
    for key, entry in by_model.items():
        scores = {}
        for bench in BENCHMARKS.values():
            scores[bench] = str(max(int(agent_scores[bench]) for agent_scores in entry['agents'].values()))
        result[key] = scores
    return result


def upsert(row, bench, value, source):
    label, url = source
    entry = {'value': value, 'source_label': label, 'source_url': url}
    scores = row.setdefault('scores', {})
    entries = scores.setdefault(bench, [])
    matches = [i for i, item in enumerate(entries) if item.get('source_label') == label]
    old = entries[matches[0]].get('value') if matches else None
    if matches:
        status = 'unchanged' if entries[matches[0]] == entry else 'updated'
        entries[matches[0]] = entry
        for index in reversed(matches[1:]):
            del entries[index]
    else:
        entries.append(entry)
        status = 'added'
    sources = row.setdefault('sources', [])
    if not any(item.get('label') == label and item.get('url') == url for item in sources):
        sources.append({'label': label, 'url': url})
    return status, old


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    scores_by_model = parse_chart()
    by_model = {}
    for row in data['rows']:
        by_model.setdefault((row['model'], row.get('mode') or ''), []).append(row)

    stats = {}
    changes = []
    created = []
    missing = []
    for (model, mode), scores in scores_by_model.items():
        rows = by_model.get((model, mode))
        if not rows:
            spec = NEW_MODELS.get((model, mode))
            if not spec:
                missing.append((model, mode))
                continue
            row = dict(spec, sources=[], scores={})
            data['rows'].append(row)
            by_model[(model, mode)] = [row]
            created.append((model, mode))
        else:
            row = max(rows, key=lambda r: len(r.get('scores') or {}))
        for bench, value in scores.items():
            status, old = upsert(row, bench, value, SOURCE)
            stats[status] = stats.get(status, 0) + 1
            if status != 'unchanged':
                changes.append(f'{bench} | {model} | {mode} | {old} -> {value}')

    overall = data['collections']['overall']['keys']
    if 'swe_atlas_qna' not in overall:
        overall.append('swe_atlas_qna')
        print('added swe_atlas_qna to overall collection')

    print('stats:', stats)
    print('created rows:', created)
    print('missing rows:', missing)
    for change in changes:
        print(change)
    if not args.dry_run:
        YML_PATH.write_text(yaml.dump(data, default_flow_style=False, allow_unicode=True,
                                      sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
