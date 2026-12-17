#!/usr/bin/env python3
"""Replace AgentArena and WebDevArena scores with the latest captures."""
import argparse
from pathlib import Path

import yaml

from add_muse11_ergo_scores import MODE_PREF

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
SOURCES = {
    'agent_arena': ('AgentArena', 'https://agent-arena.com'),
    'web_dev_arena': ('WebDevArena', 'https://artificialanalysis.ai'),
}

AGENT_DATA = '''
1|Claude Fable 5.2|Max|1433
2|Claude Opus 5.5|Max|1361
3|GPT-6.3 Astra|Max|1340
4|Gemini 4 Neon|xHigh|1331
5|Gemini 4 Carbon|High|1310
6|Claude Opus 5.5|High|1281
7|Claude Sonnet 5.5|Max|1277
8|GPT-6.3 Astra|Medium|1270
9|Claude Fable 5.1|Max|1267
10|Gemini 4 Hydrogen|xHigh|1267
11|GPT-6 Astra|Max|1260
12|GPT-6.1 Terra|Max|1236
13|GPT-6.1 Sol|Max|1234
14|GPT-6.2 Astra|Max|1231
15|Gemini 4 Argon|High|1228
16|Claude Sonnet 5.5|High|1218
17|Muse Wonder Full|Max|1198
18|GPT-6.1 Sol|Medium|1197
19|Claude Opus 5|Max|1197
20|GPT-6 Sol|Max|1185
21|MiniMax-M4|-|1183
22|GPT-6.2 Sol|Max|1177
23|Claude Fable 5|High|1173
24|Hy4|-|1158
25|Qwen4-Max|xHigh|1156
26|Kimi K3.1 Pro|Max|1155
27|GPT-6.1 Terra|Medium|1154
28|DeepSeek-V4.1-Flash-20261214|Max|1152
29|GPT-5.6 Sol|xHigh|1146
30|Gemini 3.8 Flash|High|1126
31|Muse Wonder|Max|1119
32|Grok 4.7|xHigh|1119
33|Muse Ember 1.1|Max|1118
34|Claude Sonnet 5|High|1115
35|Muse Spark 1.3|Max|1115
36|Kimi K3|Max|1107
37|GLM-5.4|Max|1105
38|Grok 4.6|xHigh|1103
39|Inkling 2 Small|Preliminary|1101
40|MiMo-V2.6-Pro|-|1099
41|GLM-5.3|Max|1099
42|GPT-6 Luna|Max|1096
43|DeepSeek-V4.1-Flash-20261017|Max|1095
44|Claude Haiku 5.5|High|1092
45|Qwen3.8-Max|-|1091
46|Muse Ember|Max|1089
47|GLM-5.2|Max|1086
48|Qwen4-35B-A3B|-|1085
49|MiMo-V2.6-Flash|-|1077
50|DeepSeek-V4-Pro-0813|High|1072
51|Gemini 3.7 Flash|High|1071
52|Ergo|-|1069
53|GPT-5.6 Terra|xHigh|1067
54|Hy4 Flash|-|1055
55|GPT-6 Luna|Medium|1055
56|GLM-5.3-Flash|-|1054
57|Step 5 Preview|-|1047
58|MiniMax-M3.1-Flash|-|1045
59|Qwen3.8-Flash-Next|-|1037
60|Qwen3.8-27B|-|1036
61|Gemini 3.1 Pro Preview|-|1035
62|Mistral Large 4|-|1013
63|GPT-6 Luna|Low|1008
64|Inkling 2 Mini|-|1002
65|Hy3|-|995
66|Beam 1.0 501B A23B|-|992
67|Qwen3.7-Max|-|992
68|Muse Spark 1.1|-|987
69|Muse Spark 1.2|xHigh|987
70|Qwen3.7-Plus|-|980
71|MiMo-V2.5-Pro|-|968
72|MiniMax-M3|-|964
73|Spark-X2.6|-|946
74|Mistral Medium 3.5|-|935
75|NVIDIA-Nemotron-3.5-Super-VL-120B-A12B|-|896
76|Nemotron 3 Ultra|-|867
77|Inkling|-|864
78|Inkling-Small|-|854
79|Solar Pro 4|-|808
'''

