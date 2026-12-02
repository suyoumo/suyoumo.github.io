#!/usr/bin/env python3
"""Update Artificial Analysis scores from the step5 report captures.

Each DATA entry is a benchmark key plus lines of ``Model[~Mode]:value``.
An existing Artificial Analysis entry for that model/benchmark is replaced;
otherwise a new entry is appended.  Other sources are left untouched.
Chart variants such as "(max)" map to the row whose mode matches; variants the
leaderboard has no separate row for (e.g. "(xhigh)") are skipped rather than
overwriting the primary configuration.
"""
from pathlib import Path

import yaml

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
SOURCE_LABEL = 'Artificial Analysis'
SOURCE_URL = 'https://artificialanalysis.ai'

DATA = {
    'aa_3d_pct': '''
GPT-6.2 Astra:1318
Claude Fable 5.2~Max:1271
GPT-6.2 Sol:1259
Gemini 4 Neon:1246
Claude Sonnet 5.5:1204
Claude Opus 5.5:1202
Gemini 4 Carbon:1200
Gemini 4 Hydrogen:1196
GPT-6 Astra:1168
GPT-6 Sol:1131
GPT-6.1 Sol:1121
Kimi K3.1 Pro:1112
Muse Spark 1.3:1032
GPT-6 Luna:1000
Claude Haiku 5.5:998
Grok 4.7:992
Kimi K3:984
MiMo-V2.6-Pro:983
Qwen3.8-Max-0902:954
GLM-5.3-Flash:937
Step 5 Preview:859
GLM-5.3:794
MiniMax-M3:746
''',
    'aa_analyst_agent': '''
GPT-6.2 Astra:63
Claude Sonnet 5.5:57
Claude Opus 5.5:56
Claude Haiku 5.5:54
Claude Opus 5:54
Grok 4.7:53
GPT-6 Astra:51
GPT-6.1 Sol:50
Qwen4-Max:46
Claude Opus 4.8:45
Qwen3.8-Max-0902:45
GPT-6 Luna:44
Kimi K3.1 Pro:39
GLM-5.3:39
Kimi K3:39
MiMo-V2.6-Pro:38
Muse Spark 1.3:38
Step 5 Preview:35
Ling-3.2-air:33
GLM-5.3-Flash:25
MiniMax-M3:10
''',
    'aa_briefcase': '''
Claude Sonnet 5.5:1812
Claude Opus 5.5:1796
Claude Fable 5.2~Max:1782
Muse Wonder Full:1729
Gemini 4 Neon:1698
Qwen4-Max:1685
Kimi K3.1 Pro:1672
Muse Wonder:1659
GPT-6.2 Astra:1642
Grok 4.7:1633
GPT-6.2 Sol:1611
Gemini 4 Carbon:1611
Qwen3.8-Max-0902:1601
DeepSeek-V4.1-Flash-1017:1570
Claude Haiku 5.5:1570
Qwen3.8-Flash-Next:1567
Gemini 4 Hydrogen:1567
Muse Ember:1518
Ling-3.1-Flash-1019:1516
MiMo-V2.6-Pro:1510
GLM-5.3:1497
Kimi K3:1496
MiMo-V2.6-Flash:1488
Gemini 4 Argon:1483
GLM-5.3-Flash:1448
Hy4:1445
Step 5 Preview:1421
Qwen3.8-27B:1391
Mistral Large 4~High:1346
Ling-3.2-air:1338
DeepSeek-V4-Pro-0813:1252
Nanbeige4.3-33B:1162
MiniMax-M3:1089
Hunyuan 3:949
Step 5:1479
ERNIE 5.5 Flash Preview:1474

''',
    'aa_lcr_v1_1': '''
Kimi K3:89
Step 5 Preview:88
MiMo-V2.6-Pro:86
Kimi K3.1 Pro:86
Claude Opus 5.5:85
Claude Fable 5.2~Max:83
GPT-6 Luna:83
MiniMax-M3:83
Muse Spark 1.3:83
Claude Fable 5.2~xHigh:83
Claude Haiku 5.5:83
Claude Sonnet 5.5:83
DeepSeek-V4.1-Flash-1017:83
Ling-3.1-Flash-1019:82
Qwen3.8-27B:82
Muse Wonder:81
DeepSeek-V4-Pro-0813:80
Qwen3.8-Max-0902:80
GLM-5.3-Flash:80
Qwen3.8-Flash-Next:80
GLM-5.3:80
MiniMax-M3.1-Flash:79
Claude Opus 4.8:78
Hunyuan 3:79
Grok 4.7:78
MiMo-V2.6-Flash:77
Step 3.7 Flash:74
Muse Wonder Full:84
Claude Opus 5:79

''',
    'aa_omniscience_accuracy': '''
Claude Fable 5.2~Max:79
GPT-6.2 Astra:69
Claude Opus 5.5:66
GPT-6.2 Sol:62
Gemini 4 Neon:60
Gemini 4 Carbon:58
Claude Sonnet 5.5:51
Gemini 4 Hydrogen:50
Hy4:50
Kimi K3.1 Pro:49
Gemini 4 Argon:48
DeepSeek-V4.1-Flash-1017:45
Claude Fable 5.2~xHigh:45
MiniMax-M3.1-Flash:45
MiniMax-M3:45
Qwen4-Max:44
Muse Wonder Full:41
DeepSeek-V4.1-Flash:40
Muse Wonder:38
Step 5 Preview:36
MiMo-V2.6-Pro:35
Claude Haiku 5.5:35
ERNIE 5.5 Flash Preview:34
GLM-5.3:32
Qwen3.8-Max-0902:30
GLM-5.3-Flash:28
MiMo-V2.6-Flash:27
Ling-3.1-Flash-1019:27
Mistral Large 4~High:26
Ling-3.2-air:24
Qwen3.8-Flash-Next:24
Muse Ember:21
Qwen3.8-27B:17
Nanbeige4.3-33B:12
Step 5:50
Grok 4.7:43

''',
    'aa_omniscience_non_hallucination': '''
Gemini 4 Argon:96
Gemini 4 Hydrogen:92
Gemini 4 Carbon:89
Gemini 4 Neon:86
Muse Ember:83
Muse Wonder Full:82
Nanbeige4.3-33B:82
Grok 4.7:80
Muse Wonder:79
Mistral Large 4~High:72
Qwen3.8-Max-0902:73
Qwen4-Max:72
Qwen3.8-27B:71
Step 5 Preview:69
Claude Haiku 5.5:66
Ling-3.1-Flash-1019:64
Kimi K3.1 Pro:63
GLM-5.3-Flash:62
GLM-5.3:61
ERNIE 5.5 Flash Preview:57
Claude Sonnet 5.5:57
Qwen3.8-Flash-Next:53
Ling-3.2-air:51
Claude Opus 5.5:50
MiMo-V2.6-Flash:48
GPT-6.2 Sol:45
GPT-6.2 Astra:41
Claude Fable 5.2~Max:41
MiMo-V2.6-Pro:40
DeepSeek-V4.1-Flash-1017:36
Hy4:11
MiniMax-M3:9
MiniMax-M3.1-Flash:6
DeepSeek-V4-Pro-0813:6
Step 5:64
''',
    'automation_bench_aa': '''
Gemini 4 Neon:79
Gemini 4 Carbon:78
Gemini 4 Argon:78
GPT-6.2 Astra:77
Claude Fable 5.2~Max:76
Gemini 4 Hydrogen:76
Kimi K3.1 Pro:73
Qwen4-Max:73
MiniMax-M3.1-Flash:73
Claude Sonnet 5.5:72
Muse Wonder Full:71
GPT-6.2 Sol:71
Claude Opus 5.5:70
ERNIE 5.5 Flash Preview:70
Muse Wonder:68
Muse Ember:68
Ling-3.1-Flash-1019:68
DeepSeek-V4.1-Flash-1017:67
Hy4:66
Grok 4.7:66
MiMo-V2.6-Flash:64
GLM-5.3:62
Ling-3.2-air:61
GLM-5.3-Flash:60
MiMo-V2.6-Pro:59
Kimi K3:58
Mistral Large 4~High:58
DeepSeek-V4-Pro-0813:57
Qwen3.8-Max-0902:56
Qwen3.8-Flash-Next:56
Nanbeige4.3-33B:53
Step 5 Preview:51
Qwen3.8-27B:48
Claude Haiku 5.5:35
MiniMax-M3:21
Hunyuan 3:18
Step 5:65
''',
    'code2video_aa': '''
Claude Opus 5.5:1536
Claude Sonnet 5.5:1443
GPT-6 Astra:1427
GPT-6.1 Sol:1369
Claude Haiku 5.5:1192
Grok 4.7:1127
MiMo-V2.6-Flash:1052
MiMo-V2.6-Pro:1052
Kimi K3:1041
GLM-5.3:1034
GPT-6 Luna:1030
Qwen3.8-Max-0902:1021
Muse Spark 1.3:1019
Muse Wonder:997
GLM-5.3-Flash:975
Qwen3.8-27B:949
Step 5 Preview:821
MiniMax-M3:724
''',
    'critpt': '''
Claude Fable 5.2~Max:77
Claude Fable 5.2~xHigh:74
GPT-6.2 Astra:72
GPT-6 Astra:71
GPT-6.1 Sol:70
Gemini 4 Carbon:69
Claude Opus 5.5:68
GPT-6.1 Terra:68
Claude Opus 5.5~xHigh:68
GPT-6 Sol:67
Gemini 4 Hydrogen:66
GPT-6.2 Sol~xHigh:63
GPT-6.2 Sol:63
Gemini 4 Neon:61
GPT-6.1 Terra~xHigh:61
Claude Fable 5.1:60
GPT-5.6 Sol:60
Claude Sonnet 5.5:59
Muse Wonder Full:56
Muse Wonder:51
GPT-5.6 Terra:51
Claude Opus 5:50
Kimi K3.1 Pro:50
Muse Spark 1.3:48
Claude Haiku 5.5~xHigh:48
Gemini 3.8 Flash:47
Claude Haiku 5.5:44
Qwen4-Max:43
GPT-6 Luna:43
Kimi K3:41
Hy4:39
Muse Ember:39
Ling-3.1-Flash-1019:39
GPT-6 Luna~xHigh:37
MiMo-V2.6-Pro:34
Grok 4.7:34
GLM-5.3:34
Step 5 Preview:33
ERNIE 5.5 Flash Preview:31
GPT-5.6 Luna:31
MiMo-V2.6-Flash:30
Qwen3.8-Max-0902:30
MiniMax-M3:28
Ling-3.2-air:28
Mistral Large 4~High:27
DeepSeek-V4.1-Flash-1017:25
GLM-5.3-Flash:25
DeepSeek-V4-Pro-0813:24
Nanbeige4.3-33B:16
Qwen3.8-27B:4
Step 5:47

''',
    'frontiercode_2_0': '''
Claude Fable 5.2~Max:49
Claude Opus 5.5:47
GPT-6.2 Astra:45
Gemini 4 Neon:44
GPT-6.2 Sol:44
Claude Sonnet 5.5:42
Gemini 4 Carbon:41
Gemini 4 Hydrogen:39
Muse Wonder Full:38
Claude Haiku 5.5:35
Hy4:31
Grok 4.7:29
DeepSeek-V4.1-Flash-1017:28
Muse Wonder:28
Qwen3.8-Flash-Next:28
Muse Ember:27
Claude Haiku 5.5~xHigh:27
Qwen4-Max:27
Gemini 4 Argon:26
Kimi K3.1 Pro:25
MiMo-V2.6-Pro:24
Qwen3.8-Max-0902:24
MiniMax-M3:23
ERNIE 5.5 Flash Preview:23
MiMo-V2.6-Flash:22
GLM-5.3:22
GLM-5.3-Flash:22
MiniMax-M3.1-Flash:21
Ling-3.1-Flash-1019:19
Ling-3.2-air:17
DeepSeek-V4-Pro-0813:17
Mistral Large 4~High:15
Qwen3.8-27B:15
Mistral Large 4~Medium:13
Step 5 Preview:12
Nanbeige4.3-33B:11
Step 5:25
''',
    'gdp_pdf': '''
Muse Wonder Full:33
Kimi K3.1 Pro:31
GPT-6 Astra:31
GPT-6.1 Sol:31
Muse Wonder:31
GPT-6.2 Sol:30
GPT-6.2 Astra:30
Muse Wonder~High:29
GPT-6.1 Terra:29
Gemini 4 Carbon:28
Gemini 4 Neon:28
Gemini 4 Hydrogen:28
GPT-5.6 Sol:27
Muse Spark 1.3:27
Claude Opus 5.5~xHigh:27
Qwen4-Max:26
Claude Opus 5.5:26
Claude Fable 5.1:26
Claude Sonnet 5.5:26
GPT-6 Sol:25
Claude Fable 5.2~Max:24
GPT-5.6 Luna:24
GPT-5.6 Terra:24
GPT-6 Luna:23
Qwen3.8-Max-0902:23
Muse Ember:23
Kimi K3:22
Claude Opus 5:22
Hy4:22
GPT-5.5:22
Gemini 3.8 Flash:21
Claude Haiku 5.5:21
Grok 4.7:20
Gemini 3.5 Flash:20
MiMo-V2.6-Pro:19
Mistral Large 4~High:18
Gemini 3.1 Pro:18
DeepSeek-V4.1-Flash-1017:17
Qwen3.8-27B:16
Ling-3.2-air:16
Qwen3.8 24T A95B:16
GLM-5.3-Flash:15
Ling-3.1-Flash-1019:13
Qwen3.7-Plus:12
DeepSeek-V4-Pro-0813:11
Nanbeige4.3-33B:11
Hunyuan 3:11
GLM-5.3:11
DeepSeek-V4.1-Flash:11
MiniMax-M3:10
ERNIE 5.5 Flash Preview:9
MiMo-V2.6-Flash:9
Qwen3.7-Max:9
MiniMax-M2.7:6
Qwen3.5-397B-A17B:12
Step 5:18
Step 5 Preview:15

''',
    'gdpval_aa_v2': '''
Claude Opus 5.5:1866
Kimi K3.1 Pro:1858
Muse Wonder Full:1857
Claude Sonnet 5.5:1838
Claude Opus 5.5~xHigh:1836
Claude Fable 5.2~Max:1827
Qwen4-Max:1806
Muse Wonder:1770
Claude Fable 5.2~xHigh:1753
DeepSeek-V4.1-Flash-1017:1746
Gemini 4 Carbon:1733
Claude Opus 5:1730
Grok 4.7:1716
MiMo-V2.6-Pro:1690
ERNIE 5.5 Flash Preview:1687
Muse Spark 1.3:1681
Qwen3.8-Max-0902:1675
Ling-3.1-Flash-1019:1660
GLM-5.3:1654
GLM-5.3-Flash:1649
Qwen3.8-Flash-Next:1638
Claude Haiku 5.5:1629
MiMo-V2.6-Flash:1616
GPT-6.1 Sol:1608
Step 5 Preview:1590
GPT-6 Astra:1588
Kimi K3:1543
GPT-6 Sol:1514
GPT-6.1 Terra:1475
MiniMax-M3.1-Flash:1466
Claude Opus 4.8:1462
DeepSeek-V4-Pro-0813:1455
GPT-6 Luna:1444
Qwen3.8-27B:1427
MiniMax-M3:1250
Hunyuan 3:1069
Step 3.7 Flash:864
''',
    'hle_diamond': '''
Claude Fable 5.2~Max:80
GPT-6.2 Astra:72
Gemini 4 Neon:71
Gemini 4 Carbon:69
Claude Opus 5.5:68
GPT-6.2 Sol:64
GPT-6 Astra:64
Gemini 4 Hydrogen:59
Gemini 4 Argon:57
Claude Sonnet 5.5:53
Muse Wonder Full:49
Qwen4-Max:45
Claude Opus 5:45
Muse Wonder:39
Kimi K3.1 Pro:37
Hy4:33
Gemini 3.8 Flash:33
Claude Haiku 5.5:30
MiniMax-M3.1-Flash:28
Kimi K3:27
DeepSeek-V4.1-Flash-1017:25
Muse Ember:25
Step 5 Preview:24
Qwen3.8-Max-0902:24
Grok 4.7:23
ERNIE 5.5 Flash Preview:23
Claude Haiku 5.5~xHigh:20
MiniMax-M3:18
GLM-5.3-Flash:18
GLM-5.3:18
Mistral Large 4~High:17
Ling-3.1-Flash-1019:17
Qwen3.8-Flash-Next:16
MiMo-V2.6-Pro:15
Qwen3.8-27B:15
MiMo-V2.6-Flash:14
Mistral Large 4~Medium:14
Hunyuan 3:12
Ling-3.2-air:11
Nanbeige4.3-33B:7
Step 5:44
DeepSeek-V4-Pro-0813:20
Mistral Large 3:15

''',
    'harvey_lab_aa': '''
GPT-6.2 Astra:15
Muse Wonder Full:13
GPT-6.2 Sol:11
Muse Wonder:10
Grok 4.7:9
Qwen4-Max:9
Muse Spark 1.3:9
GPT-6 Astra:9
Claude Fable 5.2~Max:7
GPT-6.1 Sol:7
GPT-6.2 Sol~xHigh:6
Gemini 4 Neon:6
Gemini 4 Carbon:6
Kimi K3.1 Pro:5
Claude Opus 5.5:4
Claude Fable 5.2~xHigh:4
ERNIE 5.5 Flash Preview:4
GPT-6 Sol:4
GPT-6 Luna~xHigh:3
GPT-6 Luna:3
Claude Sonnet 5.5:3
GLM-5.3-Flash:1
Ling-3.2-air:1
Claude Haiku 5.5:1
GLM-5.3:0
MiniMax-M3:0
Gemini 3.8 Flash:0
''',
    'mlcr_aa': '''
Claude Fable 5.2~Max:44
GPT-6 Astra:42
Claude Sonnet 5.5:42
GPT-6.2 Astra:39
Kimi K3.1 Pro:38
GPT-6.1 Sol:38
GPT-6.2 Sol:37
Claude Haiku 5.5:35
GPT-6 Sol:34
Hy4:33
Gemini 4 Neon:32
GPT-6.1 Terra:31
Claude Opus 5.5:28
DeepSeek-V4.1-Flash-1017:27
GPT-6 Luna:26
Qwen3.8-27B:23
Muse Wonder Full:22
Muse Wonder:22
Kimi K3:22
Qwen3.8-Flash-Next:21
Grok 4.7:20
Claude Opus 4.8:20
Qwen3.8-Max-0902:20
Gemini 4 Argon:19
Qwen4-Max:19
Step 5 Preview:18
Muse Ember:18
Mistral Large 4~High:18
GLM-5.3:17
MiniMax-M3.1-Flash:17
Ling-3.1-Flash-1019:15
Muse Spark 1.3:14
ERNIE 5.5 Flash Preview:13
MiMo-V2.6-Pro:12
GLM-5.3-Flash:12
Step 5:33
Gemini 4 Hydrogen:21
Gemini 4 Carbon:19
MiMo-V2.6-Flash:12

''',
    'mmmu_pro': '''
GPT-6.2 Astra:89
Claude Opus 5.5:88
GPT-6 Astra:87
Claude Opus 5.5~xHigh:87
GPT-6.1 Sol:86
Claude Opus 5:85
GPT-6.1 Terra:85
Kimi K3.1 Pro:84
GPT-6.1 Terra~xHigh:84
GPT-6 Sol:83
Qwen3.8-Max-0902:83
Kimi K3:81
DeepSeek-V4.1-Flash-1017:81
GPT-6 Luna~xHigh:80
GPT-6 Luna:80
MiniMax-M3.1-Flash:79
Qwen3.8-Flash-Next:79
MiniMax-M3:79
Step 5 Preview:76
Step 3.7 Flash:75
MiMo-V2.6-Flash:73
Step 5:76
Qwen3.8-27B:76

''',
    'terminal_bench_4_0_aa': '''
Kimi K3.1 Pro:67
Gemini 4 Carbon:65
GPT-6.2 Astra:64
Gemini 4 Neon:64
Claude Sonnet 5.5:64
Claude Fable 5.2~xHigh:62
GPT-6.2 Sol:60
Claude Opus 5.5:60
Claude Fable 5.2~Max:60
GPT-6 Astra:59
Muse Wonder Full:57
GPT-6.1 Sol:56
GPT-6.1 Terra:56
Gemini 4 Hydrogen:54
Muse Wonder:52
Claude Opus 5:49
Qwen4-Max:48
GPT-6 Sol:44
GLM-5.3:42
Muse Ember:41
Qwen3.8-Max-0902:39
Hy4:37
MiMo-V2.6-Pro:35
DeepSeek-V4.1-Flash-1017:34
Claude Haiku 5.5:33
Step 5 Preview:33
Muse Spark 1.3:33
GLM-5.3-Flash:33
Ling-3.1-Flash-1019:33
Nanbeige4.3-33B:30
Ling-3.2-air:27
Grok 4.7~xHigh:26
MiniMax-M3.1-Flash:26
Qwen3.8-Flash-Next:25
Mistral Large 4~High:25
MiMo-V2.6-Flash:23
Claude Opus 4.8:22
Gemini 3.8 Flash:20
Claude Sonnet 5:14
DeepSeek-V4-Pro-0813:13
GPT-6 Luna:13
Kimi K3:13
GPT-5.6 Luna:12
Qwen3.8 24T A95B:11
Qwen3.8-27B:6
Gemini 3.5 Flash:7
Gemini 3.1 Pro:4
Qwen3.7-Max:2
MiniMax-M3:2
Hunyuan 3:1
Qwen3.5-397B-A17B:0
MiniMax-M2.7:0
ERNIE 5.5 Flash Preview:30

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
GPT-6 Astra:59
Claude Opus 5.5:59
Muse Wonder Full:56
GPT-6.2 Sol~xHigh:57
Gemini 4 Hydrogen:55
Muse Wonder:54
Claude Opus 5:49
Qwen4-Max:47
GPT-6 Sol:43
Muse Ember:42
GLM-5.3:41
GPT-5.6 Sol:40
Qwen3.8-Max-0902:39
Hy4:38
Step 5:44
MiMo-V2.6-Pro:35
GPT-5.6 Terra:34
Ling-3.1-Flash-1019:33
Claude Haiku 5.5:33
Muse Spark 1.3:33
GLM-5.3-Flash:33
DeepSeek-V4.1-Flash-1017:32
ERNIE 5.5 Flash Preview:30
Nanbeige4.3-33B:29
Ling-3.2-air:27
Mistral Large 4~High:25
Grok 4.7~xHigh:24
MiMo-V2.6-Flash:24
Gemini 3.8 Flash:18
GPT-6 Luna:13
Kimi K3:13
GPT-5.6 Luna:12
Qwen3.8 24T A95B:11
Qwen3.8-27B:6
MiniMax-M3:2
Qwen3.7-Plus:1
Hunyuan 3:1
Claude Fable 5.1:56
Step 5 Preview:34
DeepSeek-V4-Pro-0813:14

''',
    'terminal_bench_science_0_1': '''
GPT-6.2 Astra:78
Claude Fable 5.2~Max:73
Gemini 4 Neon:70
GPT-6.2 Sol:68
Gemini 4 Carbon:65
Claude Opus 5.5:59
GPT-6.1 Sol:58
GPT-6.1 Terra:58
Claude Sonnet 5.5:53
Gemini 4 Argon:53
Gemini 4 Hydrogen:50
Muse Wonder Full:37
Kimi K3.1 Pro:34
Muse Wonder:26
Qwen4-Max:23
Claude Haiku 5.5:20
Muse Ember:20
ERNIE 5.5 Flash Preview:13
Hy4:13
DeepSeek-V4.1-Flash-1017:13
Qwen3.8-Max-0902:10
Grok 4.7~xHigh:8
GLM-5.3:6
Qwen3.8-Flash-Next:7
Kimi K3:6
DeepSeek-V4-Pro-0813:5
GLM-5.3-Flash:4
MiMo-V2.6-Pro:4
MiMo-V2.6-Flash:4
Ling-3.1-Flash-1019:4
Mistral Large 4~High:4
Ling-3.2-air:4
Mistral Large 4~Medium:3
Step 5 Preview:2
Nanbeige4.3-33B:1
MiniMax-M3:0
Qwen3.8-27B:0
Step 5:23

''',
}

