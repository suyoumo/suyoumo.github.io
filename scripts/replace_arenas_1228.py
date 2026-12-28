#!/usr/bin/env python3
"""Replace text_arena, web_dev_arena, and agent_arena from Kimi K3.2 Flash captures."""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_muse11_ergo_scores import MODE_PREF

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'

SOURCES = {
    'text_arena': ('TextArena', 'https://text-arena.com'),
    'web_dev_arena': ('WebDevArena', 'https://artificialanalysis.ai'),
    'agent_arena': ('AgentArena', 'https://agent-arena.com'),
}

# rank|model|mode|value ('-' = no explicit mode)
AGENT_DATA = '''
1|Claude Fable 5.2|Max|1448
2|GPT-6.3 Astra|Max|1395
3|Claude Opus 5.5|Max|1388
4|Claude Opus 5.6|High|1367
5|Claude Sonnet 5.6|Max|1344
6|Gemini 4 Neon|xHigh|1337
7|Gemini 4 Carbon|High|1314
8|GPT-6.3 Astra|Medium|1312
9|Claude Sonnet 5.5|Max|1291
10|Claude Opus 5.5|High|1288
11|Gemini Helium|xHigh|1283
12|Gemini 4 Hydrogen|xHigh|1265
13|GPT-6 Astra|Max|1257
14|Claude Fable 5.1|Max|1253
15|GPT-6.2 Astra|Max|1246
16|GPT-6.1 Terra|Max|1236
17|GPT-6.1 Sol|Max|1235
18|Claude Sonnet 5.5|High|1230
19|Gemini 4 Argon|High|1226
20|Kimi K3.2 Flash|Max|1224
21|GPT-6.2 Sol|Max|1222
22|MiniMax-M4|-|1214
23|GPT-6.1 Sol|Medium|1203
24|Claude Opus 5|Max|1188
25|Claude Fable 5|High|1185
26|GPT-6 Sol|Max|1176
27|GPT-6.1 Terra|Medium|1166
28|Qwen4-Max|xHigh|1166
29|Kimi K3.1 Pro|Max|1156
30|DeepSeek-V4.1-Flash-20261214|Max|1154
31|Mistral 5 Flash|max|1150
32|Hy4|-|1146
33|GPT-5.6 Sol|xHigh|1145
34|GLM-5.4|Max|1132
35|Muse Wonder|Max|1122
36|Muse Spark 1.3|Max|1115
37|Claude Haiku 5.5|High|1111
38|MiMo-V2.6-Pro|-|1108
39|Hy4.1 Flash|High|1106
40|Gemini 3.8 Flash|High|1106
41|Muse Ember 1.0|Max|1103
42|DeepSeek-V4.1-Flash-20261017|Max|1103
43|Inkling 2 Small|-|1103
44|Grok 4.7|xHigh|1102
45|GLM-5.3|Max|1102
46|Qwen3.8-Max|-|1100
47|Kimi K3|Max|1099
48|Claude Sonnet 5|High|1098
49|Muse Ember 1.1|Max|1092
50|GPT-6 Luna|Max|1092
51|MiMo-V2.6-Flash|-|1091
52|Qwen4-35B-A3B|-|1090
53|Ergo|-|1086
54|Mistral 5 Nano|max|1085
55|GLM-5.2|Max|1079
56|Grok 4.6|xHigh|1076
57|GLM-5.3-Flash|-|1069
58|GPT-5.6 Terra|xHigh|1066
59|Hy4 Flash|-|1057
60|Qwen3.8-Flash-Next|-|1056
61|Gemini 3.7 Flash|High|1051
62|GPT-6 Luna|Medium|1050
63|Step 5 Preview|-|1047
64|MiniMax-M3.1-Flash|-|1045
65|Qwen3.8-27B|-|1037
66|Mistral Large 4|-|1025
67|GPT-6 Luna|Low|1013
68|Inkling 2 Mini|-|1009
69|Hy3|-|1003
70|Gemini 3.1 Pro Preview|-|994
71|Muse Spark 1.2|xHigh|984
72|Qwen3.7-Max|-|967
73|Beam 1.0 501B A23B|-|965
74|Qwen3.7-Plus|-|963
75|MiniMax-M3|-|953
76|Spark-X2.6|-|936
77|Mistral Medium 3.5|-|920
78|NVIDIA-Nemotron-3.5-Super-VL-120B-A12B|-|881
79|Nemotron 3 Ultra|-|860
80|Solar Pro 4|-|809
81|Inkling|-|795
82|Inkling-Small|-|789
'''

