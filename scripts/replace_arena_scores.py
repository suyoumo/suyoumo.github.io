#!/usr/bin/env python3
"""Replace all three Arena leaderboards from the latest captures, without adding models."""
import argparse
from pathlib import Path

import yaml

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'
SOURCES = {
    'agent_arena': ('AgentArena', 'https://agent-arena.com'),
    'text_arena': ('TextArena', 'https://text-arena.com'),
    'web_dev_arena': ('WebDevArena', 'https://artificialanalysis.ai'),
}

AGENT_DATA = '''
1|Claude Fable 5.2~Max:1432
2|Claude Opus 5.5~Max:1359
3|Gemini 4 Neon~xHigh:1315
4|Gemini 4 Carbon~High:1307
5|Claude Sonnet 5.5~Max:1289
6|Claude Opus 5.5~High:1280
7|GPT-6 Astra~Max:1277
8|Claude Fable 5.1~Max:1273
9|Gemini 4 Hydrogen~xHigh:1264
10|GPT-6.1 Sol~Max:1238
11|GPT-6.1 Terra~Max:1231
12|Gemini 4 Argon~High:1231
13|GPT-6.2 Astra~Max:1228
14|MiniMax-M4:1227
15|GPT-6.2 Sol~Max:1209
16|GPT-6.1 Sol~Medium:1203
17|Muse Wonder Full~Max:1201
18|Claude Sonnet 5.5~High:1185
19|GPT-6 Sol~Max:1180
20|Claude Opus 5~Max:1179
21|Claude Fable 5~High:1179
22|Qwen4-Max~xHigh:1174
23|Hy4:1168
24|GPT-6.1 Terra~Medium:1151
25|Kimi K3.1 Pro~Max:1149
26|GPT-5.6 Sol~xHigh:1143
27|Muse Ember 1.1~Max:1125
28|GLM-5.4~Max:1123
29|Gemini 3.8 Flash~High:1122
30|Grok 4.7~xHigh:1115
31|Muse Spark 1.3~Max:1112
32|Claude Sonnet 5~High:1111
33|Inkling 2 Small:1103
34|Claude Haiku 5.5~High:1103
35|Muse Wonder~Max:1102
36|MiMo-V2.6-Pro:1102
37|DeepSeek-V4.1-Flash-1017~Max:1101
38|Grok 4.6~xHigh:1101
39|GPT-6 Luna~Max:1100
40|Muse Ember~Max:1098
41|Kimi K3~Max:1097
42|GLM-5.3~Max:1094
43|Qwen3.8-Max:1091
44|Qwen4-35B-A3B:1086
45|GLM-5.2~Max:1085
46|MiMo-V2.6-Flash:1080
47|DeepSeek-V4-Pro-0813~High:1075
48|Amazon Ergo:1069
49|GPT-5.6 Terra~xHigh:1064
50|GPT-6 Luna~Medium:1060
51|Gemini 3.7 Flash~High:1060
52|GPT-5.6 Luna~xHigh:1050
53|MiniMax-M3.1-Flash:1050
54|GLM-5.3-Flash:1045
55|Step 5 Preview:1043
56|Gemini 3.1 Pro Preview:1039
57|Qwen3.8-Flash-Next:1038
58|Qwen3.8-27B:1031
59|GPT-6 Luna~Low:1014
60|Mistral Large 4:1012
61|Inkling 2 Mini:1012
62|Hunyuan 3:1006
63|Qwen3.7-Max:997
64|Qwen3.7-Plus:992
65|Beam:985
66|Muse Spark 1.2~xHigh:982
67|Muse Spark 1.1:980
68|MiniMax-M3:970
69|MiMo-V2.5-Pro:967
70|Mistral Medium 3.5:946
71|Spark-X2.6:945
72|NVIDIA-Nemotron-3.5-Super-VL-120B-A12B:896
73|Inkling-Small:875
74|Inkling:872
75|Nemotron-3-Ultra:866
76|Solar Pro 4:830
'''