# Models the report introduces that the leaderboard does not carry yet.
NEW_MODELS = {
    'Step 5': {'company': 'StepFun', 'mode': '', 'released': '2026-11-20'},
}

MODE_PREF = {
    'Claude Fable 5.2': ['Max', 'xHigh', 'High'],
    'Claude Opus 5.5': ['Max with fallback'],
    'Claude Sonnet 5.5': ['Max with fallback', 'High'],
    'Claude Opus 5': ['', 'High'],
    'Claude Opus 4.8': ['', 'High'],
    'GPT-6.2 Astra': ['Max reasoning effort'],
    'GPT-6.2 Sol': ['Max reasoning effort'],
    'GPT-6 Astra': ['Max reasoning effort'],
    'GPT-6 Sol': ['Max reasoning effort'],
    'GPT-6.1 Terra': ['Max'],
    'GPT-6.1 Sol': [''],
    'GPT-6 Luna': ['', 'Medium', 'Low'],
    'Kimi K3.1 Pro': ['Max thinking effort'],
    'Muse Wonder': ['Max'],
    'Muse Wonder Full': ['Max'],
    'Muse Ember': ['Max'],
    'Muse Spark 1.3': ['Max', 'xHigh'],
    'Grok 4.7': ['xHigh'],
    'Step 5 Preview': ['High'],
    'MiniMax-M3': ['Thinking'],
    'MiniMax-M3.1-Flash': [''],
    'MiMo-V2.6-Pro': ['Thinking'],
    'MiMo-V2.6-Flash': ['Thinking'],
    'GLM-5.3': [''],
    'GLM-5.3-Flash': [''],
    'DeepSeek-V4.1-Flash-1017': [''],
    'Qwen3.8-Max-0902': [''],
    'Qwen3.8-27B': [''],
    'Qwen3.8-Flash-Next': [''],
    'Mistral Large 4': ['High', ''],
    'Ling-3.1-Flash-1019': [''],
    'Ling-3.2-air': [''],
    'Qwen4-Max': [''],
    'Hy4': [''],
    'Hunyuan 3': [''],
    'Nanbeige4.3-33B': [''],
    'ERNIE 5.5 Flash Preview': [''],
}