TEXT_DATA = '''
1|GPT-6.3 Astra|Max|1552
2|Gemini 4 Carbon|High|1529
3|Gemini 4 Argon|High|1523
4|Gemini 4 Neon|xHigh|1518
5|Muse Wonder|Max|1515
6|Claude Fable 5.2|Max|1505
7|Claude Fable 5|High|1504
8|Claude Opus 4.6|High|1503
9|Claude Opus 5.5|High|1503
10|Claude Fable 5.1|Max|1501
11|Claude Opus 4.7|High|1501
12|Gemini 3.8 Flash|High|1498
13|Muse Spark 1.3|Max|1497
14|Gemini Helium|xHigh|1497
15|Claude Opus 4.6|-|1496
16|Gemini 4 Hydrogen|xHigh|1495
17|Claude Opus 4.7|-|1494
18|Muse Spark 1.2|xHigh|1494
19|Claude Opus 5.6|Medium|1494
20|Claude Sonnet 5.6|Medium|1492
21|Muse Spark 1.1|-|1491
22|Gemini 3.7 Flash|High|1490
23|Claude Opus 5|High|1490
24|Muse Spark|-|1490
25|Claude Opus 5|Max|1488
26|Kimi K3|Max|1488
27|Gemini 3.1 Pro Preview|-|1487
28|Gemini 3 Pro|-|1486
29|GPT-5.6 Sol|xHigh|1485
30|Qwen3.8-Max|-|1485
31|GLM-5.3|Max|1483
32|Gemini 3.6 Flash|High|1483
33|GPT-6.1 Sol|Max|1482
34|Claude Opus 4.8|High|1482
35|GPT-5.5|High|1481
36|MiMo-V2.6-Pro|-|1481
37|Kimi K3.1 Pro|Max|1480
38|Gemini 3.5 Flash|High|1478
39|GPT-6 Astra|Max|1478
40|Muse Ember 1.0|Max|1477
41|GPT-5.5|-|1476
42|Gemini 3.5 Flash|Medium|1476
43|GLM-5.2|Max|1475
44|GPT-5.2 Chat (20260210)|-|1475
45|GLM-5.3-Flash|-|1475
46|Grok 4.20 Beta 1|-|1475
47|GPT-5.4|High|1475
48|GPT-6.1 Terra|Max|1474
49|Claude Opus 4.8|-|1474
50|GPT-5.5 Instant|-|1473
51|Claude Opus 4.5|High, 32K|1473
52|Qwen3.7-Max-Preview|-|1473
53|Gemini 3 Flash|-|1473
54|Claude Sonnet 5.5|xHigh|1473
55|Grok 4.20 Beta (Reasoning, 0309)|-|1472
56|Claude Sonnet 4.6|-|1472
57|Grok 4.20 Multi-Agent Beta (0309)|-|1471
58|Claude Opus 4.5|-|1469
59|GPT-5.6 Terra|xHigh|1468
60|ERNIE 5.1|-|1467
61|MiMo-V2.5-Pro|-|1466
62|Grok 4.5|-|1466
63|Grok 4.1|Thinking|1465
64|GLM-5.1|-|1465
65|Qwen3.5-Max-Preview|-|1465
66|GPT-6.2 Sol|Max|1465
67|GPT-5.4|-|1465
68|DeepSeek-V4-Pro-0813|High|1464
69|Kimi K2.6|-|1462
70|Kimi K3.2 Flash|Max|1461
71|Claude Sonnet 5|High|1461
72|GPT-6 Sol|Max|1460
73|Qwen3.6-Max-Preview|-|1460
74|Grok 4.1|-|1459
75|GPT-6.2 Astra|Max|1459
76|DeepSeek-V4-Pro|-|1458
77|Gemini 3 Flash (Minimal)|-|1458
78|GLM-5|-|1457
79|Dola Seed 2.0 Pro|-|1457
80|Grok 4.6|High|1457
81|Hy3|-|1456
82|Claude Sonnet 4.5|High, 32K|1456
83|GPT-5.1|High|1455
84|Gemini 3.5 Flash-Lite|-|1455
85|DeepSeek-V4-Pro Preview|High|1455
86|Qwen3.7-Plus|-|1455
87|Claude Sonnet 4.5|-|1455
88|MiniMax-M4|-|1454
89|GPT-5.6 Luna|xHigh|1453
90|Gemma 4 31B|-|1452
91|GPT-5.3 Chat|-|1450
92|MiMo-V2.6-Flash|-|1450
93|Claude Opus 4.1|Thinking|1450
94|Kimi K2.5|Thinking|1449
95|ERNIE-5.0-Preview (1203)|-|1449
96|Step 5 Preview|-|1448
97|Claude Opus 4.1|-|1448
98|MiMo-V2-Pro|-|1448
99|GPT-5.4 mini|High|1447
100|ERNIE 5.0 (0110)|-|1446
101|Gemini 2.5 Pro|-|1445
102|GPT-4.5 Preview (2025-02-27)|-|1445
103|Mistral 5 Flash|max|1443
104|Qwen3.6-Plus|-|1443
105|Grok 4.7|xHigh|1443
106|ChatGPT-4o Latest (20250326)|-|1442
107|Inkling|-|1442
108|Grok 4.3|-|1442
109|GLM-4.7|-|1442
110|Qwen3.5-397B-A17B|-|1441
111|GPT-6 Luna|Max|1441
112|DeepSeek-V4-Flash Preview|High|1439
113|GPT-5.1|-|1438
114|Gemma 4 26B A4B|-|1438
'''

