#!/usr/bin/env python3
"""Import every model score in the Muse Ember 1.1 and Amazon Ergo report captures."""
import argparse
from pathlib import Path

import yaml

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
AA_SOURCE = ('Artificial Analysis', 'https://artificialanalysis.ai')
MUSE_SOURCE = ('Muse Ember 1.1 report', 'https://ai.meta.com/')
AMAZON_SOURCE = ('Amazon Ergo report', 'https://www.amazon.science/')
DISPLAY_ONLY_BENCHMARKS = {'ai_swe_time_per_task_minutes', 'ai_swe_cost_per_task_usd'}

AA_DATA = {
    'aa_3d_pct': '''
GPT-6.2 Astra:1318
Claude Fable 5.2~Max:1271
GPT-6.2 Sol:1259
Gemini 4 Neon:1246
Claude Sonnet 5.5:1204
Claude Opus 5.5:1202
Gemini 4 Carbon:1200
Gemini 4 Hydrogen:1196
Muse Ember 1.1:1150
Kimi K3.1 Pro:1112
Muse Spark 1.3:1032
Muse Ember:1013
Step 5:1008
Amazon Ergo:1006
GPT-6 Luna:1000
Claude Haiku 5.5:998
Grok 4.7~xHigh:992
MiMo-V2.6-Pro:983
Qwen3.8-Max-0902:954
Step 5 Preview:859
GLM-5.3:794
''',
    'aa_briefcase': '''
Claude Sonnet 5.5:1810
Claude Opus 5.5:1794
Claude Fable 5.2~Max:1779
Claude Fable 5.2~xHigh:1734
Muse Wonder Full:1729
Gemini 4 Neon:1697
Qwen4-Max:1684
Kimi K3.1 Pro:1671
Muse Wonder:1659
GLM-5.4:1653
GPT-6.2 Astra:1641
Grok 4.7~xHigh:1633
Amazon Ergo:1630
MiniMax-M4:1629
Gemini 4 Carbon:1611
GPT-6.2 Sol:1611
Qwen3.8-Max-0902:1600
Muse Spark 1.3:1581
Muse Ember 1.1:1571
DeepSeek-V4.1-Flash-1017:1570
Claude Haiku 5.5:1570
Gemini 4 Hydrogen:1566
Ling-3.2-Flash:1534
Muse Ember:1516
Ling-3.1-Flash-1019:1515
MiMo-V2.6-Pro:1511
GLM-5.3:1497
Qwen4-35B-A3B~xHigh:1485
Step 5:1478
MiniMax-M3.1-Flash:1475
JoyAI-VL-Preview:1462
Hy4:1444
Step 5 Preview:1421
GPT-6.1 Terra:1397
Mistral Large 4~High:1346
Ling-3.2-air:1339
GPT-6 Luna:1335
''',
    'aa_omniscience_accuracy': '''
Claude Fable 5.2~Max:79
Claude Fable 5.2~xHigh:78
GPT-6.2 Astra:69
Claude Opus 5.5:66
GPT-6.2 Sol:62
Gemini 4 Neon:60
Gemini 4 Carbon:58
Claude Sonnet 5.5:51
Gemini 4 Hydrogen:50
Step 5:50
Hy4:50
Kimi K3.1 Pro:49
GPT-6.1 Terra:48
MiniMax-M3.1-Flash:45
Qwen4-Max:44
Grok 4.7~xHigh:43
MiniMax-M4:41
Muse Wonder Full:41
GPT-6 Luna:40
DeepSeek-V4.1-Flash-1017:40
Muse Wonder:38
Muse Spark 1.3:38
Step 5 Preview:36
MiMo-V2.6-Pro:35
Claude Haiku 5.5:35
Amazon Ergo:34
JoyAI-VL-Preview:34
GLM-5.3:32
Ling-3.2-Flash:32
Qwen3.8-Max-0902:30
Ling-3.1-Flash-1019:27
GLM-5.4:26
Mistral Large 4~High:26
Muse Ember 1.1:25
Ling-3.2-air:24
Muse Ember:21
Qwen4-35B-A3B~xHigh:19
''',
    'aa_omniscience_non_hallucination': '''
Gemini 4 Hydrogen:92
Gemini 4 Carbon:89
GLM-5.4:88
Gemini 4 Neon:86
Muse Ember:83
Muse Wonder Full:82
Grok 4.7~xHigh:80
Qwen4-35B-A3B~xHigh:80
Muse Wonder:79
Amazon Ergo:77
Muse Ember 1.1:76
Muse Spark 1.3:75
Qwen3.8-Max-0902:73
Mistral Large 4~High:72
Qwen4-Max:72
Step 5 Preview:69
Claude Haiku 5.5:66
GPT-6.1 Terra:65
Ling-3.2-Flash:65
Step 5:64
Ling-3.1-Flash-1019:64
Kimi K3.1 Pro:63
GLM-5.3:61
MiniMax-M4:58
Claude Sonnet 5.5:57
Ling-3.2-air:51
Claude Opus 5.5:50
GPT-6.2 Sol:45
GPT-6.2 Astra:41
Claude Fable 5.2~Max:41
MiMo-V2.6-Pro:40
Claude Fable 5.2~xHigh:40
DeepSeek-V4.1-Flash-1017:36
JoyAI-VL-Preview:35
GPT-6 Luna:21
Hy4:11
MiniMax-M3.1-Flash:6
''',
    'automation_bench_aa': '''
Gemini 4 Neon:79
Gemini 4 Carbon:78
GPT-6.2 Astra:77
Claude Fable 5.2~Max:76
Gemini 4 Hydrogen:76
Claude Fable 5.2~xHigh:74
Kimi K3.1 Pro:73
Qwen4-Max:73
MiniMax-M3.1-Flash:73
Claude Sonnet 5.5:72
Muse Ember 1.1:72
Muse Wonder Full:71
GPT-6.2 Sol:71
MiniMax-M4:71
Claude Opus 5.5:70
GLM-5.4:69
Amazon Ergo:69
Muse Wonder:68
Muse Ember:68
Ling-3.1-Flash-1019:68
DeepSeek-V4.1-Flash-1017:67
Hy4:66
Grok 4.7~xHigh:66
Step 5:65
Ling-3.2-Flash:64
GLM-5.3:62
JoyAI-VL-Preview:62
Ling-3.2-air:61
GPT-6.1 Terra:60
MiMo-V2.6-Pro:59
Qwen4-35B-A3B~xHigh:58
Muse Spark 1.3:58
Mistral Large 4~High:58
Qwen3.8-Max-0902:56
GPT-6 Luna:53
Step 5 Preview:51
Claude Haiku 5.5:35
''',
    'terminal_bench_science_0_1': '''
GPT-6.2 Astra:78
Claude Fable 5.2~Max:73
Gemini 4 Neon:70
Claude Fable 5.2~xHigh:68
GPT-6.2 Sol:68
Gemini 4 Carbon:65
Claude Opus 5.5:59
GPT-6.1 Terra:58
Claude Sonnet 5.5:53
Gemini 4 Hydrogen:50
MiniMax-M4:43
Muse Wonder Full:37
Kimi K3.1 Pro:34
Muse Ember 1.1:27
Muse Wonder:26
GLM-5.4:25
Qwen4-Max:23
Step 5:23
Claude Haiku 5.5:20
Muse Ember:20
Amazon Ergo:20
Ling-3.2-Flash:19
Hy4:13
DeepSeek-V4.1-Flash-1017:13
Qwen3.8-Max-0902:12
Grok 4.7~xHigh:11
Muse Spark 1.3:11
GLM-5.3:10
GPT-6 Luna:9
MiMo-V2.6-Pro:6
Qwen4-35B-A3B~xHigh:5
Ling-3.1-Flash-1019:4
Mistral Large 4~High:4
JoyAI-VL-Preview:4
Ling-3.2-air:4
MiniMax-M3.1-Flash:3
Step 5 Preview:2
''',
    'frontiercode_2_0': '''
Claude Fable 5.2~Max:49
Claude Fable 5.2~xHigh:48
Claude Opus 5.5:47
GPT-6.2 Astra:45
Gemini 4 Neon:44
GPT-6.2 Sol:44
GPT-6.1 Terra:42
Claude Sonnet 5.5:42
Gemini 4 Carbon:41
Gemini 4 Hydrogen:39
Muse Wonder Full:38
Claude Haiku 5.5:35
MiniMax-M4:33
Hy4:31
Muse Ember 1.1:30
Grok 4.7~xHigh:29
Amazon Ergo:29
DeepSeek-V4.1-Flash-1017:28
GLM-5.4:28
Muse Wonder:28
Muse Ember:27
Qwen4-Max:26
Kimi K3.1 Pro:25
GPT-6 Luna:25
Step 5:25
MiMo-V2.6-Pro:24
Qwen3.8-Max-0902:24
Muse Spark 1.3:23
GLM-5.3:22
MiniMax-M3.1-Flash:21
JoyAI-VL-Preview:19
Ling-3.2-Flash:17
Ling-3.1-Flash-1019:17
Qwen4-35B-A3B~xHigh:16
Mistral Large 4~High:15
Step 5 Preview:12
Ling-3.2-air:8
''',
    'critpt': '''
Claude Fable 5.2~Max:77
Claude Fable 5.2~xHigh:74
GPT-6.2 Astra:72
Gemini 4 Carbon:69
Claude Opus 5.5:68
GPT-6.1 Terra:68
Gemini 4 Hydrogen:66
GPT-6.2 Sol:63
Gemini 4 Neon:61
Claude Sonnet 5.5:59
Muse Wonder Full:56
GLM-5.4:52
Muse Wonder:51
Kimi K3.1 Pro:50
MiniMax-M4:49
Muse Spark 1.3:48
Step 5:47
Muse Ember 1.1:47
Claude Haiku 5.5:44
Qwen4-Max:43
GPT-6 Luna:43
Hy4:39
Muse Ember:39
Ling-3.1-Flash-1019:39
Amazon Ergo:38
MiMo-V2.6-Pro:34
Grok 4.7~xHigh:34
GLM-5.3:34
Step 5 Preview:33
MiniMax-M3.1-Flash:33
JoyAI-VL-Preview:32
Ling-3.2-Flash:32
Qwen3.8-Max-0902:30
Ling-3.2-air:28
Mistral Large 4~High:27
DeepSeek-V4.1-Flash-1017:25
Qwen4-35B-A3B~xHigh:14
''',
    'terminal_bench_4_1_cheating_adjusted': '''
Kimi K3.1 Pro:68
Gemini 4 Carbon:66
Gemini 4 Neon:65
Claude Sonnet 5.5:65
GPT-6.2 Astra:65
Claude Fable 5.2~Max:62
Claude Fable 5.2~xHigh:62
GPT-6.2 Sol:60
Claude Opus 5.5:59
GPT-6.1 Terra:57
MiniMax-M4:56
Muse Wonder Full:56
Gemini 4 Hydrogen:55
Muse Ember 1.1:54
Muse Wonder:54
Amazon Ergo:49
Qwen4-Max:47
GLM-5.4:46
Step 5:44
Muse Ember:42
GLM-5.3:41
Qwen3.8-Max-0902:39
Hy4:38
MiMo-V2.6-Pro:35
Ling-3.2-Flash:35
Step 5 Preview:34
Ling-3.1-Flash-1019:33
Claude Haiku 5.5:33
Muse Spark 1.3:33
DeepSeek-V4.1-Flash-1017:32
Ling-3.2-air:27
MiniMax-M3.1-Flash:26
Mistral Large 4~High:25
Grok 4.7~xHigh:24
JoyAI-VL-Preview:23
Qwen4-35B-A3B~xHigh:21
GPT-6 Luna:13
''',
    'gdp_pdf': '''
Muse Wonder Full:33
Kimi K3.1 Pro:31
Muse Wonder:31
GPT-6.2 Sol:30
GPT-6.2 Astra:30
GPT-6.1 Terra:29
Gemini 4 Carbon:28
Gemini 4 Neon:28
Gemini 4 Hydrogen:28
MiniMax-M4:27
Muse Ember 1.1:27
Muse Spark 1.3:27
Claude Opus 5.5:26
Qwen4-Max:26
Claude Sonnet 5.5:26
Ling-3.2-Flash:25
Claude Fable 5.2~Max:24
GPT-6 Luna:23
Qwen3.8-Max-0902:23
Muse Ember:23
Hy4:22
GLM-5.4:22
Claude Fable 5.2~xHigh:21
Claude Haiku 5.5:21
MiniMax-M3.1-Flash:21
JoyAI-VL-Preview:21
Grok 4.7~xHigh:20
MiMo-V2.6-Pro:19
Step 5:18
Mistral Large 4~High:18
DeepSeek-V4.1-Flash-1017:17
Amazon Ergo:16
Ling-3.2-air:16
Qwen4-35B-A3B~xHigh:16
Step 5 Preview:15
Ling-3.1-Flash-1019:13
GLM-5.3:11
''',
    'hle_diamond': '''
Claude Fable 5.2~Max:80
Claude Fable 5.2~xHigh:76
GPT-6.2 Astra:72
Gemini 4 Neon:71
Gemini 4 Carbon:69
Claude Opus 5.5:68
GPT-6.2 Sol:64
Gemini 4 Hydrogen:59
Claude Sonnet 5.5:53
Muse Wonder Full:49
GPT-6.1 Terra:47
Qwen4-Max:45
MiniMax-M4:44
Step 5:44
Muse Wonder:39
Kimi K3.1 Pro:37
GLM-5.4:37
Muse Spark 1.3:34
Hy4:33
Claude Haiku 5.5:30
Muse Ember 1.1:29
MiniMax-M3.1-Flash:28
JoyAI-VL-Preview:27
DeepSeek-V4.1-Flash-1017:25
Muse Ember:25
Step 5 Preview:24
Qwen3.8-Max-0902:24
Grok 4.7~xHigh:23
GPT-6 Luna:22
Amazon Ergo:21
Ling-3.2-Flash:19
GLM-5.3:18
Mistral Large 4~High:17
Ling-3.1-Flash-1019:17
MiMo-V2.6-Pro:15
Qwen4-35B-A3B~xHigh:11
Ling-3.2-air:11
''',
    'gdpval_aa_v2': '''
Claude Opus 5.5:1866
Kimi K3.1 Pro:1858
Muse Wonder Full:1857
Claude Sonnet 5.5:1838
Claude Fable 5.2~Max:1830
Qwen4-Max:1810
Muse Wonder:1770
Claude Fable 5.2~xHigh:1754
DeepSeek-V4.1-Flash-1017:1746
Gemini 4 Carbon:1733
Grok 4.7~xHigh:1719
MiMo-V2.6-Pro:1694
Muse Spark 1.3:1681
Qwen3.8-Max-0902:1678
Ling-3.1-Flash-1019:1662
GLM-5.3:1657
Claude Haiku 5.5:1629
Step 5 Preview:1593
GPT-6.2 Astra:1563
GPT-6.2 Sol:1551
GPT-6.1 Terra:1476
MiniMax-M3.1-Flash:1470
GPT-6 Luna:1446
''',
    'frontier_physics': '''
Claude Fable 5.2~Max:33
GPT-6.2 Astra:26
Gemini 4 Neon:25
Claude Opus 5.5:24
Claude Sonnet 5.5:23
GPT-6.2 Sol:22
Muse Wonder Full:16
GPT-6.1 Terra:15
Gemini 4 Hydrogen:15
Gemini 4 Carbon:13
Muse Wonder:10
Claude Haiku 5.5:6
Grok 4.7~xHigh:6
Kimi K3.1 Pro:5
Hy4:5
Muse Ember:3
GPT-6 Luna:3
Qwen4-Max:3
Mistral Large 4~High:2
GLM-5.3:2
MiMo-V2.6-Pro:2
Amazon Ergo:1
DeepSeek-V4.1-Flash-1017:1
''',
    'mka_climb_wsr': '''
Claude Fable 5.2~Max:57
Gemini 4 Neon:56
Gemini 4 Carbon:54
Claude Opus 5.5:53
GPT-6.2 Astra:53
Claude Sonnet 5.5:52
Muse Wonder:47
Kimi K3.1 Pro:44
GPT-6.1 Terra:44
Claude Haiku 5.5:41
Grok 4.7~xHigh:40
DeepSeek-V4.1-Flash-1017:39
Qwen3.8-Max-0902:37
MiMo-V2.6-Pro:37
GPT-6 Luna:37
Mistral Large 4~High:35
MiniMax-M3.1-Flash:33
Step 5 Preview:28
''',
    'vials_aa': '''
Claude Fable 5.2~Max:67
GPT-6.2 Astra:66
Gemini 4 Carbon:64
GPT-6.2 Sol:63
Claude Opus 5.5:61
GPT-6.1 Terra:60
Claude Sonnet 5.5:60
Muse Wonder:55
Claude Haiku 5.5:49
Kimi K3.1 Pro:45
MiMo-V2.6-Pro:43
DeepSeek-V4.1-Flash-1017:40
Grok 4.7~xHigh:38
Qwen3.8-Max-0902:32
MiniMax-M3.1-Flash:30
GPT-6 Luna:27
Mistral Large 4~High:20
''',
    'harvey_lab_aa': '''
GPT-6.2 Astra:15
Muse Wonder Full:13
GPT-6.2 Sol:11
Muse Wonder:10
Grok 4.7~xHigh:9
Qwen4-Max:9
Muse Spark 1.3:9
Claude Fable 5.2~Max:7
Gemini 4 Neon:6
Claude Opus 5.5:4
Claude Fable 5.2~xHigh:4
Gemini 4 Carbon:4
GPT-6 Luna:3
Claude Sonnet 5.5:3
Ling-3.2-air:1
Claude Haiku 5.5:1
GLM-5.3:0
''',
    'mlcr_aa': '''
Claude Fable 5.2~Max:44
Claude Sonnet 5.5:42
GPT-6.2 Astra:39
Kimi K3.1 Pro:38
GPT-6.2 Sol:37
Claude Haiku 5.5:35
MiniMax-M4:34
Step 5:33
Hy4:33
Gemini 4 Neon:32
GPT-6.1 Terra:31
Amazon Ergo:31
Claude Opus 5.5:28
DeepSeek-V4.1-Flash-1017:27
GPT-6 Luna:26
Muse Wonder Full:22
Muse Wonder:22
Gemini 4 Hydrogen:21
GLM-5.4:21
Grok 4.7~xHigh:20
Qwen3.8-Max-0902:20
Gemini 4 Carbon:19
Qwen4-Max:19
Step 5 Preview:18
Muse Ember:18
Mistral Large 4~High:18
GLM-5.3:17
MiniMax-M3.1-Flash:17
Ling-3.1-Flash-1019:15
Muse Spark 1.3:14
MiMo-V2.6-Pro:13
Ling-3.2-Flash:12
Qwen4-35B-A3B~xHigh:6
''',
    'aa_lcr_v1_1': '''
Step 5 Preview:88
MiMo-V2.6-Pro:86
Kimi K3.1 Pro:86
Claude Opus 5.5:85
Muse Wonder Full:84
Claude Fable 5.2~Max:83
GPT-6 Luna:83
Muse Spark 1.3:83
Claude Fable 5.2~xHigh:83
Claude Haiku 5.5:83
GPT-6.1 Terra:83
Claude Sonnet 5.5:83
DeepSeek-V4.1-Flash-1017:83
Ling-3.1-Flash-1019:82
Muse Wonder:81
Qwen3.8-Max-0902:80
GLM-5.3:80
MiniMax-M3.1-Flash:80
Grok 4.7~xHigh:77
''',
    'code2video_aa': '''
Claude Opus 5.5:1536
Claude Sonnet 5.5:1443
Claude Haiku 5.5:1192
Grok 4.7~xHigh:1127
MiMo-V2.6-Pro:1052
GLM-5.3:1034
GPT-6 Luna:1030
Qwen3.8-Max-0902:1021
Muse Spark 1.3:1019
Step 5:1017
Muse Wonder:997
Step 5 Preview:821
''',
    'mmmu_pro': '''
GPT-6.2 Astra:89
Claude Opus 5.5:88
GPT-6.1 Terra:85
Kimi K3.1 Pro:84
Qwen3.8-Max-0902:83
MiniMax-M4:81
DeepSeek-V4.1-Flash-1017:81
GPT-6 Luna:80
GLM-5.4:79
MiniMax-M3.1-Flash:79
Step 5 Preview:76
Qwen4-35B-A3B~xHigh:76
Step 5:76
''',
    'hle': '''
Claude Fable 5.2~Max:74
Claude Fable 5.2~xHigh:69
Claude Opus 5.5:61
Claude Sonnet 5.5:55
Muse Wonder Full:54
Kimi K3.1 Pro:52
Muse Wonder:50
MiMo-V2.6-Pro:49
Muse Spark 1.3:49
MiniMax-M3.1-Flash:48
Step 5 Preview:46
GPT-6.1 Terra:46
Claude Haiku 5.5:44
Ling-3.1-Flash-1019:43
DeepSeek-V4.1-Flash-1017:43
Grok 4.7~xHigh:43
Qwen3.8-Max-0902:43
GLM-5.3:42
GPT-6 Luna:39
''',
}

