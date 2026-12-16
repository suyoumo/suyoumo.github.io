#!/usr/bin/env python3
"""Import the latest Artificial Analysis charts from the DeepSeek 1214 report."""
import argparse
from pathlib import Path

import yaml

from add_muse11_ergo_scores import MODE_PREF

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
AA_SOURCE = ('Artificial Analysis', 'https://artificialanalysis.ai')

CHARTS = {
    'aa_briefcase': '''
Claude Sonnet 5.5~Max:1804
Claude Opus 5.5~Max:1790
Claude Fable 5.2~Max:1776
GPT-6.3 Astra~Max:1752
Qwen4 Max:1679
Kimi K3.1 Pro:1664
Claude Fable 5.1~Max:1664
GLM-5.4~Max:1652
GPT-6.2 Astra~Max:1638
DeepSeek V4.1 Flash 1214~Max:1636
MiniMax-M4~Max:1627
GPT-6.2 Sol~Max:1608
Qwen3.8 Max (0902):1594
DeepSeek V4.1 Flash 1017~Max:1570
GPT-6 Astra~Max:1567
Qwen3.8-Flash-Next:1563
GPT-6.1 Sol~Max:1555
Ling 3.2 Flash:1533
Ling 3.1 Flash 1019:1512
MiMo-V2.6-Pro:1508
GLM-5.3~Max:1494
Kimi K3~Max:1493
MiMo-V2.6-Flash:1487
Step 5:1475
MiniMax-M3.1-Flash:1472
GLM-5.3-Flash~Max:1446
Tencent Hy4:1443
Step 5 Preview:1417
GPT-6.1 Terra~Max:1396
Ling-3.2-air:1337
Tencent Hy4 Flash:1325
DeepSeek V4 Pro 0813~Max:1250
MiniMax-M3:1089
Hy3:949
Kimi K2.7 Code:859
''',
    'aa_omniscience_accuracy': '''
Claude Fable 5.2~Max:79
GPT-6.2 Astra~Max:69
Claude Fable 5.1~Max:68
Claude Opus 5.5~Max:66
GPT-6.3 Astra~Max:65
GPT-6.1 Sol~Max:62
GPT-6.2 Sol~Max:62
GPT-6 Astra~Max:62
Claude Sonnet 5.5~Max:51
Step 5:50
Tencent Hy4:50
Kimi K3.1 Pro:49
GPT-6.1 Terra~Max:48
DeepSeek V4 Pro 0813~Max:45
MiniMax-M3.1-Flash:45
MiniMax-M3:45
Qwen4 Max:44
MiniMax-M4~Max:41
DeepSeek V4.1 Flash 1017~Max:40
DeepSeek V4.1 Flash 1214~Max:39
Step 5 Preview:36
Tencent Hy4 Flash:35
MiMo-V2.6-Pro:35
GLM-5.3~Max:32
Ling 3.2 Flash:32
Qwen3.8 Max (0902):30
GLM-5.3-Flash~Max:28
MiMo-V2.6-Flash:27
Ling 3.1 Flash 1019:27
GLM-5.4~Max:26
Ling-3.2-air:24
Qwen3.8-Flash-Next:24
''',
    'aa_omniscience_non_hallucination': '''
GLM-5.4~Max:88
Qwen3.8 Max (0902):73
Qwen4 Max:72
Step 5 Preview:69
GPT-6.1 Terra~Max:65
Ling 3.2 Flash:65
Step 5:64
Ling 3.1 Flash 1019:64
Kimi K3.1 Pro:63
GLM-5.3-Flash~Max:62
GLM-5.3~Max:61
MiniMax-M4~Max:58
Claude Sonnet 5.5~Max:57
Qwen3.8-Flash-Next:53
Ling-3.2-air:51
GPT-6 Astra~Max:50
Claude Opus 5.5~Max:50
GPT-6.1 Sol~Max:48
MiMo-V2.6-Flash:48
GPT-6.2 Sol~Max:45
GPT-6.2 Astra~Max:41
Claude Fable 5.2~Max:41
MiMo-V2.6-Pro:40
GPT-6.3 Astra~Max:36
DeepSeek V4.1 Flash 1017~Max:36
DeepSeek V4.1 Flash 1214~Max:36
Claude Fable 5.1~Max:30
Tencent Hy4:11
MiniMax-M3:9
Tencent Hy4 Flash:8
MiniMax-M3.1-Flash:6
DeepSeek V4 Pro 0813~Max:6
''',
    'automation_bench_aa': '''
GPT-6.2 Astra~Max:77
Claude Fable 5.2~Max:76
GPT-6.3 Astra~Max:76
DeepSeek V4.1 Flash 1214~Max:73
Kimi K3.1 Pro:73
Qwen4 Max:73
MiniMax-M3.1-Flash:73
Claude Sonnet 5.5~Max:72
GPT-6.2 Sol~Max:71
MiniMax-M4~Max:71
Claude Opus 5.5~Max:70
GLM-5.4~Max:69
GPT-6 Astra~Max:68
Ling 3.1 Flash 1019:68
DeepSeek V4.1 Flash 1017~Max:67
Tencent Hy4:66
Step 5:65
GPT-6.1 Sol~Max:65
Ling 3.2 Flash:64
MiMo-V2.6-Flash:64
GLM-5.3~Max:62
Tencent Hy4 Flash:61
Ling-3.2-air:61
GLM-5.3-Flash~Max:60
GPT-6.1 Terra~Max:60
Claude Fable 5.1~Max:59
MiMo-V2.6-Pro:59
Kimi K3~Max:58
DeepSeek V4 Pro 0813~Max:57
Qwen3.8 Max (0902):56
Qwen3.8-Flash-Next:56
Step 5 Preview:51
Kimi K2.7 Code:24
MiniMax-M3:21
Hy3:18
''',
    'critpt': '''
Claude Fable 5.2~Max:77
GPT-6.3 Astra~Max:72
GPT-6.2 Astra~Max:72
GPT-6 Astra~Max:71
GPT-6.1 Sol~Max:70
Claude Opus 5.5~Max:68
GPT-6.1 Terra~Max:68
GPT-6.2 Sol~Max:63
Claude Sonnet 5.5~Max:59
Claude Fable 5.1~Max:53
GLM-5.4~Max:52
Kimi K3.1 Pro:50
MiniMax-M4~Max:49
Step 5:47
Qwen4 Max:43
DeepSeek V4.1 Flash 1214~Max:42
Kimi K3~Max:41
Tencent Hy4:39
Ling 3.1 Flash 1019:39
MiMo-V2.6-Pro:34
GLM-5.3~Max:34
Step 5 Preview:33
MiniMax-M3.1-Flash:33
Ling 3.2 Flash:32
Tencent Hy4 Flash:31
MiMo-V2.6-Flash:30
Qwen3.8 Max (0902):30
MiniMax-M3:28
Ling-3.2-air:28
DeepSeek V4.1 Flash 1017~Max:25
GLM-5.3-Flash~Max:25
Qwen3.8-Flash-Next:25
DeepSeek V4 Pro 0813~Max:24
''',
    'frontiercode_2_0': '''
Claude Fable 5.2~Max:49
GPT-6.3 Astra~Max:48
Claude Opus 5.5~Max:47
GPT-6.2 Astra~Max:45
GPT-6.1 Sol~Max:44
GPT-6.2 Sol~Max:42
GPT-6 Astra~Max:42
Claude Sonnet 5.5~Max:42
GPT-6.1 Terra~Max:41
MiniMax-M4~Max:33
Claude Fable 5.1~Max:31
Tencent Hy4:31
DeepSeek V4.1 Flash 1214~Max:28
DeepSeek V4.1 Flash 1017~Max:28
GLM-5.4~Max:28
Qwen3.8-Flash-Next:27
Qwen4 Max:26
Kimi K3.1 Pro:25
Step 5:25
MiMo-V2.6-Pro:24
Qwen3.8 Max (0902):24
MiniMax-M3:23
MiMo-V2.6-Flash:22
GLM-5.3~Max:22
MiniMax-M3.1-Flash:21
Tencent Hy4 Flash:20
Ling 3.2 Flash:17
Ling 3.1 Flash 1019:17
GLM-5.3-Flash~Max:17
DeepSeek V4 Pro 0813~Max:17
Step 5 Preview:12
Ling-3.2-air:8
''',
    'gdp_pdf': '''
GPT-6.3 Astra~Max:32
Kimi K3.1 Pro:31
GPT-6 Astra~Max:31
GPT-6.1 Sol~Max:31
GPT-6.2 Sol~Max:30
GPT-6.2 Astra~Max:30
GPT-6.1 Terra~Max:29
MiniMax-M4~Max:27
Claude Opus 5.5~Max:26
Claude Fable 5.1~Max:26
Qwen4 Max:26
Claude Sonnet 5.5~Max:26
Ling 3.2 Flash:25
Claude Fable 5.2~Max:24
DeepSeek V4.1 Flash 1214~Max:23
Qwen3.8 Max (0902):23
Kimi K3~Max:22
Tencent Hy4:22
GLM-5.4~Max:22
MiniMax-M3.1-Flash:21
MiMo-V2.6-Pro:19
Step 5:18
Tencent Hy4 Flash:18
DeepSeek V4.1 Flash 1017~Max:17
Ling-3.2-air:16
Qwen3.8-Flash-Next:16
GLM-5.3-Flash~Max:15
Step 5 Preview:15
Ling 3.1 Flash 1019:13
DeepSeek V4 Pro 0813~Max:11
Kimi K2.7 Code:11
Hy3:11
GLM-5.3~Max:11
MiniMax-M3:10
MiMo-V2.6-Flash:9
''',
    'hle_diamond': '''
Claude Fable 5.2~Max:80
GPT-6.3 Astra~Max:74
GPT-6.2 Astra~Max:72
Claude Opus 5.5~Max:68
GPT-6.2 Sol~Max:64
GPT-6 Astra~Max:64
Claude Fable 5.1~Max:60
GPT-6.1 Sol~Max:59
Claude Sonnet 5.5~Max:53
GPT-6.1 Terra~Max:47
Qwen4 Max:45
MiniMax-M4~Max:44
Step 5:44
Kimi K3.1 Pro:37
GLM-5.4~Max:37
DeepSeek V4.1 Flash 1214~Max:33
Tencent Hy4:33
MiniMax-M3.1-Flash:28
Kimi K3~Max:27
DeepSeek V4.1 Flash 1017~Max:25
Step 5 Preview:24
Qwen3.8 Max (0902):24
DeepSeek V4 Pro 0813~Max:20
Ling 3.2 Flash:19
GLM-5.3-Flash~Max:18
Tencent Hy4 Flash:18
GLM-5.3~Max:18
Ling 3.1 Flash 1019:17
Qwen3.8-Flash-Next:16
MiniMax-M3:16
MiMo-V2.6-Pro:15
Kimi K2.7 Code:15
MiMo-V2.6-Flash:14
Hy3:12
Ling-3.2-air:11
''',
    'terminal_bench_4_1_cheating_adjusted': '''
Kimi K3.1 Pro:68
GPT-6.3 Astra~Max:66
Claude Sonnet 5.5~Max:65
GPT-6.2 Astra~Max:65
Claude Fable 5.2~Max:62
GPT-6.2 Sol~Max:60
GPT-6 Astra~Max:59
Claude Opus 5.5~Max:59
GPT-6.1 Terra~Max:57
GPT-6.1 Sol~Max:57
MiniMax-M4~Max:56
Claude Fable 5.1~Max:54
DeepSeek V4.1 Flash 1214~Max:53
Qwen4 Max:47
GLM-5.4~Max:46
Step 5:44
GLM-5.3~Max:41
Qwen3.8 Max (0902):39
Tencent Hy4:38
MiMo-V2.6-Pro:35
Ling 3.2 Flash:35
Step 5 Preview:34
Ling 3.1 Flash 1019:33
GLM-5.3-Flash~Max:33
DeepSeek V4.1 Flash 1017~Max:32
Ling-3.2-air:27
MiniMax-M3.1-Flash:26
Qwen3.8-Flash-Next:24
MiMo-V2.6-Flash:24
Tencent Hy4 Flash:17
DeepSeek V4 Pro 0813~Max:14
Kimi K3~Max:13
MiniMax-M3:2
Kimi K2.7 Code:1
Hy3:1
''',
    'terminal_bench_science_0_1': '''
GPT-6.3 Astra~Max:83
GPT-6.2 Astra~Max:78
Claude Fable 5.2~Max:73
GPT-6.2 Sol~Max:68
GPT-6 Astra~Max:63
Claude Opus 5.5~Max:59
GPT-6.1 Sol~Max:58
GPT-6.1 Terra~Max:58
Claude Sonnet 5.5~Max:53
MiniMax-M4~Max:43
Claude Fable 5.1~Max:43
Kimi K3.1 Pro:34
DeepSeek V4.1 Flash 1214~Max:30
GLM-5.4~Max:25
Qwen4 Max:23
Step 5:23
Ling 3.2 Flash:19
Tencent Hy4:13
DeepSeek V4.1 Flash 1017~Max:13
Qwen3.8 Max (0902):12
GLM-5.3~Max:10
Kimi K3~Max:8
Qwen3.8-Flash-Next:7
MiMo-V2.6-Pro:6
DeepSeek V4 Pro 0813~Max:6
GLM-5.3-Flash~Max:5
MiMo-V2.6-Flash:4
Ling 3.1 Flash 1019:4
Tencent Hy4 Flash:4
Ling-3.2-air:4
MiniMax-M3.1-Flash:3
Step 5 Preview:2
MiniMax-M3:0
''',
}