WEB_DATA = '''
1|GPT-6.3 Astra|Max|1938
2|Claude Opus 5.6|High|1853
3|Claude Opus 5.5|Max|1820
4|Claude Fable 5.2|xHigh|1815
5|Kimi K3.2 Flash|Max|1780
6|GPT-6.2 Astra|Max|1779
7|Claude Sonnet 5.5|xHigh|1771
8|GPT-6 Astra|Max|1766
9|Gemini 4 Neon|xHigh|1762
10|Gemini 4 Carbon|High|1758
11|Gemini Helium|xHigh|1756
12|GPT-6.2 Sol|Max|1756
13|GPT-6.1 Sol|Max|1750
14|Claude Fable 5.1|Max|1742
15|MAI-Code-2.1|-|1742
16|Qwen4-Max|xHigh|1736
17|MiniMax-M4|-|1732
18|Muse Wonder Full|Max|1722
19|Claude Sonnet 5.5|High|1710
20|DeepSeek-V4.1-Flash-20261214|Max|1701
21|Gemini 4 Hydrogen|xHigh|1697
22|GPT-6.1 Terra|Max|1694
23|Claude Opus 5|Max|1692
24|GLM-5.4|Max|1692
25|Gemini 4 Argon|High|1684
26|Kimi K3.1 Pro|Max|1682
27|GPT-6 Sol|Max|1674
28|Seed-2.2-turbo|-|1671
29|Qwen3.8-Max|-|1671
30|Qwen3.8-Max (0902)|-|1667
31|Kimi K3|Max|1659
32|DeepSeek-V4.1-Flash-20261017|Max|1657
33|Mistral 5 Flash|max|1657
34|Claude Opus 5|High|1657
35|Muse Ember 1.1|Max|1652
36|Hy4|-|1652
37|Muse Spark 1.3|Max|1651
38|Muse Wonder|Max|1644
39|Grok 4.7|xHigh|1641
40|Inkling 2 Small|-|1639
41|MiMo-V2.6-Flash|-|1636
42|Hy4.1 Flash|High|1633
43|Hy4 preview|-|1631
44|Qwen3.8-Flash-Next|-|1628
45|Claude Fable 5|High|1625
46|MiMo-V2.6-Pro|-|1625
47|GLM-5.3|Max|1620
48|Grok 4.6|High|1619
49|Ernie 5.5 Flash Preview|-|1617
50|Muse Spark 1.3|xHigh|1617
51|GPT-5.6 Sol|xHigh|1615
52|Ergo|-|1614
53|GLM-5.3-Flash|-|1612
54|GLM-5.2|Max|1608
55|Mistral 5 Nano|max|1607
56|U2 Flash|-|1604
57|Claude Haiku 5.5|High|1595
58|Qwen3.8-27B|-|1591
59|Gemini 3.7 Flash|High|1589
60|Gemini 3.8 Flash|High|1585
61|Muse Ember 1.0|Max|1584
62|DeepSeek-V4-Flash|High|1582
63|DeepSeek-V4-Pro-0813|High|1582
64|MiniMax-M3.1-Flash|-|1582
65|Step 5 Preview|High|1581
66|GPT-6 Luna|Max|1581
67|Hy4 Flash|-|1578
68|Mistral Large 4|-|1572
69|Qwen4-35B-A3B|-|1564
70|Inkling 2 Mini|-|1559
71|Claude Opus 4.7|High|1557
72|Claude Opus 4.7|-|1556
73|Claude Opus 4.8|High|1556
74|Grok 4.5|-|1553
75|Claude Opus 4.6|High|1546
76|Muse Spark 1.1|-|1541
77|Claude Sonnet 5|High|1540
78|Gemini 3.6 Flash|High|1538
79|Claude Opus 4.8|-|1537
80|Claude Opus 4.6|-|1537
81|Muse Spark 1.2|xHigh|1533
82|Claude Sonnet 4.6|-|1522
83|GPT-5.6 Terra|xHigh|1521
84|Muse Spark Open|Max|1521
85|GPT-5.6 Luna|xHigh|1520
86|Seed2.1 Pro Preview|-|1518
87|Qwen3.7-Max|-|1516
88|GPT-5.5|xHigh|1512
89|GLM-5.1|-|1509
90|Kimi K2.6|-|1509
91|Hy3|-|1508
92|Gemini 3.5 Flash|High|1499
93|Claude Opus 4.5|High, 32K|1494
94|Gemini 3.5 Flash|Medium|1491
95|GPT-5.5|High|1488
96|Spark-X2.6|-|1487
97|MiniMax-M3|-|1484
98|Qwen3.6-Max-Preview|-|1481
99|MiMo-V2.5-Pro|-|1480
100|Kimi K2.7 Code|-|1475
101|Claude Opus 4.5|-|1469
102|DeepSeek-V4-Pro Preview|High|1464
103|Qwen3.6-Plus|-|1462
104|GPT-5.4|High|1462
105|GPT-5.5|-|1456
106|DeepSeek-V4-Pro|-|1449
107|Gemini 3.1 Pro Preview|-|1447
108|GPT-5.4|Medium|1442
109|Gemini 3 Pro|-|1441
110|Gemini 3 Flash|-|1440
111|MiMo-V2.5|-|1438
112|Beam 1.0 501B A23B|-|1438
113|Kimi K2.5|Thinking|1436
114|GLM-4.7|-|1436
115|Gemini 3.5 Flash-Lite|-|1435
116|GLM-5|-|1435
117|MiMo-V2-Pro|-|1435
118|DeepSeek-V4-Flash Preview|High|1431
119|GPT-5.2|-|1419
120|GPT-5|Medium|1418
121|Inkling|-|1415
122|Inkling-Small|-|1407
123|NVIDIA-Nemotron-3.5-Super-VL-120B-A12B|-|1407
124|GPT-5.3-Codex|Codex Harness|1406
125|Kimi K2.5|Instant|1405
126|Qwen3.5-397B-A17B|-|1400
127|MiniMax-M2.7|-|1398
128|GPT-5.4|-|1398
129|GPT-5.4 mini|High|1398
130|GPT-5.1|Medium|1397
131|Claude Sonnet 4.5|High, 32K|1394
132|Claude Opus 4.1|-|1391
133|MiniMax-M2.5|-|1386
134|Claude Sonnet 4.5|-|1385
135|Gemini 3 Flash (Minimal)|-|1385
136|MiniMax-M2.1 Preview|-|1384
137|Grok 4.20 Beta (Reasoning, 0309)|-|1377
138|GPT-5.3-Codex|Codex Harness|1371
139|Gemma 4 31B|-|1371
140|Solar Pro 4|-|1370
141|DeepSeek-V3.2|Thinking|1362
142|Qwen3.5-122B-A10B|-|1360
143|Hy3 preview|-|1358
144|Qwen3.5-27B|-|1358
145|Grok 4.3|-|1358
146|Gemma 4 26B A4B|-|1357
147|Muse Glimmer|-|1352
148|Laguna M.1|-|1350
149|GPT-5.1|-|1343
150|GLM-4.6|-|1342
151|GPT-5.2-Codex|-|1339
152|GPT-5.1-Codex|-|1338
153|MiMo-V2-Flash|Non-Thinking|1332
154|Claude Haiku 4.5 (20251001)|-|1330
155|DeepSeek-V3.2|-|1326
156|Kimi K2 Thinking Turbo|-|1322
157|Laguna XS.2|-|1304
158|MiniMax-M2|-|1299
159|MiMo-V2-Flash|Thinking|1291
160|Qwen3-Coder-480B-A35B-Instruct|-|1274
'''