def pick(rows, model, mode):
    if mode:
        exact = [r for r in rows if (r.get('mode') or '') == mode]
        return max(exact, key=lambda r: len(r.get('scores') or {})) if exact else None
    for want in MODE_PREF.get(model, []):
        for r in rows:
            if (r.get('mode') or '') == want:
                return r
    return max(rows, key=lambda r: len(r.get('scores') or {}))


def main():
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    by_model = {}
    for r in data['rows']:
        by_model.setdefault(r['model'], []).append(r)

    replaced = added = 0
    unmatched = []
    for bench, block in DATA.items():
        for line in block.strip().splitlines():
            if not line.strip():
                continue
            head, value = line.strip().rsplit(':', 1)
            model, _, mode = head.partition('~')
            pool = by_model.get(model)
            if not pool and model in NEW_MODELS:
                spec = NEW_MODELS[model]
                row = {'company': spec['company'], 'model': model, 'mode': spec['mode'],
                       'released': spec['released'], 'sources': [], 'scores': {}}
                data['rows'].append(row)
                by_model[model] = pool = [row]
            if not pool:
                unmatched.append(model)
                continue
            row = pick(pool, model, mode or None)
            if row is None:
                unmatched.append(f'{model}~{mode}')
                continue
            sources = row.setdefault('sources', [])
            if not any(s.get('label') == SOURCE_LABEL for s in sources):
                sources.append({'label': SOURCE_LABEL, 'url': SOURCE_URL})
            entries = row.setdefault('scores', {}).setdefault(bench, [])
            entry = {'value': value, 'source_label': SOURCE_LABEL, 'source_url': SOURCE_URL}
            idx = [i for i, e in enumerate(entries) if e.get('source_label') == SOURCE_LABEL]
            if idx:
                if entries[idx[0]] == entry:
                    continue
                entries[idx[0]] = entry
                for i in reversed(idx[1:]):
                    del entries[i]
                replaced += 1
            else:
                entries.append(entry)
                added += 1

    YML_PATH.write_text(yaml.dump(data, default_flow_style=False, allow_unicode=True,
                                  sort_keys=False, width=1000), encoding='utf-8')
    print(f'replaced={replaced} added={added}')
    if unmatched:
        print('unmatched:', sorted(set(unmatched)))


if __name__ == '__main__':
    main()