TEXT_DATA = '''
1|Gemini 4 Carbon~High:1527
2|Gemini 4 Argon~High:1520
3|Gemini 4 Neon~xHigh:1512
4|Muse Wonder~Max:1512
5|Claude Opus 5.5~High:1507
6|Claude Fable 5~High:1504
7|Claude Opus 4.6~High:1503
8|Claude Fable 5.2~Max:1502
9|Claude Fable 5.1~Max:1502
10|Claude Opus 4.7~High:1501
11|Gemini 3.8 Flash~High:1498
12|Muse Spark 1.3~Max:1498
13|Claude Opus 4.6:1496
14|Claude Opus 4.7:1494
15|Muse Spark 1.2~xHigh:1493
16|Muse Spark 1.1:1491
17|Gemini 4 Hydrogen~xHigh:1490
18|Gemini 3.7 Flash~High:1490
19|Claude Opus 5~High:1490
20|Muse Spark:1489
21|Claude Opus 5~Max:1489
22|Kimi K3~Max:1488
23|Gemini 3.1 Pro Preview:1487
24|Gemini 3 Pro:1486
25|GPT-5.6 Sol~xHigh:1485
26|Qwen3.8-Max:1484
27|Kimi K3.1 Pro~Max:1483
28|Gemini 3.6 Flash~High:1482
29|GPT-6.1 Sol~Max:1482
30|Claude Opus 4.8~High:1482
31|MiMo-V2.6-Pro:1481
32|GPT-5.5~High:1481
33|GLM-5.3~Max:1481
34|Gemini 3.5 Flash~High:1478
35|GPT-5.5:1476
36|Gemini 3.5 Flash~Medium:1476
37|GLM-5.3-Flash:1476
38|GPT-6 Astra~Max:1475
39|GPT-5.2 Chat:1475
40|GLM-5.2~Max:1475
41|GPT-5.4~High:1475
42|Grok 4.20 Beta 1:1475
43|Claude Opus 4.8:1474
44|GPT-6.1 Terra~Max:1474
45|Qwen3.7-Max-Preview:1474
46|Claude Opus 4.5~High:1473
47|GPT-5.5 Instant:1473
48|Claude Sonnet 5.5~xHigh:1473
49|Gemini 3 Flash:1473
50|Grok 4.20 Beta (reasoning, 0309):1472
51|Claude Sonnet 4.6:1472
52|Grok 4.20 Multi-Agent Beta (0309):1471
53|Muse Ember~Max:1471
54|Claude Opus 4.5:1469
55|GPT-5.6 Terra~xHigh:1468
56|ERNIE 5.1:1467
57|GPT-6.2 Astra~Max:1467
58|MiMo-V2.5-Pro:1466
59|Grok 4.5:1466
60|Grok 4.1~Thinking:1465
61|Qwen3.5-Max-Preview:1465
62|GPT-5.4:1465
63|GLM-5.1:1465
64|GPT-6.2 Sol~Max:1464
65|DeepSeek-V4-Pro-0813~High:1464
66|Kimi K2.6:1461
67|Claude Sonnet 5~High:1461
68|Qwen3.6-Max-Preview:1460
69|Grok 4.1:1459
70|Gemini 3 Flash~Minimal:1458
71|DeepSeek-V4-Pro:1458
72|GPT-6 Sol~Max:1458
73|GLM-5:1457
74|Grok 4.6 High:1457
75|Dola Seed 2.0 Pro:1457
76|Claude Sonnet 4.5~High:1456
77|Hunyuan 3:1455
78|Qwen3.7-Plus:1455
79|GPT-5.1~High:1455
80|Gemini 3.5 Flash-Lite:1455
81|Claude Sonnet 4.5:1455
82|DeepSeek-V4-Pro-Preview~High:1455
83|GPT-5.6 Luna~xHigh:1453
84|Gemma 4 31B:1452
85|GPT-5.3 Chat:1450
86|Claude Opus 4.1~Thinking:1450
87|Kimi K2.5~Thinking:1450
'''
TEXT_DATA += '''
88|Step 5 Preview:1449
89|ERNIE-5.0-Preview:1449
90|MiMo-V2.6-Flash:1448
91|MiMo-V2-Pro:1448
92|Claude Opus 4.1:1448
93|GPT-5.4 mini~High:1447
94|ERNIE 5.0 (0110):1446
95|Gemini 2.5 Pro:1445
96|GPT-4.5 Preview:1445
97|Grok 4.7~xHigh:1444
98|Inkling:1443
99|GPT-6 Luna~Max:1443
100|Qwen3.6-Plus:1443
101|ChatGPT-4o Latest:1443
102|Grok 4.3:1442
103|Qwen3.5-397B-A17B:1441
104|GLM-4.7:1441
105|DeepSeek-V4-Flash-Preview~High:1439
106|GPT-5.1:1439
107|Gemma 4 26B A4B:1438
108|GPT-5.2~High:1437
109|LongCat-Flash-Chat-Exp-2602:1436
110|DeepSeek-V4-Flash:1436
111|GPT-5.2:1435
112|Qwen3.8-27B:1435
113|GPT-5~High:1435
114|Qwen3-Max-Preview:1434
115|MiniMax-M3:1434
116|MiMo-V2.5:1434
117|Beam:1434
118|Gemini 3.1 Flash-Lite Preview:1433
119|o3:1432
120|Grok 4.1 Fast (reasoning):1431
121|Kimi K2.5~Instant:1431
122|MiMo-V2-Omni:1430
123|Kimi K2 Thinking Turbo:1430
124|NVIDIA-Nemotron-3-Ultra-550B-A55B:1427
125|amazon-nova-experimental-chat (26-02-10):1427
126|GPT-5 Chat:1427
127|Mistral Medium 3.5:1426
128|Claude Opus 4~Thinking:1426
129|DeepSeek-V3.2-Exp~Thinking:1425
130|Muse Glimmer:1425
131|DeepSeek-V3.2:1425
132|GLM-4.6:1424
133|Mistral Large 4:1424
134|Qwen3-Max:1423
135|DeepSeek-V3.2~Thinking:1423
136|Qwen3-235B-A22B-Instruct:1422
137|DeepSeek-V3.2-Exp:1422
138|DeepSeek-R1-0528:1421
139|Claude Haiku 5.5~High:1421
140|Kimi K2 Preview-0905:1419
141|Grok 4 Fast~Non-Reasoning:1418
142|Kimi K2 Preview-0711:1418
143|ERNIE-5.0-Preview-1022:1418
144|DeepSeek-V3.1:1417
145|Qwen3.5-122B-A10B:1417
146|DeepSeek-V3.1-Terminus~Thinking:1416
147|DeepSeek-V3.1~Thinking:1416
148|DeepSeek-V3.1-Terminus:1415
149|NVIDIA-Nemotron-3.5-Super-VL-120B-A12B:1415
150|MiniMax-M2.7:1415
151|Mistral Large 3:1415
152|GPT-4.1:1415
153|Claude Opus 4:1414
154|Claude Haiku 4.5:1414
155|Qwen3-VL-235B-A22B-Instruct:1413
156|Inkling 2 Small:1412
157|amazon-nova-experimental-chat (26-01-10):1412
158|Grok 3 Preview:1411
159|GLM-4.5:1411
160|Grok 4:1411
161|Gemini 2.5 Flash:1409
162|Hunyuan 3 Preview:1409
163|Qwen3.5-27B:1409
164|Mistral Medium 3.1:1408
165|Grok 4 Fast (reasoning):1405
166|Inkling-Small:1405
167|Gemini 2.5 Flash Preview:1403
168|o1:1402
169|Claude Sonnet 4~Thinking:1402
170|Qwen3-235B-A22B~Non-Thinking:1402
171|GPT-5.4 nano~High:1401
172|LongCat-Flash-Chat:1400
173|Qwen3-235B-A22B-Thinking:1400
174|Qwen3-Next-80B-A3B-Instruct:1399
175|DeepSeek-R1:1398
176|Qwen3.5-Flash:1396
177|DeepSeek-V3-0324:1395
178|Qwen3-VL-235B-A22B-Thinking:1395
179|Hunyuan Vision 1.5 Thinking:1394
180|Qwen3.5-35B-A3B:1394
181|Step 3.5 Flash:1393
182|amazon-nova-experimental-chat (12-10):1393
183|MiMo-V2-Flash~Non-Thinking:1392
184|MiniMax-M2.5:1391
185|o4-mini:1391
186|Claude Sonnet 4:1391
187|GPT-5 mini~High:1390
188|o1-preview:1389
189|Claude 3.7 Sonnet~Thinking:1388
190|Solar Pro 4:1388
191|Qwen3-Coder-480B-A35B-Instruct:1387
192|Hunyuan T1:1387
193|Mistral Medium 3:1387
194|MiMo-V2-Flash~Thinking:1386
195|MiniMax-M2.1 Preview:1384
196|Hunyuan TurboS:1383
197|GPT-4.1 mini:1383
198|Qwen3-30B-A3B-Instruct:1382
199|Gemini 2.5 Flash-Lite Preview~Non-Thinking:1379
200|Trinity Large Preview:1379
201|GLM-4.6V:1378
202|Gemini 2.5 Flash-Lite Preview~Thinking:1375
203|Qwen3-235B-A22B:1375
204|Claude 3.5 Sonnet:1374
205|Qwen2.5-Max:1374
206|GLM-4.5-Air:1373
207|Claude 3.7 Sonnet:1372
208|Qwen3-Next-80B-A3B-Thinking:1370
209|Trinity Large Thinking:1367
210|Inkling 2 Mini:1367
211|Gemma 3 27B IT:1365
212|GLM-4.7-Flash:1365
213|Grok 3 Mini~High:1364
214|MiniMax-M1:1364
215|o3-mini~High:1364
216|amazon-nova-experimental-chat (11-10):1363
217|Gemini 2.0 Flash:1360
218|NVIDIA-Nemotron-3-Super-120B-A12B:1360
219|DeepSeek-V3:1358
220|Grok 3 Mini Beta:1358
221|Mistral Small 3.2:1356
222|INTELLECT-3:1356
223|Gemini 2.0 Flash-Lite Preview:1354
224|Command A:1354
225|GLM-4.5V:1352
226|NVIDIA-Nemotron-3.5-Lightning-30B-A3B:1352
227|gpt-oss-120b:1352
228|Gemini 1.5 Pro:1351
229|Step-3:1349
230|Hunyuan TurboS-20250226:1349
231|o3-mini:1348
232|amazon-nova-experimental-chat (10-20):1348
233|Llama 3.1 Nemotron Ultra 253B v1:1348
234|Qwen3-32B:1347
235|amazon-nova-experimental-chat (10-09):1346
236|GPT-4o:1346
237|Qwen-Plus:1346
238|MiniMax-M2:1344
239|Claude 3.5 Sonnet-20240620:1343
240|Ling-Flash-2.0:1343
241|Llama 3.3 Nemotron Super 49B v1.5:1343
242|Mercury 2:1343
243|GLM-4-Plus:1343
244|Gemma 3 12B IT:1342
245|Hunyuan Turbo:1341
246|Granite 4.2 30B:1339
247|GPT-5 nano~High:1338
248|o1-mini:1337
249|Gemini Advanced:1336
250|Grok 2:1336
251|GPT-4o-2024-08-06:1336
252|Llama 3.1 405B Instruct:1336
253|QwQ-32B:1335
254|Amazon Nova 2 Lite:1335
'''
WEB_DATA = '''
1|Claude Fable 5.2~xHigh:1817
2|Claude Opus 5.5~Max:1817
3|Claude Sonnet 5.5~xHigh:1772
4|GPT-6.2 Astra~Max:1769
5|GPT-6 Astra~Max:1764
6|Gemini 4 Neon~xHigh:1759
7|Gemini 4 Carbon~High:1758
8|GPT-6.2 Sol~Max:1753
9|GPT-6.1 Sol~Max:1747
10|Qwen4-Max~xHigh:1744
11|Claude Fable 5.1~Max:1741
auto1|MiniMax-M4:1731
auto2|MAI-Code-2.1:1726
12|Muse Wonder Full~Max:1723
13|Claude Sonnet 5.5~High:1714
14|Gemini 4 Hydrogen~xHigh:1700
15|Claude Opus 5~Max:1692
16|GPT-6.1 Terra~Max:1690
17|GLM-5.4~Max:1688
18|Gemini 4 Argon~High:1682
19|Kimi K3.1 Pro~Max:1680
20|GPT-6 Sol~Max:1674
21|Qwen3.8-Max:1671
22|Qwen3.8-Max-0902:1669
23|Kimi K3~Max:1660
24|DeepSeek-V4.1-Flash-1017~Max:1659
25|Claude Opus 5~High:1656
26|Hy4:1655
27|Muse Spark 1.3~Max:1651
28|Muse Wonder~Max:1644
29|Muse Ember 1.1~Max:1642
30|Grok 4.7~xHigh:1640
31|Inkling 2 Small:1640
32|MiMo-V2.6-Flash:1636
33|Hunyuan 4 Preview:1632
34|MiMo-V2.6-Pro:1625
35|Claude Fable 5~High:1625
36|Qwen3.8-Flash-Next:1625
37|GLM-5.3~Max:1622
38|Muse Spark 1.3~xHigh:1619
39|Grok 4.6 High:1618
40|Amazon Ergo:1617
41|GPT-5.6 Sol~xHigh:1616
42|ERNIE 5.5 Flash Preview:1613
43|GLM-5.3-Flash:1612
44|GLM-5.2~Max:1608
45|U2 Flash:1606
46|Claude Haiku 5.5~High:1593
47|Qwen3.8-27B:1590
48|Gemini 3.7 Flash~High:1589
49|Gemini 3.8 Flash~High:1584
50|MiniMax-M3.1-Flash:1584
51|Muse Ember~Max:1583
52|DeepSeek-V4-Flash~High:1582
53|DeepSeek-V4-Pro-0813~High:1582
54|GPT-6 Luna~Max:1578
55|Step 5 Preview~High:1574
56|Mistral Large 4:1569
57|Qwen4-35B-A3B:1563
58|Inkling 2 Mini:1559
59|Claude Opus 4.7~High:1557
60|Claude Opus 4.7:1556
61|Claude Opus 4.8~High:1555
62|Grok 4.5:1552
63|Claude Opus 4.6~High:1547
64|Muse Spark 1.1:1542
65|Claude Sonnet 5~High:1540
66|Gemini 3.6 Flash~High:1538
67|Claude Opus 4.6:1537
68|Claude Opus 4.8:1536
69|Muse Spark 1.2~xHigh:1533
70|Muse Spark Open~Max:1524
71|Claude Sonnet 4.6:1522
72|GPT-5.6 Terra~xHigh:1521
73|GPT-5.6 Luna~xHigh:1520
74|Seed2.1 Pro Preview:1517
75|Qwen3.7-Max:1516
76|GPT-5.5~xHigh:1512
77|Kimi K2.6:1509
78|GLM-5.1:1508
79|Hunyuan 3:1508
80|Gemini 3.5 Flash:1506
81|Gemini 3.5 Flash~High:1500
82|Claude Opus 4.5~High:1494
83|Gemini 3.5 Flash~Medium:1491
84|Spark-X2.6:1487
85|GPT-5.5~High:1487
86|MiniMax-M3:1484
87|Qwen3.6-Max-Preview:1482
88|MiMo-V2.5-Pro:1479
89|Kimi K2.7 Code:1475
90|Claude Opus 4.5:1469
91|DeepSeek-V4-Pro-Preview~High:1464
92|Qwen3.6-Plus:1462
93|GPT-5.4~High:1462
94|GPT-5.5:1456
95|DeepSeek-V4-Pro:1449
96|Gemini 3.1 Pro Preview:1447
97|GPT-5.4~Medium:1442
98|Gemini 3 Pro:1441
99|Gemini 3 Flash:1440
100|MiMo-V2.5:1438
101|Beam:1437
102|Kimi K2.5~Thinking:1437
103|GLM-4.7:1436
104|GLM-5:1435
105|MiMo-V2-Pro:1435
106|Gemini 3.5 Flash-Lite:1434
107|DeepSeek-V4-Flash-Preview~High:1431
108|GPT-5.2:1419
109|GPT-5~Medium:1418
110|Inkling:1414
111|Inkling-Small:1408
112|GPT-5.3-Codex:1407
113|Kimi K2.5~Instant:1405
114|NVIDIA-Nemotron-3.5-Super-VL-120B-A12B:1403
115|Qwen3.5-397B-A17B:1400
116|GPT-5.4:1399
117|MiniMax-M2.7:1398
118|GPT-5.4 mini~High:1398
119|GPT-5.1~Medium:1397
120|Claude Sonnet 4.5~High:1394
121|Claude Opus 4.1:1391
122|MiniMax-M2.5:1386
123|Claude Sonnet 4.5:1385
124|Gemini 3 Flash~Minimal:1385
125|MiniMax-M2.1 Preview:1384
126|Grok 4.20 Beta (reasoning, 0309):1377
127|Gemma 4 31B:1371
128|GPT-5.3-Codex:1371
129|Solar Pro 4:1369
130|DeepSeek-V3.2~Thinking:1362
131|Qwen3.5-122B-A10B:1361
132|Hunyuan 3 Preview:1359
133|Gemma 4 26B A4B:1359
134|Grok 4.3:1358
135|Qwen3.5-27B:1358
136|Muse Glimmer:1352
137|Laguna M.1:1351
138|GPT-5.1:1342
139|GLM-4.6:1342
140|GPT-5.2-Codex:1339
141|GPT-5.1-Codex:1338
142|MiMo-V2-Flash~Non-Thinking:1332
143|Claude Haiku 4.5:1330
144|DeepSeek-V3.2:1326
145|Kimi K2 Thinking Turbo:1322
146|Laguna XS.2:1303
147|MiniMax-M2:1299
148|MiMo-V2-Flash~Thinking:1291
149|Qwen3-Coder-480B-A35B-Instruct:1275
150|DeepSeek-V3.2-Exp:1272
151|Mistral Medium 3.5:1263
152|KAT-Coder-Pro V1:1257
153|Gemini 3.1 Flash-Lite Preview:1256
154|Qwen3.5-35B-A3B:1253
155|GPT-5.1-Codex-Mini:1244
156|Qwen3.5-Flash:1243
157|Grok 4.1 Fast (reasoning):1242
158|Trinity Large Thinking:1237
159|Mistral Large 3:1233
160|Gemini 2.5 Pro:1227
161|Grok 4.1~Thinking:1216
162|Devstral 2:1195
163|Granite 4.1 8B:1193
164|Mercury 2:1170
165|Grok Code Fast 1:1166
166|Grok 4 Fast (reasoning):1159
167|Devstral Medium:1074
'''