MUSE_DATA = {
    'automation_bench_aa': '''
Muse Ember 1.1:42.2
Muse Ember:37.8
Claude Haiku 5.5:13.9
GPT-6 Luna:20.2
''',
    'agents_last_exam': '''
Muse Ember 1.1:66.4
Muse Ember:61.6
Claude Haiku 5.5:57.0
GPT-6 Luna:57.1
''',
    'personal_superintelligence_index': '''
Muse Ember 1.1:50.6
Muse Ember:46.7
Claude Haiku 5.5:36.1
GPT-6 Luna:37.8
''',
    'terminal_bench_4_1_cheating_adjusted': '''
Muse Ember 1.1:54.0
Muse Ember:41.9
Claude Haiku 5.5:33.3
GPT-6 Luna:12.6
''',
    'aa_coding_agent_index_v1_4': '''
Muse Ember 1.1:46
Muse Ember:40
Claude Haiku 5.5:30
GPT-6 Luna:26
''',
    'frontiercode_2_0': '''
Muse Ember 1.1:29.7
Muse Ember:27.0
Claude Haiku 5.5:34.9
GPT-6 Luna:25.2
''',
    'aa_3d_pct': '''
Muse Ember 1.1:1690
Muse Ember:1577
Claude Haiku 5.5:1630
GPT-6 Luna:1586
''',
    'gdp_pdf': '''
Muse Ember 1.1:27.4
Muse Ember:22.8
Claude Haiku 5.5:20.8
GPT-6 Luna:22.8
''',
    'osworld_2_1': '''
Muse Ember 1.1:75.7
Muse Ember:69.5
Claude Haiku 5.5:68.9
GPT-6 Luna:50.5
''',
    'osworld_2_1_binary': '''
Muse Ember 1.1:39.1
Muse Ember:33.8
Claude Haiku 5.5:27.8
GPT-6 Luna:17.0
''',
    'aa_intelligence_index_v5_0_1': '''
Muse Ember 1.1:41
Muse Ember:36
Claude Haiku 5.5:37
GPT-6 Luna:28
''',
    'vals_index': '''
Muse Ember 1.1:61.7
Muse Ember:58.1
Claude Haiku 5.5:57.0
GPT-6 Luna:50.3
''',
}

