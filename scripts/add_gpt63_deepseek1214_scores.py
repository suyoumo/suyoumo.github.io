#!/usr/bin/env python3
"""Import GPT-6.3 Astra and DeepSeek-V4.1-Flash-1214 report scores."""
import argparse
from pathlib import Path

import yaml

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
AA_SOURCE = ('Artificial Analysis', 'https://artificialanalysis.ai')
GPT_SOURCE = ('GPT-6.3 Astra report', 'https://openai.com')
DS_SOURCE = ('DeepSeek-V4.1-Flash-1214 report', 'https://api-docs.deepseek.com/')
OLD_CRITPT_SOURCE = ('Artificial Analysis (CritPt v1)', 'https://artificialanalysis.ai')

AA_CHARTS = {
    'frontiercode': '''
Claude Fable 5.2~Max:56
Claude Opus 5.5~Max:52
Kimi K3.1 Pro:47
Muse Wonder Full~Max:46
Claude Sonnet 5.5~Max:46
Muse Wonder~Max:45
DeepSeek-V4.1-Flash-1017~Max:44
GPT-6 Luna~Max:42
Claude Haiku 5.5~Max:42
MiniMax-M3.1-Flash:39
GPT-6.1 Terra~Max:36
Grok 4.7~xHigh:34
''',
    'aa_briefcase': '''
Claude Sonnet 5.5~Max:1805
Claude Opus 5.5~Max:1790
Claude Fable 5.2~Max:1776
GPT-6.3 Astra~Max:1753
Muse Wonder Full~Max:1729
Gemini 4 Neon~xHigh:1692
Qwen4-Max:1679
Kimi K3.1 Pro:1664
Muse Wonder~Max:1659
GLM-5.4~Max:1653
Grok 4.7~xHigh:1630
Amazon Ergo:1629
MiniMax-M4:1627
Gemini 4 Carbon~High:1611
GPT-6.2 Sol~Max:1607
DeepSeek-V4.1-Flash-1017~Max:1570
Muse Ember 1.1~Max:1568
Claude Haiku 5.5~Max:1568
Gemini 4 Hydrogen~xHigh:1562
Ling-3.2-Flash:1533
Ling-3.1-Flash-1019:1513
Qwen4-35B-A3B~xHigh:1486
Step 5:1476
MiniMax-M3.1-Flash:1472
Hy4:1443
GPT-6.1 Terra~Max:1397
GPT-6 Luna~Max:1335
''',
    'aa_lcr_v1_1': '''
Kimi K3.1 Pro:86
Claude Opus 5.5~Max:85
Muse Wonder Full~Max:84
Claude Fable 5.2~Max:83
GPT-6 Luna~Max:83
Claude Haiku 5.5~Max:83
GPT-6.1 Terra~Max:83
Claude Sonnet 5.5~Max:83
DeepSeek-V4.1-Flash-1017~Max:83
Ling-3.1-Flash-1019:82
Muse Wonder~Max:81
MiniMax-M3.1-Flash:80
Grok 4.7~xHigh:77
''',
    'aa_omniscience_accuracy': '''
Claude Fable 5.2~Max:79
Claude Opus 5.5~Max:66
GPT-6.3 Astra~Max:65
GPT-6.2 Sol~Max:62
Gemini 4 Neon~xHigh:60
Gemini 4 Carbon~High:58
Claude Sonnet 5.5~Max:51
Gemini 4 Hydrogen~xHigh:50
Step 5:50
Hy4:50
Kimi K3.1 Pro:49
GPT-6.1 Terra~Max:48
MiniMax-M3.1-Flash:45
Qwen4-Max:44
Grok 4.7~xHigh:43
MiniMax-M4:41
Muse Wonder Full~Max:41
GPT-6 Luna~Max:40
DeepSeek-V4.1-Flash-1017~Max:40
Muse Wonder~Max:38
Claude Haiku 5.5~Max:35
Amazon Ergo:34
Ling-3.2-Flash:32
Ling-3.1-Flash-1019:27
GLM-5.4~Max:26
Muse Ember 1.1~Max:25
Qwen4-35B-A3B~xHigh:19
''',
    'aa_omniscience_non_hallucination': '''
Gemini 4 Hydrogen~xHigh:92
Gemini 4 Carbon~High:89
GLM-5.4~Max:88
Gemini 4 Neon~xHigh:86
Muse Wonder Full~Max:82
Grok 4.7~xHigh:80
Qwen4-35B-A3B~xHigh:80
Muse Wonder~Max:79
Amazon Ergo:77
Muse Ember 1.1~Max:76
Qwen4-Max:72
Claude Haiku 5.5~Max:66
GPT-6.1 Terra~Max:65
Ling-3.2-Flash:65
Step 5:64
Ling-3.1-Flash-1019:64
Kimi K3.1 Pro:63
MiniMax-M4:58
Claude Sonnet 5.5~Max:57
Claude Opus 5.5~Max:50
GPT-6.2 Sol~Max:45
Claude Fable 5.2~Max:41
GPT-6.3 Astra~Max:36
DeepSeek-V4.1-Flash-1017~Max:36
GPT-6 Luna~Max:21
Hy4:11
MiniMax-M3.1-Flash:6
''',
    'automation_bench_aa': '''
Gemini 4 Neon~xHigh:79
Gemini 4 Carbon~High:78
Claude Fable 5.2~Max:76
GPT-6.3 Astra~Max:76
Gemini 4 Hydrogen~xHigh:76
Kimi K3.1 Pro:73
Qwen4-Max:73
MiniMax-M3.1-Flash:73
Claude Sonnet 5.5~Max:72
Muse Ember 1.1~Max:72
Muse Wonder Full~Max:72
GPT-6.2 Sol~Max:71
MiniMax-M4:71
Claude Opus 5.5~Max:71
GLM-5.4~Max:70
Amazon Ergo:69
Muse Wonder~Max:69
Ling-3.1-Flash-1019:68
DeepSeek-V4.1-Flash-1017~Max:67
Hy4:66
Grok 4.7~xHigh:66
Step 5:65
Ling-3.2-Flash:64
GPT-6.1 Terra~Max:60
Qwen4-35B-A3B~xHigh:58
GPT-6 Luna~Max:53
Claude Haiku 5.5~Max:35
''',
    'code2video_aa': '''
Claude Opus 5.5~Max:1536
Claude Sonnet 5.5~Max:1443
Claude Haiku 5.5~Max:1192
Grok 4.7~xHigh:1127
GPT-6 Luna~Max:1030
Step 5:1017
Muse Wonder~Max:997
''',
    'critpt': '''
Claude Fable 5.2~Max:77
GPT-6.3 Astra~Max:72
Gemini 4 Carbon~High:69
Claude Opus 5.5~Max:68
GPT-6.1 Terra~Max:68
Gemini 4 Hydrogen~xHigh:66
GPT-6.2 Sol~Max:63
Gemini 4 Neon~xHigh:61
Claude Sonnet 5.5~Max:59
Muse Wonder Full~Max:56
GLM-5.4~Max:52
Muse Wonder~Max:51
Kimi K3.1 Pro:50
MiniMax-M4:49
Step 5:47
Muse Ember 1.1~Max:47
Claude Haiku 5.5~Max:44
Qwen4-Max:43
GPT-6 Luna~Max:43
Hy4:39
Ling-3.1-Flash-1019:39
Amazon Ergo:38
Grok 4.7~xHigh:34
MiniMax-M3.1-Flash:33
Ling-3.2-Flash:32
DeepSeek-V4.1-Flash-1017~Max:25
Qwen4-35B-A3B~xHigh:14
''',
    'frontiercode_2_0': '''
Claude Fable 5.2~Max:49
GPT-6.3 Astra~Max:48
Claude Opus 5.5~Max:47
Gemini 4 Neon~xHigh:44
GPT-6.2 Sol~Max:44
GPT-6.1 Terra~Max:42
Claude Sonnet 5.5~Max:42
Gemini 4 Carbon~High:41
Gemini 4 Hydrogen~xHigh:39
Muse Wonder Full~Max:38
Claude Haiku 5.5~Max:35
MiniMax-M4:33
Hy4:31
Muse Ember 1.1~Max:30
Grok 4.7~xHigh:29
Amazon Ergo:29
DeepSeek-V4.1-Flash-1017~Max:28
GLM-5.4~Max:28
Muse Wonder~Max:28
Qwen4-Max:26
Kimi K3.1 Pro:25
GPT-6 Luna~Max:25
Step 5:25
MiniMax-M3.1-Flash:21
Ling-3.2-Flash:17
Ling-3.1-Flash-1019:17
Qwen4-35B-A3B~xHigh:16
''',
    'frontier_physics': '''
GPT-6.3 Astra~Max:35
Claude Fable 5.2~Max:33
Gemini 4 Neon~xHigh:25
Claude Opus 5.5~Max:24
Claude Sonnet 5.5~Max:23
GPT-6.2 Sol~Max:22
Muse Wonder Full~Max:16
GPT-6.1 Terra~Max:15
Gemini 4 Hydrogen~xHigh:15
Gemini 4 Carbon~High:13
Muse Wonder~Max:10
Claude Haiku 5.5~Max:6
Grok 4.7~xHigh:6
Kimi K3.1 Pro:5
MiniMax-M4:5
Hy4:5
GPT-6 Luna~Max:3
Qwen4-Max:3
GLM-5.4~Max:2
Amazon Ergo:1
DeepSeek-V4.1-Flash-1017~Max:1
''',
    'gdp_pdf': '''
Muse Wonder Full~Max:33
GPT-6.3 Astra~Max:32
Kimi K3.1 Pro:31
Muse Wonder~Max:31
GPT-6.2 Sol~Max:30
GPT-6.1 Terra~Max:29
Gemini 4 Carbon~High:28
Gemini 4 Neon~xHigh:28
Gemini 4 Hydrogen~xHigh:28
MiniMax-M4:27
Muse Ember 1.1~Max:27
Claude Opus 5.5~Max:26
Qwen4-Max:26
Claude Sonnet 5.5~Max:26
Ling-3.2-Flash:25
Claude Fable 5.2~Max:24
GPT-6 Luna~Max:23
Hy4:22
GLM-5.4~Max:22
Claude Haiku 5.5~Max:21
MiniMax-M3.1-Flash:21
Grok 4.7~xHigh:20
Step 5:18
DeepSeek-V4.1-Flash-1017~Max:17
Amazon Ergo:16
Qwen4-35B-A3B~xHigh:16
Ling-3.1-Flash-1019:13
''',
    'gdpval_aa_v2': '''
Claude Opus 5.5~Max:1866
Kimi K3.1 Pro:1860
Muse Wonder Full~Max:1857
Claude Sonnet 5.5~Max:1838
Claude Fable 5.2~Max:1833
Qwen4-Max:1809
Muse Wonder~Max:1770
DeepSeek-V4.1-Flash-1017~Max:1746
Gemini 4 Carbon~High:1733
Grok 4.7~xHigh:1719
Ling-3.1-Flash-1019:1662
Claude Haiku 5.5~Max:1629
GPT-6.2 Sol~Max:1549
GPT-6.1 Terra~Max:1476
MiniMax-M3.1-Flash:1469
GPT-6 Luna~Max:1446
''',
    'hle_diamond': '''
Claude Fable 5.2~Max:80
GPT-6.3 Astra~Max:74
Gemini 4 Neon~xHigh:71
Gemini 4 Carbon~High:69
Claude Opus 5.5~Max:68
GPT-6.2 Sol~Max:64
Gemini 4 Hydrogen~xHigh:59
Claude Sonnet 5.5~Max:53
Muse Wonder Full~Max:49
GPT-6.1 Terra~Max:47
Qwen4-Max:45
MiniMax-M4:44
Step 5:44
Muse Wonder~Max:39
Kimi K3.1 Pro:37
GLM-5.4~Max:37
Hy4:33
Claude Haiku 5.5~Max:30
Muse Ember 1.1~Max:29
MiniMax-M3.1-Flash:28
DeepSeek-V4.1-Flash-1017~Max:25
Grok 4.7~xHigh:23
GPT-6 Luna~Max:22
Amazon Ergo:21
Ling-3.2-Flash:19
Ling-3.1-Flash-1019:17
Qwen4-35B-A3B~xHigh:11
''',
    'harvey_lab_aa': '''
GPT-6.3 Astra~Max:18
Muse Wonder Full~Max:13
GPT-6.2 Sol~Max:11
Muse Wonder~Max:10
Grok 4.7~xHigh:9
Qwen4-Max:9
Claude Fable 5.2~Max:7
Gemini 4 Neon~xHigh:6
Claude Opus 5.5~Max:4
Gemini 4 Carbon~High:4
GPT-6 Luna~Max:3
Claude Sonnet 5.5~Max:3
Claude Haiku 5.5~Max:1
''',
    'hle': '''
Claude Fable 5.2~Max:74
Claude Opus 5.5~Max:61
Claude Sonnet 5.5~Max:55
Muse Wonder Full~Max:54
Kimi K3.1 Pro:52
Muse Wonder~Max:50
MiniMax-M3.1-Flash:48
GPT-6.1 Terra~Max:46
Claude Haiku 5.5~Max:44
Ling-3.1-Flash-1019:43
DeepSeek-V4.1-Flash-1017~Max:43
Grok 4.7~xHigh:43
GPT-6 Luna~Max:39
''',
    'mka_climb_wsr': '''
Claude Fable 5.2~Max:57
Gemini 4 Neon~xHigh:56
GPT-6.3 Astra~Max:56
Gemini 4 Carbon~High:54
Claude Opus 5.5~Max:53
Claude Sonnet 5.5~Max:52
Muse Wonder~Max:47
Kimi K3.1 Pro:44
GPT-6.1 Terra~Max:44
Claude Haiku 5.5~Max:41
Grok 4.7~xHigh:40
DeepSeek-V4.1-Flash-1017~Max:39
GPT-6 Luna~Max:37
MiniMax-M3.1-Flash:33
''',
    'mlcr_aa': '''
Claude Fable 5.2~Max:44
Claude Sonnet 5.5~Max:42
Kimi K3.1 Pro:38
GPT-6.2 Sol~Max:37
Claude Haiku 5.5~Max:35
MiniMax-M4:34
Step 5:33
Hy4:33
Gemini 4 Neon~xHigh:32
GPT-6.1 Terra~Max:31
Amazon Ergo:31
Claude Opus 5.5~Max:28
DeepSeek-V4.1-Flash-1017~Max:27
GPT-6 Luna~Max:26
Muse Ember 1.1~Max:23
Muse Wonder Full~Max:22
Muse Wonder~Max:22
Gemini 4 Hydrogen~xHigh:21
GLM-5.4~Max:21
Grok 4.7~xHigh:20
Gemini 4 Carbon~High:19
Qwen4-Max:19
MiniMax-M3.1-Flash:17
Ling-3.1-Flash-1019:15
Ling-3.2-Flash:12
Qwen4-35B-A3B~xHigh:6
''',
    'terminal_bench_4_1_cheating_adjusted': '''
Kimi K3.1 Pro:68
GPT-6.3 Astra~Max:66
Gemini 4 Carbon~High:66
Gemini 4 Neon~xHigh:65
Claude Sonnet 5.5~Max:65
Claude Fable 5.2~Max:62
GPT-6.2 Sol~Max:60
GPT-6.1 Terra~Max:59
Claude Opus 5.5~Max:57
MiniMax-M4:56
Muse Wonder Full~Max:56
Gemini 4 Hydrogen~xHigh:55
Muse Ember 1.1~Max:54
Muse Wonder~Max:54
Amazon Ergo:49
Qwen4-Max:47
GLM-5.4~Max:46
Step 5:44
Hy4:38
Ling-3.2-Flash:35
Ling-3.1-Flash-1019:33
Claude Haiku 5.5~Max:33
DeepSeek-V4.1-Flash-1017~Max:32
MiniMax-M3.1-Flash:26
Grok 4.7~xHigh:24
Qwen4-35B-A3B~xHigh:21
GPT-6 Luna~Max:13
''',
    'terminal_bench_science_0_1': '''
GPT-6.3 Astra~Max:83
Claude Fable 5.2~Max:73
Gemini 4 Neon~xHigh:70
GPT-6.2 Sol~Max:68
Gemini 4 Carbon~High:65
Claude Opus 5.5~Max:59
GPT-6.1 Terra~Max:58
Claude Sonnet 5.5~Max:53
Gemini 4 Hydrogen~xHigh:50
MiniMax-M4:43
Muse Wonder Full~Max:37
Kimi K3.1 Pro:34
Muse Ember 1.1~Max:27
Muse Wonder~Max:26
GLM-5.4~Max:25
Qwen4-Max:23
Step 5:23
Claude Haiku 5.5~Max:20
Amazon Ergo:20
Ling-3.2-Flash:19
Hy4:13
DeepSeek-V4.1-Flash-1017~Max:13
Grok 4.7~xHigh:11
GPT-6 Luna~Max:9
Qwen4-35B-A3B~xHigh:5
Ling-3.1-Flash-1019:4
MiniMax-M3.1-Flash:3
''',
    'vials_aa': '''
Claude Fable 5.2~Max:67
Gemini 4 Carbon~High:64
GPT-6.2 Sol~Max:63
Claude Opus 5.5~Max:61
GPT-6.1 Terra~Max:60
Claude Sonnet 5.5~Max:60
Muse Wonder~Max:55
Claude Haiku 5.5~Max:49
Kimi K3.1 Pro:45
DeepSeek-V4.1-Flash-1017~Max:40
Grok 4.7~xHigh:38
MiniMax-M3.1-Flash:30
GPT-6 Luna~Max:27
''',
}