from add_muse11_ergo_scores import MODE_PREF

ALIASES = {
    'Gemini 3.1 Pro Preview': 'Gemini 3.1 Pro',
    'Seed2.1 Pro Preview': 'Seed 2.1 Pro Preview',
    'Dola Seed 2.0 Pro': 'Seed2.0 Pro',
    'Gemma 4 31B': 'Gemma 4 31B IT',
    'ERNIE-5.0-Preview': 'ERNIE-5.0-Preview (1203)',
    'GPT-5.2 Chat': 'GPT-5.2 Chat (20260210)',
    'GPT-5.4 mini': 'GPT-5.4-mini',
    'GPT-4.5 Preview': 'GPT-4.5 Preview (2025-02-27)',
    'ChatGPT-4o Latest': 'ChatGPT-4o Latest (20250326)',
    'LongCat-Flash-Chat-Exp-2602': 'LongCat-Flash-Chat Exp (2602)',
    'Claude Haiku 4.5': 'Claude Haiku 4.5 (20251001)',
    'Devstral Medium': 'Devstral Medium (2507)',
    'MiniMax-M2.1 Preview': 'MiniMax-M2.1',
    'Qwen3.5-122B-A10B': 'Qwen3.5 122B A10B',
    'Qwen3.5-27B': 'Qwen3.5 27B',
    'Qwen3.5-35B-A3B': 'Qwen3.5 35B A3B',
    'NVIDIA-Nemotron-3-Super-120B-A12B': 'Nemotron-3-Super-120B-A12B',
    'DeepSeek-V3.1': 'DeepSeek V3.1',
    'o3': 'o3 (2025-04-16)',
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
    'GLM-5.4': {'Max': ''},
    'GLM-5.3': {'Max': ''},
    'GLM-5.2': {'Max': ''},
    'Claude Opus 4.5': {'High': 'High, 32K'},
    'Claude Sonnet 4.5': {'High': 'High, 32K'},
    'DeepSeek-V4-Flash': {'High': 'High reasoning effort'},
    'MiMo-V2-Flash': {'Non-Thinking': 'Non-think'},
}