AMAZON_MODELS = [
    'Amazon Ergo', 'Kimi K3.1 Pro', 'GLM-5.3', 'Mistral Large 4',
    'Muse Spark Open', 'Beam', 'Inkling 2 Small', 'Nemotron-3-Ultra',
    'Claude Fable 5.2', 'Claude Opus 5.5', 'GPT-6 Astra', 'GPT-5.5',
    'Claude Opus 4.8',
]

AMAZON_DATA = {
    'ai_swe': '65.4 58.6 44.3 39.4 28.1 26.4 51.3 4.1 78.7 85.3 80.8 55.3 40.8',
    'ai_swe_ultra_long_horizon': '20.5 13.1 9.7 7.5 1.2 0.8 6.0 0.0 72.6 60.1 44.9 7.3 5.7',
    'ai_swe_code_quality': '32.1 28.1 19.7 20.4 8.3 5.4 26.6 1.4 51.6 49.6 45.2 22.4 16.7',
    'deepswe': '74.2 77.9 69.5 59.1 56.6 42.0 67.3 3.7 75.2 71.3 71.2 69.2 60.1',
    'frontierswe_v2': '31.5 29.3 30.2 15.8 11.1 9.0 25.9 3.6 69.9 62.3 65.5 9.3 31.2',
    'terminal_bench_4_0': '46.2 63.3 36.9 30.1 5.1 4.5 12.9 0.0 65.2 65.2 58.3 13.1 20.8',
    'program_bench': '23.5 24.1 14.8 12.7 2.0 2.5 12.2 0.0 63.5 68.8 54.8 10.1 21.7',
    'terminal_bench_science_0_1': '21.3 35.7 5.7 3.1 1.0 1.0 2.9 0.2 70.2 61.2 67.9 6.3 9.0',
    'frontier_ml': '24.5 29.6 19.6 12.7 2.3 4.1 8.8 0.0 53.5 57.5 42.9 6.4 16.9',
    'automation_bench_aa': '70.0 73.3 62.2 57.8 49.7 48.5 45.6 3.0 76.4 69.5 68.5 47.3 45.6',
    'gdpval_aa': '86.2 89.0 87.4 86.7 86.3 81.9 88.4 78.7 84.4 90.8 87.5 83.3 86.5',
    'aa_briefcase': '1615 1672 1498 1347 1281 976 1527 879 1783 1797 1570 1135 1321',
}