OLD_CRITPT = '''
Claude Fable 5.2~Max:35
Muse Wonder Full~Max:33
Claude Opus 5.5~Max:32
Claude Sonnet 5.5~Max:31
Muse Wonder~Max:28
GPT-6.1 Terra~Max:28
Ling-3.1-Flash-1019:26
Kimi K3.1 Pro:25
DeepSeek-V4.1-Flash-1017~Max:24
MiniMax-M2.1-Flash:22
GPT-6 Luna~Max:19
Claude Haiku 5.5~Max:19
Grok 4.7~xHigh:18
'''

GPT_OFFICIAL = {
    'vals_index': '''
GPT-6.3 Astra:71.7
Claude Opus 5.5:68.6
Claude Fable 5.2:70.4
Gemini 4 Neon:69.8
''',
    'aa_intelligence_index_v5_0_2': '''
GPT-6.3 Astra:64.0
Claude Opus 5.5:59.1
Claude Fable 5.2:64.8
Gemini 4 Neon:61.5
''',
    'terminal_bench_4_1_cheating_adjusted': '''
GPT-6.3 Astra:67.3
Claude Opus 5.5:65.8
Claude Fable 5.2:65.8
Gemini 4 Neon:61.2
''',
    'frontiercode_2_0': '''
GPT-6.3 Astra:48.4
Claude Opus 5.5:46.9
Claude Fable 5.2:48.8
Gemini 4 Neon:44.4
''',
    'vals_code_migration_v1_1': '''
GPT-6.3 Astra:89.6
Claude Opus 5.5:80.5
Claude Fable 5.2:85.8
Gemini 4 Neon:75.8
''',
    'terminal_bench_science_0_1': '''
GPT-6.3 Astra:78.9
Claude Opus 5.5:63.3
Claude Fable 5.2:74.6
Gemini 4 Neon:70.5
''',
    'harvey_lab_aa': '''
GPT-6.3 Astra:17.5
Claude Opus 5.5:4.2
Claude Fable 5.2:7.2
Gemini 4 Neon:5.8
''',
    'julius_deepfinance': '''
GPT-6.3 Astra:64.7
Claude Opus 5.5:54.8
Claude Fable 5.2:62.0
''',
    'internal_data_science_tasks': '''
GPT-6.3 Astra:51.0
Claude Opus 5.5:38.9
Claude Fable 5.2:43.5
Gemini 4 Neon:45.7
''',
    'kernelgen_1p': '''
GPT-6.3 Astra~Persistent (24h):76.5
GPT-6.3 Astra~Max:60.8
GPT-6.2 Astra~Max:39.0
''',
    'math_open_internal': '''
GPT-6.3 Astra~Persistent (24h):78.5
GPT-6.3 Astra~Max:67.3
GPT-6.2 Astra~Max:41.9
''',
}

