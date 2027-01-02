#!/usr/bin/env python3
"""Official Grok 5 comparison table scores from report/grok5/official/ (1.png, 2.png)."""

TOP_SOURCE = {
    'id': 'grok5',
    'label': 'Grok 5 report',
    'short_label': 'Grok 5',
    'url': 'https://x.ai/news/grok-5',
}

OFFICIAL_SOURCE = ('Grok 5 report', 'https://x.ai/news/grok-5')

# Columns in the official table header (model name, effort shown beneath):
#   Grok 5 Beta (max) | Grok 4.7 (xhigh) | Claude Opus 5.6 (max)
#   Claude Opus 5.5 (max) | GPT-6.3 Astra (max) | Gemini 4 Neon (xhigh)
OFFICIAL_COLS = [
    ('Grok 5', 'Max'),
    ('Grok 4.7', 'xHigh'),
    ('Claude Opus 5.6', ''),
    ('Claude Opus 5.5', 'Max with fallback'),
    ('GPT-6.3 Astra', 'Max'),
    ('Gemini 4 Neon', 'High'),
]

NEW_CATEGORIES = {
    'gdpx_v1_0': ('General Agent', 'GDPx 1.0'),
    'codebench_4_1': ('Coding Agent', 'CodeBench 4.1'),
    'teslabench': ('Coding Agent', 'TeslaBench'),
    'frontierrsi_v1_2': ('General Agent', 'FrontierRSI v1.2 (max 150)'),
    'dayjob_finance': ('General Agent', 'DAYJOB: Finance'),
    'latchbio_suite': ('General Agent', 'LatchBio Suite'),
    'benchbench_protocols': ('General Agent', 'BenchBench-Protocols'),
    'deepcve': ('General Agent', 'DeepCVE'),
}

OFFICIAL_ROWS = [
    ('aa_intelligence_index_v5_1', ['60', '34', '65', '55', '61', '59']),  # AA Intelligence Index v5.1.1
    ('gdpx_v1_0', ['30', '4', '34', '12', '29', '10']),  # GDPx 1.0
    ('codebench_4_1', ['67.5', '48.6', '63.9', '58.1', '67.7', '65.4']),  # CodeBench 4.1
    ('teslabench', ['85.3', '68.9', '82.7', '79.5', '82.0', '81.0']),  # TeslaBench
    ('swe_marathon', ['85.0', None, None, '72.5', '81.7', '58.3']),  # SWE-Marathon v1.2
    ('terminal_bench_4_1_cheating_adjusted', ['67.7', '25.3', '73.7', '59.1', '66.2', '65.2']),  # Terminal-Bench 4.1
    ('frontierswe_v2', ['71.9', '29.5', None, '62.3', None, '62.4']),  # FrontierSWE V2
    ('frontierrsi_v1_2', ['83.44', '27.52', '63.45', '51.90', '80.41', '53.76']),  # FrontierRSI v1.2 (max 150)
    ('apex_agents', ['84.0', '70.0', None, '73.5', '79.9', '82.9']),  # APEX-Agents
    ('officeqa_pro_v2', ['78.9', '51.1', '68.9', None, '74.4', '78.9']),  # OfficeQA Pro V2
    ('aa_briefcase', ['1822', '1628', '1756', '1786', '1747', '1691']),  # AA-Briefcase v1.1 (Elo)
    ('dayjob_finance', ['51.7', '26.5', '51.2', '42.5', '48.3', '50.5']),  # DAYJOB: Finance
    ('julius_deepfinance', ['63.1', '34.1', '77.6', '54.8', '64.7', None]),  # DeepFinance
    ('harvey_lab_2_0', ['2186', '1590', '2219', '2031', '1996', '1719']),  # Harvey LAB 2.0 (Elo)
    ('latchbio_suite', ['45.1', '34.3', '37.7', None, '41.2', '43.3']),  # LatchBio Suite
    ('benchbench_protocols', ['64.3', '53.5', None, '60.5', None, '64.8']),  # BenchBench-Protocols
    ('terminal_bench_science_0_1', ['78.6', '13.3', '80.0', '59.0', '82.9', '71.9']),  # Terminal-Bench-Science
    ('hle_diamond', ['60.2', '23.2', '75.9', '67.9', '73.9', '71.3']),  # HLE-Diamond
    ('deepcve', ['58.1', '44.6', None, '45.8', None, '50.5']),  # DeepCVE
]