AMAZON_EXTRA_DATA = {
    'ai_swe_time_per_task_minutes': '''
Amazon Ergo:14.3
Kimi K3.1 Pro:21.7
''',
    'ai_swe_cost_per_task_usd': '''
Amazon Ergo:1.41
Kimi K3.1 Pro:1.58
''',
}

NEW_MODELS = {
    'Amazon Ergo': {'company': 'Amazon', 'mode': '', 'released': '2026-12-09'},
    'Muse Ember 1.1': {'company': 'Meta', 'mode': 'Max', 'released': '2026-12-09'},
    'JoyAI-VL-Preview': {'company': 'JD', 'mode': '', 'released': ''},
    'Qwen4-35B-A3B': {'company': 'Qwen', 'mode': 'xHigh', 'released': ''},
}

NEW_BENCHMARKS = {
    'frontier_physics': ('Knowledge & Reasoning', 'FrontierPhysics', ('overall', 'general')),
    'vials_aa': ('Knowledge & Reasoning', 'VIALS-AA', ('overall', 'general')),
    'ai_swe': ('Coding Agent', 'AI SWE (FMR-Bench)', ('overall', 'code')),
    'ai_swe_ultra_long_horizon': ('Coding Agent', 'AI SWE Ultra Long Horizon', ('overall', 'code')),
    'ai_swe_code_quality': ('Coding Agent', 'AI SWE Code Quality', ('overall', 'code')),
    'frontier_ml': ('Knowledge & Reasoning', 'FrontierML', ('overall', 'general')),
    'ai_swe_time_per_task_minutes': (
        'Coding Agent', 'AI SWE Time per Task (minutes, lower is better)', ()),
    'ai_swe_cost_per_task_usd': (
        'Coding Agent', 'AI SWE Cost per Task (USD, lower is better)', ()),
}