DS_TABLE = {
    'terminal_bench_4_1_cheating_adjusted': '''
DeepSeek-V4.1-Flash-1214:61.1
DeepSeek-V4.1-Flash-1017:39.2
MiniMax-M4:56.6
Kimi K3.1 Pro:68.2
GPT-6.2 Sol:61.5
Claude Opus 5.5:66.4
''',
    'terminal_bench_science_0_1': '''
DeepSeek-V4.1-Flash-1214:46.5
DeepSeek-V4.1-Flash-1017:11.3
MiniMax-M4:42.9
Kimi K3.1 Pro:38.1
GPT-6.2 Sol:67.1
Claude Opus 5.5:63.3
''',
    'swe_sweep_provider_harness': '''
DeepSeek-V4.1-Flash-1214:13.1
DeepSeek-V4.1-Flash-1017:4.9
MiniMax-M4:3.9
Kimi K3.1 Pro:2.9
GPT-6.2 Sol:11.6
Claude Opus 5.5:10.1
''',
    'osworld_2_1': '''
DeepSeek-V4.1-Flash-1214:83.3
DeepSeek-V4.1-Flash-1017:74.9
MiniMax-M4:80.0
Kimi K3.1 Pro:79.6
GPT-6.2 Sol:75.5
Claude Opus 5.5:87.2
''',
    'thu_research_math': '''
DeepSeek-V4.1-Flash-1214:65.7
DeepSeek-V4.1-Flash-1017:42.7
MiniMax-M4:44.3
Kimi K3.1 Pro:53.9
GPT-6.2 Sol:86.2
Claude Opus 5.5:81.3
''',
}