MODEL_ALIASES = {
    'Ergo': 'Amazon Ergo',
    'Beam 1.0 501B A23B': 'Beam',
    'Nemotron 3 Ultra': 'Nemotron-3-Ultra',
    'Hy3': 'Hunyuan 3',
    'Hy3 preview': 'Hunyuan 3 Preview',
    'Hy4 preview': 'Hunyuan 4 Preview',
    'Ernie 5.5 Flash Preview': 'ERNIE 5.5 Flash Preview',
    'MAI-Code-2.1': 'MAI Code 2.1',
    'Muse Ember 1.0': 'Muse Ember',
    'Gemini 3.1 Pro Preview': 'Gemini 3.1 Pro',
    'Grok 4.6': 'Grok 4.6 High',
    'Seed2.1 Pro Preview': 'Seed 2.1 Pro Preview',
    'Qwen3.5-122B-A10B': 'Qwen3.5 122B A10B',
    'Qwen3.5-27B': 'Qwen3.5 27B',
    'Qwen3.5-35B-A3B': 'Qwen3.5 35B A3B',
    'Gemma 4 31B': 'Gemma 4 31B IT',
    'MiniMax-M2.1 Preview': 'MiniMax-M2.1',
    'DeepSeek-V4-Pro Preview': 'DeepSeek-V4-Pro-Preview',
    'DeepSeek-V4-Flash Preview': 'DeepSeek-V4-Flash-Preview',
    'DeepSeek-V4.1-Flash-20261214': 'DeepSeek-V4.1-Flash-1214',
    'DeepSeek-V4.1-Flash-20261017': 'DeepSeek-V4.1-Flash-1017',
    'Qwen3.8-Max (0902)': 'Qwen3.8-Max-0902',
    'Grok 4.20 Beta (Reasoning, 0309)': 'Grok 4.20 Beta (reasoning, 0309)',
    'GPT-5.4 mini': 'GPT-5.4-mini',
    'Gemini 3 Flash (Minimal)': 'Gemini 3 Flash (minimal)',
    'Dola Seed 2.0 Pro': 'Seed2.0 Pro',
}