MODE_PREF = {
    'Claude Fable 5.2': ['Max', 'xHigh', 'High'],
    'Claude Opus 5.5': ['Max with fallback', 'Max'],
    'Claude Sonnet 5.5': ['Max with fallback', 'Max', 'High'],
    'Claude Haiku 5.5': ['Max'],
    'Claude Opus 4.8': ['', 'High'],
    'GPT-6.2 Astra': ['Max reasoning effort'],
    'GPT-6.2 Sol': ['Max reasoning effort'],
    'GPT-6 Astra': ['Max reasoning effort'],
    'GPT-6 Sol': ['Max reasoning effort'],
    'GPT-6.1 Terra': ['Max'],
    'GPT-6.1 Sol': [''],
    'GPT-6 Luna': ['', 'Medium', 'Low'],
    'GPT-5.5': ['xHigh'],
    'Kimi K3.1 Pro': ['Max thinking effort'],
    'Muse Wonder': ['Max'],
    'Muse Wonder Full': ['Max'],
    'Muse Ember': ['Max'],
    'Muse Ember 1.1': ['Max'],
    'Muse Spark 1.3': ['Max', 'xHigh'],
    'Muse Spark Open': ['xHigh'],
    'Grok 4.7': ['xHigh'],
    'Step 5 Preview': ['High'],
    'MiniMax-M3': ['Thinking'],
    'MiniMax-M3.1-Flash': [''],
    'MiniMax-M4': [''],
    'MiMo-V2.6-Pro': ['Thinking'],
    'MiMo-V2.6-Flash': ['Thinking'],
    'Mistral Large 4': ['High', ''],
    'Qwen4-35B-A3B': ['xHigh'],
    'Amazon Ergo': [''],
    'JoyAI-VL-Preview': [''],
    'GLM-5.3': [''],
    'GLM-5.4': [''],
    'Ling-3.1-Flash-1019': [''],
    'Ling-3.2-Flash': [''],
    'Ling-3.2-air': [''],
    'DeepSeek-V4.1-Flash-1017': [''],
    'Qwen3.8-Max-0902': [''],
    'Qwen4-Max': [''],
    'Hy4': [''],
    'Beam': [''],
    'Inkling 2 Small': [''],
    'Nemotron-3-Ultra': [''],
    'Step 5': [''],
}