NEW_BENCHMARKS = {
    'aa_intelligence_index_v5_0_2': ('General Agent', 'AA Intelligence Index v5.0.2'),
    'vals_code_migration_v1_1': ('Coding Agent', 'Vals Code Migration v1.1'),
    'julius_deepfinance': ('General Agent', 'Julius DeepFinance'),
    'math_open_internal': ('Knowledge & Reasoning', 'Math Open Problems (Internal)'),
    'thu_research_math': ('Knowledge & Reasoning', 'THU-ResearchMath'),
}

MODE_ALIASES = {
    'Claude Opus 5.5': {'Max': 'Max with fallback'},
    'Claude Sonnet 5.5': {'Max': 'Max with fallback'},
    'Gemini 4 Neon': {'xHigh': 'High'},
    'Gemini 4 Hydrogen': {'xHigh': 'High'},
    'GPT-6.2 Astra': {'Max': 'Max reasoning effort'},
    'GPT-6.2 Sol': {'Max': 'Max reasoning effort'},
    'GPT-6 Luna': {'Max': ''},
    'GPT-6.1 Terra': {'Max': 'Max'},
    'Kimi K3.1 Pro': {'Max': 'Max thinking effort'},
    'DeepSeek-V4.1-Flash-1017': {'Max': ''},
    'GLM-5.4': {'Max': ''},
    'MiniMax-M4': {'Max': ''},
}