WEB_DATA = '''
1|GPT-6.3 Astra|Max|1949
2|Claude Opus 5.5|Max|1818
3|Claude Fable 5.2|xHigh|1817
4|GPT-6.2 Astra|Max|1776
5|Claude Sonnet 5.5|xHigh|1771
6|GPT-6 Astra|Max|1766
7|Gemini 4 Carbon|High|1758
8|Gemini 4 Neon|xHigh|1758
9|GPT-6.2 Sol|Max|1755
10|GPT-6.1 Sol|Max|1750
11|Claude Fable 5.1|Max|1743
12|Qwen4-Max|xHigh|1739
13|MAI-Code-2.1|-|1737
14|MiniMax-M4|-|1732
15|Muse Wonder Full|Max|1722
16|Claude Sonnet 5.5|High|1711
17|DeepSeek-V4.1-Flash-20261214|Max|1710
18|Gemini 4 Hydrogen|xHigh|1701
19|GPT-6.1 Terra|Max|1692
20|Claude Opus 5|Max|1692
21|GLM-5.4|Max|1691
22|Gemini 4 Argon|High|1684
23|Kimi K3.1 Pro|Max|1683
24|GPT-6 Sol|Max|1673
25|Seed-2.2-turbo|-|1672
26|Qwen3.8-Max|-|1671
27|Qwen3.8-Max (0902)|-|1668
28|Kimi K3|Max|1660
29|Claude Opus 5|High|1657
30|DeepSeek-V4.1-Flash-20261017|Max|1656
31|Hy4|-|1652
32|Muse Spark 1.3|Max|1651
33|Muse Ember 1.1|Max|1645
34|Muse Wonder|Max|1642
35|Grok 4.7|xHigh|1641
36|Inkling 2 Small|-|1639
37|MiMo-V2.6-Flash|-|1635
38|Hy4 preview|-|1632
39|Qwen3.8-Flash-Next|-|1626
40|MiMo-V2.6-Pro|-|1626
41|Claude Fable 5|High|1625
42|GLM-5.3|Max|1622
43|Grok 4.6|High|1618
44|Muse Spark 1.3|xHigh|1618
45|Ernie 5.5 Flash Preview|-|1617
46|GPT-5.6 Sol|xHigh|1616
47|GLM-5.3-Flash|-|1613
48|Ergo|-|1613
49|GLM-5.2|Max|1608
50|U2 Flash|-|1606
51|Claude Haiku 5.5|High|1595
52|Qwen3.8-27B|-|1591
53|Gemini 3.7 Flash|High|1589
54|Gemini 3.8 Flash|High|1584
55|DeepSeek-V4-Flash|High|1582
56|DeepSeek-V4-Pro-0813|High|1582
57|MiniMax-M3.1-Flash|-|1582
58|Muse Ember|Max|1582
59|GPT-6 Luna|Max|1580
60|Step 5 Preview|High|1579
61|Hy4 Flash|-|1578
62|Mistral Large 4|-|1572
63|Qwen4-35B-A3B|-|1565
64|Inkling 2 Mini|-|1560
65|Claude Opus 4.7|High|1558
66|Claude Opus 4.8|High|1556
67|Claude Opus 4.7|-|1556
68|Grok 4.5|-|1553
69|Claude Opus 4.6|High|1546
70|Muse Spark 1.1|-|1541
71|Claude Sonnet 5|High|1540
72|Gemini 3.6 Flash|High|1538
73|Claude Opus 4.8|-|1537
74|Claude Opus 4.6|-|1537
75|Muse Spark 1.2|xHigh|1534
76|Muse Spark Open|Max|1524
77|Claude Sonnet 4.6|-|1522
78|GPT-5.6 Terra|xHigh|1521
79|GPT-5.6 Luna|xHigh|1520
80|Seed2.1 Pro Preview|-|1517
81|Qwen3.7-Max|20260517|1516
82|GPT-5.5|xHigh|1512
83|Kimi K2.6|-|1509
84|GLM-5.1|-|1509
85|Hy3|-|1507
86|Gemini 3.5 Flash|High|1500
87|Claude Opus 4.5|High, 32K, 20251101|1494
88|Gemini 3.5 Flash|Medium|1491
89|GPT-5.5|High|1488
90|Spark-X2.6|-|1487
91|MiniMax-M3|-|1484
92|Qwen3.6-Max-Preview|-|1482
93|MiMo-V2.5-Pro|-|1480
94|Kimi K2.7 Code|-|1474
95|Claude Opus 4.5|20251101|1469
96|DeepSeek-V4-Pro Preview|High|1464
97|Qwen3.6-Plus|-|1462
98|GPT-5.4|High|1462
99|GPT-5.5|Codex Harness|1456
100|DeepSeek-V4-Pro|-|1449
101|Gemini 3.1 Pro Preview|-|1447
102|GPT-5.4|Medium|1442
103|Gemini 3 Pro|-|1441
104|Gemini 3 Flash|-|1440
105|MiMo-V2.5|-|1438
106|Beam 1.0 501B A23B|-|1438
107|Kimi K2.5|Thinking|1436
108|GLM-4.7|-|1436
109|GLM-5|-|1435
110|Gemini 3.5 Flash-Lite|-|1435
111|MiMo-V2-Pro|-|1435
112|DeepSeek-V4-Flash Preview|High|1431
113|GPT-5.2|-|1419
114|GPT-5|Medium|1418
115|Inkling|-|1414
116|Inkling-Small|-|1408
117|GPT-5.3-Codex|Codex Harness|1406
118|Kimi K2.5|Instant|1405
119|NVIDIA-Nemotron-3.5-Super-VL-120B-A12B|NVFP4|1404
120|Qwen3.5-397B-A17B|-|1400
121|GPT-5.4|-|1399
122|MiniMax-M2.7|-|1398
123|GPT-5.4 mini|High|1398
124|GPT-5.1|Medium|1397
125|Claude Sonnet 4.5|High, 32K|1394
126|Claude Opus 4.1|20250805|1391
127|MiniMax-M2.5|-|1386
128|Claude Sonnet 4.5|-|1385
129|Gemini 3 Flash (Minimal)|-|1385
130|MiniMax-M2.1 Preview|-|1384
131|Grok 4.20 Beta (Reasoning, 0309)|-|1377
132|GPT-5.3-Codex|Codex Harness|1371
133|Gemma 4 31B|-|1371
134|Solar Pro 4|-|1369
135|DeepSeek-V3.2|Thinking|1363
136|Qwen3.5-122B-A10B|-|1360
137|Hy3 preview|-|1359
138|Gemma 4 26B A4B|-|1358
139|Qwen3.5-27B|-|1358
140|Grok 4.3|-|1358
141|Muse Glimmer|-|1353
142|Laguna M.1|-|1351
143|GPT-5.1|-|1342
144|GLM-4.6|-|1342
145|GPT-5.2-Codex|-|1339
146|GPT-5.1-Codex|-|1338
147|MiMo-V2-Flash|Non-Thinking|1332
148|Claude Haiku 4.5 (20251001)|-|1330
149|DeepSeek-V3.2|-|1326
150|Kimi K2 Thinking Turbo|-|1322
151|Laguna XS.2|-|1303
152|MiniMax-M2|-|1299
153|MiMo-V2-Flash|Thinking|1291
154|Qwen3-Coder-480B-A35B-Instruct|-|1275
155|DeepSeek-V3.2-Exp|-|1272
156|Mistral Medium 3.5|-|1263
157|KAT-Coder-Pro V1|-|1257
158|Gemini 3.1 Flash-Lite Preview|-|1256
159|Qwen3.5-35B-A3B|-|1253
160|GPT-5.1-Codex-Mini|-|1244
161|Qwen3.5-Flash|-|1243
162|Grok 4.1 Fast (Reasoning)|-|1242
163|Trinity Large Thinking|-|1238
164|Mistral Large 3|-|1234
165|Gemini 2.5 Pro|-|1227
166|Grok 4.1|Thinking|1216
167|Devstral 2|-|1196
168|Granite 4.1 8B|-|1193
169|Mercury 2|-|1170
170|Grok Code Fast 1|-|1166
171|Grok 4 Fast (Reasoning)|-|1159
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
    'Grok 4.1 Fast (Reasoning)': 'Grok 4.1 Fast (reasoning)',
    'Grok 4 Fast (Reasoning)': 'Grok 4 Fast (reasoning)',
    'Gemini 3 Flash (Minimal)': 'Gemini 3 Flash (minimal)',
    'Claude Haiku 4.5': 'Claude Haiku 4.5 (20251001)',
    'GPT-5.4 mini': 'GPT-5.4-mini',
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
    'Qwen4-Max': {'xHigh': ''},
    'DeepSeek-V4.1-Flash-1017': {'Max': ''},
    'DeepSeek-V4.1-Flash-1214': {'Max': ''},
    'GLM-5.4': {'Max': ''},
    'GLM-5.3': {'Max': ''},
    'GLM-5.2': {'Max': ''},
    'Gemini 4 Neon': {'xHigh': 'High'},
    'Gemini 4 Hydrogen': {'xHigh': 'High'},
    'Claude Opus 4.5': {'High, 32K, 20251101': 'High, 32K', '20251101': ''},
    'Claude Sonnet 4.5': {'High, 32K': 'High, 32K'},
    'DeepSeek-V4-Flash': {'High': 'High reasoning effort'},
    'MiMo-V2-Flash': {'Non-Thinking': 'Non-think'},
}


def parse(block):
    rows = []
    for line in block.strip().splitlines():
        if not line.strip():
            continue
        rank, model, mode, value = line.strip().split('|')
        rows.append((rank, MODEL_ALIASES.get(model, model), None if mode == '-' else mode, value))
    return rows


def choose(rows, model, mode):
    if mode:
        wanted = MODE_ALIASES.get(model, {}).get(mode, mode)
        matches = [r for r in rows if (r.get('mode') or '') == wanted]
        if matches:
            return matches[0]
        blank = [r for r in rows if (r.get('mode') or '') == '']
        if blank:
            return blank[0]
        if len(rows) == 1:
            return rows[0]
        return None
    for wanted in MODE_PREF.get(model, []):
        matches = [r for r in rows if (r.get('mode') or '') == wanted]
        if matches:
            return matches[0]
    return max(rows, key=lambda r: len(r.get('scores') or {}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    data = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    original_row_count = len(data['rows'])
    by_model = {}
    for row in data['rows']:
        by_model.setdefault(row['model'], []).append(row)

    parsed = {'agent_arena': parse(AGENT_DATA), 'web_dev_arena': parse(WEB_DATA)}
    assert [int(r[0]) for r in parsed['agent_arena']] == list(range(1, 80))
    assert [int(r[0]) for r in parsed['web_dev_arena']] == list(range(1, 172))

    removed = {}
    for bench in parsed:
        removed[bench] = 0
        for row in data['rows']:
            entries = row.get('scores', {}).pop(bench, [])
            removed[bench] += len(entries)

    assignments = {}
    skipped_models = set()
    skipped_modes = set()
    for bench, rows in parsed.items():
        for rank, model, mode, value in rows:
            pool = by_model.get(model)
            if not pool:
                skipped_models.add(model)
                continue
            row = choose(pool, model, mode)
            if row is None:
                skipped_modes.add(f'{model}~{mode}')
                continue
            assignments.setdefault((id(row), bench), {'row': row, 'values': []})['values'].append(int(value))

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
            expected = assignments.get((id(row), bench))
            actual = row.get('scores', {}).get(bench, [])
            if expected:
                assert len(actual) == 1 and actual[0]['value'] == str(max(expected['values']))
            else:
                assert not actual
                label = SOURCES[bench][0]
                row['sources'] = [s for s in row.get('sources', []) if s.get('label') != label]

    assert len(data['rows']) == original_row_count
    print('removed:', removed)
    print('added:', {key: sum(1 for (row_id, b) in assignments if b == key) for key in parsed})
    print('skipped unknown models:', sorted(skipped_models))
    print('skipped unavailable modes:', sorted(skipped_modes))
    print('row count unchanged:', original_row_count)
    if not args.dry_run:
        YML_PATH.write_text(yaml.dump(data, default_flow_style=False, allow_unicode=True,
                                      sort_keys=False, width=1000), encoding='utf-8')
        print('updated:', YML_PATH)
    else:
        print('dry run; no file written')


if __name__ == '__main__':
    main()