def parse_block(block):
    result = []
    for line in block.strip().splitlines():
        head, value = line.strip().rsplit(':', 1)
        model, _, mode = head.partition('~')
        result.append((model, mode or None, value))
    return result


def pick_row(rows, model, mode):
    if mode:
        exact = [r for r in rows if (r.get('mode') or '') == mode]
        if not exact:
            raise RuntimeError(f'Missing mode {mode!r} for {model}; rows: {[r.get("mode") for r in rows]}')
        return max(exact, key=lambda r: len(r.get('scores') or {}))
    preferences = MODE_PREF.get(model)
    if preferences is not None:
        for wanted in preferences:
            matches = [r for r in rows if (r.get('mode') or '') == wanted]
            if matches:
                return max(matches, key=lambda r: len(r.get('scores') or {}))
        raise RuntimeError(f'No preferred mode for {model}; rows: {[r.get("mode") for r in rows]}')
    return max(rows, key=lambda r: len(r.get('scores') or {}))


def ensure_metadata(data):
    for key, (category, label, collections) in NEW_BENCHMARKS.items():
        target = next(c for c in data['categories'] if c['name'] == category)
        if not any(b['key'] == key for b in target['columns']):
            target['columns'].append({'key': key, 'label': label})
        for collection in collections:
            keys = data['collections'][collection]['keys']
            if key not in keys:
                keys.append(key)
    for source_id, (label, url), short_label in (
        ('muse_ember_11', MUSE_SOURCE, 'Muse Ember 1.1'),
        ('amazon_ergo', AMAZON_SOURCE, 'Amazon Ergo'),
    ):
        if not any(s.get('id') == source_id for s in data['sources']):
            data['sources'].append({
                'id': source_id, 'label': label, 'short_label': short_label, 'url': url,
            })