MODEL_ALIASES = {
    'Qwen4 Max': 'Qwen4-Max',
    'Qwen3.8 Max (0902)': 'Qwen3.8-Max-0902',
    'DeepSeek V4.1 Flash 1214': 'DeepSeek-V4.1-Flash-1214',
    'DeepSeek V4.1 Flash 1017': 'DeepSeek-V4.1-Flash-1017',
    'DeepSeek V4 Pro 0813': 'DeepSeek-V4-Pro-0813',
    'Tencent Hy4': 'Hy4',
    'Tencent Hy4 Flash': 'Hy4 Flash',
    'Hy3': 'Hunyuan 3',
    'Ling 3.2 Flash': 'Ling-3.2-Flash',
    'Ling 3.1 Flash 1019': 'Ling-3.1-Flash-1019',
}

MODE_ALIASES = {
    'Claude Opus 5.5': {'Max': 'Max with fallback'},
    'Claude Sonnet 5.5': {'Max': 'Max with fallback'},
    'Claude Fable 5.1': {'Max': 'Max with fallback'},
    'GPT-6.2 Astra': {'Max': 'Max reasoning effort'},
    'GPT-6.2 Sol': {'Max': 'Max reasoning effort'},
    'GPT-6 Astra': {'Max': 'Max reasoning effort'},
    'GPT-6.3 Astra': {'Max': 'Max'},
    'Kimi K3.1 Pro': {'Max': 'Max thinking effort'},
    'DeepSeek-V4.1-Flash-1017': {'Max': ''},
    'DeepSeek-V4.1-Flash-1214': {'Max': ''},
    'DeepSeek-V4-Pro-0813': {'Max': ''},
    'GLM-5.4': {'Max': ''},
    'GLM-5.3': {'Max': ''},
    'GLM-5.3-Flash': {'Max': ''},
    'MiniMax-M4': {'Max': ''},
    'MiniMax-M3.1-Flash': {'Max': ''},
    'MiniMax-M3': {'Max': 'Thinking'},
    'MiMo-V2.6-Pro': {'Max': 'Thinking'},
    'MiMo-V2.6-Flash': {'Max': 'Thinking'},
    'Qwen3.8-Max-0902': {'Max': ''},
    'Qwen3.8-Flash-Next': {'Max': ''},
    'Qwen4-Max': {'Max': ''},
    'Step 5': {'Max': ''},
    'Step 5 Preview': {'Max': 'High'},
    'Ling-3.2-Flash': {'Max': ''},
    'Ling-3.1-Flash-1019': {'Max': ''},
    'Ling-3.2-air': {'Max': ''},
    'Hy4': {'Max': ''},
    'Hy4 Flash': {'Max': ''},
    'Hunyuan 3': {'Max': ''},
    'Kimi K3': {'Max': ''},
    'Kimi K2.7 Code': {'Max': ''},
    'GPT-6.1 Sol': {'Max': ''},
    'GPT-6.1 Terra': {'Max': 'Max'},
}