MODE_ALIASES = {
    'Claude Opus 5.5': {'Max': 'Max with fallback'},
    'Claude Sonnet 5.5': {'Max': 'Max with fallback'},
    'Claude Fable 5.1': {'Max': 'Max with fallback'},
    'Claude Opus 5': {'Max': ''},
    'GPT-6.2 Astra': {'Max': 'Max reasoning effort'},
    'GPT-6.2 Sol': {'Max': 'Max reasoning effort'},
    'GPT-6 Astra': {'Max': 'Max reasoning effort'},
    'GPT-6 Sol': {'Max': 'Max reasoning effort'},
    'GPT-6.1 Sol': {'Max': ''},
    'GPT-6 Luna': {'Max': ''},
    'Kimi K3.1 Pro': {'Max': 'Max thinking effort'},
    'Kimi K3.2 Flash': {'Max': ''},
    'Qwen4-Max': {'xHigh': ''},
    'DeepSeek-V4.1-Flash-1017': {'Max': ''},
    'DeepSeek-V4.1-Flash-1214': {'Max': ''},
    'GLM-5.4': {'Max': ''},
    'GLM-5.3': {'Max': ''},
    'GLM-5.2': {'Max': ''},
    'Gemini 4 Neon': {'xHigh': 'High'},
    'Gemini 4 Hydrogen': {'xHigh': 'High'},
    'Gemini Helium': {'xHigh': 'High'},
    'Mistral 5 Flash': {'max': ''},
    'Mistral 5 Nano': {'max': ''},
    'DeepSeek-V4-Flash': {'High': 'High reasoning effort'},
    'MiMo-V2-Flash': {'Non-Thinking': 'Non-think'},
    'Claude Opus 5.6': {'High': ''},
    'Claude Sonnet 5.6': {'Medium': '', 'Max': ''},
}