def upsert(data, by_model, bench, model, mode, value, source, stats, applied):
    pool = by_model.get(model)
    if not pool:
        if model not in NEW_MODELS:
            raise RuntimeError(f'Missing model row: {model}')
        spec = NEW_MODELS[model]
        row = {
            'company': spec['company'], 'model': model, 'mode': spec['mode'],
            'released': spec['released'], 'sources': [], 'scores': {},
        }
        data['rows'].append(row)
        by_model[model] = pool = [row]
    row = pick_row(pool, model, mode)
    source_label, source_url = source
    sources = row.setdefault('sources', [])
    if not any(s.get('label') == source_label and s.get('url') == source_url for s in sources):
        sources.append({'label': source_label, 'url': source_url})
    entries = row.setdefault('scores', {}).setdefault(bench, [])
    entry = {'value': value, 'source_label': source_label, 'source_url': source_url}
    if bench in DISPLAY_ONLY_BENCHMARKS:
        entry['exclude_from_ranking'] = True
    matches = [i for i, item in enumerate(entries) if item.get('source_label') == source_label]
    if matches:
        status = 'unchanged' if entries[matches[0]] == entry else 'replaced'
        entries[matches[0]] = entry
        for i in reversed(matches[1:]):
            del entries[i]
    else:
        entries.append(entry)
        status = 'added'
    stats[status] += 1
    applied.append((row, bench, entry))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    ensure_metadata(data)
    by_model = {}
    for row in data['rows']:
        by_model.setdefault(row['model'], []).append(row)
    existing_models = set(by_model)
    stats = {label: {'added': 0, 'replaced': 0, 'unchanged': 0}
             for label, _ in (AA_SOURCE, MUSE_SOURCE, AMAZON_SOURCE)}
    applied = []

    for bench, block in AA_DATA.items():
        for model, mode, value in parse_block(block):
            upsert(data, by_model, bench, model, mode, value, AA_SOURCE,
                   stats[AA_SOURCE[0]], applied)
    for bench, block in MUSE_DATA.items():
        for model, mode, value in parse_block(block):
            upsert(data, by_model, bench, model, mode, value, MUSE_SOURCE,
                   stats[MUSE_SOURCE[0]], applied)
    for bench, values in AMAZON_DATA.items():
        values = values.split()
        if len(values) != len(AMAZON_MODELS):
            raise RuntimeError(f'{bench}: {len(values)} values for {len(AMAZON_MODELS)} models')
        for model, value in zip(AMAZON_MODELS, values):
            upsert(data, by_model, bench, model, None, value, AMAZON_SOURCE,
                   stats[AMAZON_SOURCE[0]], applied)
    for bench, block in AMAZON_EXTRA_DATA.items():
        for model, mode, value in parse_block(block):
            upsert(data, by_model, bench, model, mode, value, AMAZON_SOURCE,
                   stats[AMAZON_SOURCE[0]], applied)

    category_keys = {b['key'] for c in data['categories'] for b in c['columns']}
    missing_keys = {bench for bench in (*AA_DATA, *MUSE_DATA, *AMAZON_DATA, *AMAZON_EXTRA_DATA)
                    if bench not in category_keys}
    if missing_keys:
        raise RuntimeError(f'Missing benchmark definitions: {sorted(missing_keys)}')
    for row, bench, expected in applied:
        actual = [e for e in row['scores'][bench]
                  if e.get('source_label') == expected['source_label']]
        if actual != [expected]:
            raise RuntimeError(f'Validation failed for {row["model"]} / {bench}')

    for label, counts in stats.items():
        print(label, ' '.join(f'{key}={value}' for key, value in counts.items()))
    print('total validated:', len(applied))
    print('new models:', sorted(set(by_model) - existing_models))
    if not args.dry_run:
        YML_PATH.write_text(yaml.dump(data, default_flow_style=False, allow_unicode=True,
                                      sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