EXTRA_MODE_PREF = {
    'Claude Fable 5.1': ['Max with fallback'],
    'GPT-6.3 Astra': ['Max'],
    'DeepSeek-V4.1-Flash-1214': [''],
    'DeepSeek-V4-Pro-0813': [''],
    'Qwen3.8-Flash-Next': [''],
    'GLM-5.3-Flash': [''],
    'Kimi K3': [''],
    'Kimi K2.7 Code': [''],
    'Hunyuan 3': [''],
    'Hy4 Flash': [''],
}


def parse_block(block):
    parsed = []
    for line in block.strip().splitlines():
        if not line.strip():
            continue
        head, value = line.strip().rsplit(':', 1)
        model, _, mode = head.partition('~')
        model = MODEL_ALIASES.get(model, model)
        mode = mode or None
        if mode:
            mode = MODE_ALIASES.get(model, {}).get(mode, mode)
        parsed.append((model, mode, value))
    return parsed


def choose_row(by_model, model, mode):
    pool = by_model.get(model)
    if not pool:
        return None
    if mode:
        exact = [row for row in pool if (row.get('mode') or '') == mode]
        if exact:
            return max(exact, key=lambda row: len(row.get('scores') or {}))
        return None
    preferences = EXTRA_MODE_PREF.get(model) or MODE_PREF.get(model, [])
    for wanted in preferences:
        exact = [row for row in pool if (row.get('mode') or '') == wanted]
        if exact:
            return max(exact, key=lambda row: len(row.get('scores') or {}))
    return max(pool, key=lambda row: len(row.get('scores') or {}))