MODEL_ALIASES = {
    'Tencent Hy4': 'Hy4',
    'MiniMax M3.1 Flash': 'MiniMax-M3.1-Flash',
    'MiniMax-M2.1-Flash': 'MiniMax-M2.1',
}


from add_muse11_ergo_scores import MODE_PREF

NEW_MODEL_ROWS = {
    ('GPT-6.3 Astra', 'Max'): {
        'company': 'OpenAI', 'model': 'GPT-6.3 Astra', 'mode': 'Max',
        'released': '2026-12-14', 'sources': [], 'scores': {},
    },
    ('GPT-6.3 Astra', 'Persistent (24h)'): {
        'company': 'OpenAI', 'model': 'GPT-6.3 Astra', 'mode': 'Persistent (24h)',
        'released': '2026-12-14', 'sources': [], 'scores': {},
    },
    ('DeepSeek-V4.1-Flash-1214', ''): {
        'company': 'DeepSeek', 'model': 'DeepSeek-V4.1-Flash-1214', 'mode': '',
        'released': '2026-12-14', 'sources': [], 'scores': {},
    },
}


def parse_block(block):
    parsed = []
    for line in block.strip().splitlines():
        if not line.strip():
            continue
        head, value = line.strip().rsplit(':', 1)
        model, _, mode = head.partition('~')
        parsed.append((MODEL_ALIASES.get(model, model), mode or None, value))
    return parsed