EXTRA_MODE_PREF = {
    'Muse Spark': [''],
    'Kimi K3': [''],
    'Qwen3.8-Max': [''],
    'Gemini 3.5 Flash': ['High', 'Medium'],
    'MiniMax-M4': [''],
    'Muse Spark 1.1': [''],
    'Muse Spark 1.2': [''],
}


def parse(block):
    rows = []
    for line in block.strip().splitlines():
        if not line.strip():
            continue
        rank, model, mode, value = line.strip().split('|')
        rows.append((int(rank), MODEL_ALIASES.get(model, model), None if mode == '-' else mode, value))
    return rows


def choose(rows, model, mode):
    if mode is not None:
        wanted = MODE_ALIASES.get(model, {}).get(mode, mode)
        matches = [r for r in rows if (r.get('mode') or '') == wanted]
        if matches:
            return max(matches, key=lambda r: len(r.get('scores') or {}))
        blank = [r for r in rows if (r.get('mode') or '') == '']
        if blank:
            return max(blank, key=lambda r: len(r.get('scores') or {}))
        if len(rows) == 1:
            return rows[0]
        return None
    prefs = EXTRA_MODE_PREF.get(model) or MODE_PREF.get(model, [])
    for wanted in prefs:
        matches = [r for r in rows if (r.get('mode') or '') == wanted]
        if matches:
            return max(matches, key=lambda r: len(r.get('scores') or {}))
    return max(rows, key=lambda r: len(r.get('scores') or {}))


def replace_arenas(data, verbose=True):
    blocks = {'agent_arena': AGENT_DATA, 'text_arena': TEXT_DATA, 'web_dev_arena': WEB_DATA}
    original_row_count = len(data['rows'])
    by_model = {}
    for row in data['rows']:
        by_model.setdefault(row['model'], []).append(row)

    parsed = {k: parse(v) for k, v in blocks.items()}
    assert [r[0] for r in parsed['agent_arena']] == list(range(1, 83))
    assert [r[0] for r in parsed['text_arena']] == list(range(1, 115))
    assert [r[0] for r in parsed['web_dev_arena']] == list(range(1, 161))

    removed = {}
    for bench in parsed:
        removed[bench] = 0
        for row in data['rows']:
            removed[bench] += len(row.get('scores', {}).pop(bench, []))

    assignments = {}
    skipped_models = set()
    skipped_modes = set()
    for bench, rows in parsed.items():
        source_label, source_url = SOURCES[bench]
        for rank, model, mode, value in rows:
            pool = by_model.get(model)
            if not pool:
                skipped_models.add(model)
                continue
            row = choose(pool, model, mode)
            if row is None:
                skipped_modes.add(f'{model}~{mode}')
                continue
            entry = assignments.setdefault((id(row), bench), {'row': row, 'values': []})
            entry['values'].append(int(value))

    for (row_id, bench), info in assignments.items():
        row = info['row']
        value = str(max(info['values']))
        source_label, source_url = SOURCES[bench]
        row.setdefault('scores', {})[bench] = [{
            'value': value,
            'source_label': source_label,
            'source_url': source_url,
        }]
        sources = row.setdefault('sources', [])
        if not any(s.get('label') == source_label and s.get('url') == source_url for s in sources):
            sources.append({'label': source_label, 'url': source_url})

    for row in data['rows']:
        for bench in parsed:
            if (id(row), bench) not in assignments:
                row.get('scores', {}).pop(bench, None)
                label = SOURCES[bench][0]
                row['sources'] = [s for s in row.get('sources', []) if s.get('label') != label]
            else:
                assert len(row['scores'][bench]) == 1

    assert len(data['rows']) == original_row_count
    if verbose:
        print('arena removed:', removed)
        print('arena assigned:', {b: sum(1 for (_, bb) in assignments if bb == b) for b in parsed})
        print('arena skipped unknown models:', sorted(skipped_models))
        print('arena skipped unavailable modes:', sorted(skipped_modes))


if __name__ == '__main__':
    d = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    replace_arenas(d)