def upsert(row, bench, value, source):
    label, url = source
    entry = {'value': value, 'source_label': label, 'source_url': url}
    scores = row.setdefault('scores', {})
    entries = scores.setdefault(bench, [])
    matches = [index for index, item in enumerate(entries) if item.get('source_label') == label]
    old_value = entries[matches[0]].get('value') if matches else None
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
    return status, old_value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--changes', action='store_true')
    args = parser.parse_args()
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    by_model = {}
    for row in data['rows']:
        by_model.setdefault(row['model'], []).append(row)
    stats = {}
    unknown_models = set()
    unknown_modes = set()
    changes = []
    for bench, block in CHARTS.items():
        for model, mode, value in parse_block(block):
            row = choose_row(by_model, model, mode)
            if row is None:
                if model not in by_model:
                    unknown_models.add(model)
                else:
                    unknown_modes.add(f'{model}~{mode}')
                continue
            status, old_value = upsert(row, bench, value, AA_SOURCE)
            stats[status] = stats.get(status, 0) + 1
            if status != 'unchanged':
                changes.append(f'{bench} | {model} | {row.get("mode") or ""} | {old_value} -> {value}')
    print('stats:', stats)
    print('unknown models:', sorted(unknown_models))
    print('unknown modes:', sorted(unknown_modes))
    if args.changes:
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