DATASETS = {
    'agent_arena': AGENT_DATA,
    'text_arena': TEXT_DATA,
    'web_dev_arena': WEB_DATA,
}


def parse(block):
    rows = []
    for line in block.strip().splitlines():
        if not line.strip():
            continue
        rank, rest = line.strip().split('|', 1)
        head, value = rest.rsplit(':', 1)
        model, _, mode = head.partition('~')
        rows.append((rank, model, mode or None, value))
    return rows


def choose(rows, model, mode):
    if mode:
        wanted = MODE_ALIASES.get(model, {}).get(mode, mode)
        matches = [r for r in rows if (r.get('mode') or '') == wanted]
        if matches:
            return matches[0]
        blank = [r for r in rows if (r.get('mode') or '') == '']
        return blank[0] if blank else None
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

    parsed = {key: parse(block) for key, block in DATASETS.items()}
    assert len(parsed['agent_arena']) == 76
    assert len(parsed['text_arena']) == 254
    assert len(parsed['web_dev_arena']) == 169
    assert {int(r[0]) for r in parsed['agent_arena']} == set(range(1, 77))
    assert {int(r[0]) for r in parsed['text_arena']} == set(range(1, 255))
    assert {int(r[0]) for r in parsed['web_dev_arena'] if r[0].isdigit()} == set(range(1, 168))
    assert {r[0] for r in parsed['web_dev_arena'] if not r[0].isdigit()} == {'auto1', 'auto2'}

    removed = {}
    for key in (*DATASETS, 'agent_arena_index'):
        removed[key] = 0
        for row in data['rows']:
            entries = row.get('scores', {}).pop(key, [])
            removed[key] += len(entries)
    for category in data['categories']:
        category['columns'] = [c for c in category['columns'] if c['key'] != 'agent_arena_index']
    for collection in data['collections'].values():
        collection['keys'] = [k for k in collection.get('keys', []) if k != 'agent_arena_index']

    assignments = {}
    skipped_models = set()
    skipped_modes = set()
    for bench, rows in parsed.items():
        source_label, source_url = SOURCES[bench]
        for rank, model, mode, value in rows:
            model = ALIASES.get(model, model)
            pool = by_model.get(model)
            if not pool:
                skipped_models.add(model)
                continue
            row = choose(pool, model, mode)
            if row is None:
                skipped_modes.add(f'{model}~{mode}')
                continue
            entry = {'value': value, 'source_label': source_label, 'source_url': source_url}
            assignments.setdefault((id(row), bench), (row, []))[1].append(entry)

    for (row_id, bench), (row, entries) in assignments.items():
        row.setdefault('scores', {})[bench] = entries
        source_label, source_url = SOURCES[bench]
        sources = row.setdefault('sources', [])
        if not any(s.get('label') == source_label and s.get('url') == source_url for s in sources):
            sources.append({'label': source_label, 'url': source_url})

    for row in data['rows']:
        for bench in (*DATASETS, 'agent_arena_index'):
            expected = assignments.get((id(row), bench), (None, []))[1]
            actual = row.get('scores', {}).get(bench, [])
            assert actual == expected, (row['model'], row.get('mode'), bench, actual, expected)
            if not expected:
                assert bench not in row.get('scores', {})
    assert len(data['rows']) == original_row_count
    assert all('agent_arena_index' not in row.get('scores', {}) for row in data['rows'])
    assert all(c['key'] != 'agent_arena_index'
               for category in data['categories'] for c in category['columns'])

    print('removed:', removed)
    print('added:', {key: sum(len(entries) for (row_id, b), (row, entries) in assignments.items() if b == key)
                     for key in DATASETS})
    print('assigned model rows:', len({row_id for row_id, bench in assignments}))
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