def choose_row(by_model, model, mode, created):
    pool = by_model.get(model)
    if pool:
        if mode:
            wanted = MODE_ALIASES.get(model, {}).get(mode, mode)
            exact = [row for row in pool if (row.get('mode') or '') == wanted]
            if exact:
                return max(exact, key=lambda row: len(row.get('scores') or {}))
        else:
            preferences = MODE_PREF.get(model, [])
            if model == 'GPT-6.3 Astra':
                preferences = ['Max']
            for wanted in preferences:
                exact = [row for row in pool if (row.get('mode') or '') == wanted]
                if exact:
                    return max(exact, key=lambda row: len(row.get('scores') or {}))
            return max(pool, key=lambda row: len(row.get('scores') or {}))
    spec = NEW_MODEL_ROWS.get((model, mode or ''))
    if not spec:
        return None
    return {key: (value.copy() if isinstance(value, (dict, list)) else value)
            for key, value in spec.items()}


def upsert(row, bench, value, source):
    label, url = source
    entry = {'value': value, 'source_label': label, 'source_url': url}
    scores = row.setdefault('scores', {})
    entries = scores.setdefault(bench, [])
    matches = [index for index, item in enumerate(entries) if item.get('source_label') == label]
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
    return status


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    for key, (category, label) in NEW_BENCHMARKS.items():
        target = next(cat for cat in data['categories'] if cat['name'] == category)
        if not any(column['key'] == key for column in target['columns']):
            target['columns'].append({'key': key, 'label': label})
        assert all(key not in collection['keys'] for collection in data['collections'].values())

    source_entries = [
        ('gpt63_astra', 'GPT-6.3 Astra report', 'GPT-6.3 Astra', 'https://openai.com'),
        ('deepseek_v41_flash_1214', 'DeepSeek-V4.1-Flash-1214 report',
         'DeepSeek-V4.1-Flash-1214', 'https://api-docs.deepseek.com/'),
    ]
    for source_id, label, short_label, url in source_entries:
        if not any(source.get('id') == source_id for source in data['sources']):
            data['sources'].append({
                'id': source_id, 'label': label, 'short_label': short_label, 'url': url,
            })

    by_model = {}
    for row in data['rows']:
        by_model.setdefault(row['model'], []).append(row)
    created = []
    stats = {}
    unknown_models = set()
    unknown_modes = set()

    def process(blocks, source):
        for bench, block in blocks.items():
            for model, mode, value in parse_block(block):
                row = choose_row(by_model, model, mode, created)
                if row is None:
                    if model not in by_model:
                        unknown_models.add(model)
                    else:
                        unknown_modes.add(f'{model}~{mode}')
                    continue
                if all(existing is not row for existing in by_model.get(model, [])):
                    data['rows'].append(row)
                    by_model.setdefault(model, []).append(row)
                    created.append((model, row['mode']))
                status = upsert(row, bench, value, source)
                stats[status] = stats.get(status, 0) + 1

    process(AA_CHARTS, AA_SOURCE)
    process({'critpt': OLD_CRITPT}, OLD_CRITPT_SOURCE)
    process(GPT_OFFICIAL, GPT_SOURCE)
    process(DS_TABLE, DS_SOURCE)

    assert all(key not in collection['keys']
               for key in NEW_BENCHMARKS for collection in data['collections'].values())
    print('stats:', stats)
    print('created rows:', created)
    print('unknown models:', sorted(unknown_models))
    print('unknown modes:', sorted(unknown_modes))
    print('total rows:', len(data['rows']))
    if not args.dry_run:
        YML_PATH.write_text(yaml.dump(data, default_flow_style=False, allow_unicode=True,
                                      sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
