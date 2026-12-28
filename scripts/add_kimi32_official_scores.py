#!/usr/bin/env python3
"""Add official table scores for Kimi K3.2 Flash, Ling 3.3 Flash, and Claude 5.6."""
from pathlib import Path

import yaml

YML_PATH = Path(__file__).resolve().parents[1] / '_data/llm_leaderboard.yml'

NEW_CATEGORIES = {
    'physical_engineering_last_exam': ('Coding Agent', "Physical-Engineering's Last Exam"),
    'kimi_coding_bench_3_3b': ('Coding Agent', 'Kimi Coding Bench 3.3b (Internal)'),
    'kimi_swe_index': ('Coding Agent', 'Kimi SWE-Index (Internal)'),
    'kimi_science_index': ('Coding Agent', 'Kimi Science-Index (Internal)'),
    'apex_agents_pro': ('General Agent', 'APEX-Agents Pro (Public Tasks)'),
    'automation_bench_aa_v1_5': ('General Agent', 'AutomationBench-AA v1.5'),
    'gdp_pdf_v1_1': ('Multimodal', 'GDP.pdf v1.1 (AA %)'),
    'owe_bench_cpu_only': ('General Agent', 'OWE Bench (CPU Only Subset)'),
    'zerobench_main_python_avg_pass5': ('Multimodal', 'ZeroBench_main w/ python (avg@5 / pass@5)'),
    'kimi_expert_bench': ('General Agent', 'Kimi Expert Bench (Internal)'),
    'kimi_finance_excel': ('General Agent', 'Kimi Finance Bench-Excel Modeling (Internal)'),
    'kimi_finance_research': ('General Agent', 'Kimi Finance Bench-Research (Internal)'),
    'aa_omniscience_hallucination_rate': ('Knowledge & Reasoning', 'AA-Omniscience Hallucination Rate (lower is better)'),
    'deepsec_bench': ('Coding Agent', 'DeepsecBench'),
    'cybergym_e2e': ('General Agent', 'CyberGym-E2E'),
    'docops': ('General Agent', 'DocOps'),
    'evolving_research_qup': ('General Agent', 'EvolvingResearch-QUP'),
    'blenderworld': ('Multimodal', 'BlenderWorld'),
    'frontiercode_2_0_main': ('Coding Agent', 'FrontierCode 2.0 Main'),
    'harvey_lab_2_0': ('General Agent', 'Harvey LAB 2.0 (Elo)'),
    'aa_intelligence_index_v5_1': ('General Agent', 'AA Intelligence Index v5.1'),
    'computational_materials_internal': ('Knowledge & Reasoning', 'Computational Materials Science (Internal)'),
    'aa_3d_v2': ('General Agent', 'AA-3D v2 (Elo)'),
    'aa_calendar_bench': ('General Agent', 'AA-CalendarBench'),
    'aa_inbox_bench': ('General Agent', 'AA-InboxBench'),
    'atlas_finance_aa': ('General Agent', 'ATLAS-Finance-AA'),
    'deeprsi_v1_1': ('General Agent', 'DeepRSI v1.1'),
    'tinker_bench_aa': ('Coding Agent', 'TinkerBench-AA'),
    'vials_aa_v2': ('Knowledge & Reasoning', 'VIALS-AA v2'),
}

NEW_MODEL_SPECS = {
    'Kimi K3.2 Flash': {'company': 'Moonshot', 'model': 'Kimi K3.2 Flash', 'mode': '', 'released': '2026-12-22'},
    'Claude Opus 5.6': {'company': 'Anthropic', 'model': 'Claude Opus 5.6', 'mode': '', 'released': '2026-12-21'},
    'Claude Sonnet 5.6': {'company': 'Anthropic', 'model': 'Claude Sonnet 5.6', 'mode': '', 'released': '2026-12-21'},
    'Ling-3.3-flash': {'company': 'InclusionAI', 'model': 'Ling-3.3-flash', 'mode': '', 'released': '2026-12-25'},
    'Gemini Helium': {'company': 'Google', 'model': 'Gemini Helium', 'mode': 'High', 'released': '2026-12-18'},
    'Mistral 5 Flash': {'company': 'Mistral', 'model': 'Mistral 5 Flash', 'mode': '', 'released': '2026-12-17'},
    'Mistral 5 Nano': {'company': 'Mistral', 'model': 'Mistral 5 Nano', 'mode': '', 'released': '2026-12-17'},
    'Muse Glimmer 1.5': {'company': 'Meta', 'model': 'Muse Glimmer 1.5', 'mode': 'xHigh', 'released': '2026-12-18'},
}

KIMI_COLS = [
    ('Kimi K3.2 Flash', ''),
    ('DeepSeek-V4.1-Flash-1214', ''),
    ('MiniMax-M4', ''),
    ('GPT-6.2 Sol', 'Max reasoning effort'),
    ('Claude Opus 5.5', 'Max with fallback'),
]

KIMI_ROWS = [
    ('terminal_bench_4_1_cheating_adjusted', ['60.6', '61.1', '56.6', '61.5', '66.4']),
    ('terminal_bench_science_0_1', ['47.1', '46.5', '42.9', '67.1', '63.3']),
    ('frontierswe_v2', ['46.2', '39.7', '38.8', '48.8', '62.3']),
    ('swe_marathon', ['48.3', '46.7', '44.0', '69.2', '72.5']),
    ('swe_sweep_provider_harness', ['13.8', '13.1', '3.9', '11.6', '10.1']),
    ('program_bench', ['54.5', '52.0', '40.0', '66.0', '65.0']),
    ('physical_engineering_last_exam', ['48.8', '43.7', '40.2', '47.7', '49.3']),
    ('benchcad', ['42.3', '35.6', '32.1', '73.1', '65.3']),
    ('kimi_coding_bench_3_3b', ['74.0', '70.6', '62.6', None, None]),
    ('kimi_swe_index', ['48.0', '45.6', '40.4', '71.5', '68.9']),
    ('rsi_index', ['56.8', '53.5', '43.4', '54.2', '70.1']),
    ('kimi_science_index', ['53.2', '54.0', '24.0', '69.9', '79.7']),
    ('aa_briefcase', ['1747.0', '1634.0', '1625.0', '1607.0', '1789.0']),
    ('apex_agents', ['76.2', '74.0', None, '66.6', '73.5']),
    ('apex_agents_pro', ['42.9', '29.0', None, '47.7', '47.5']),
    ('agents_last_exam', ['42.1', '41.8', '37.7', '41.8', '43.4']),
    ('automation_bench_aa_v1_5', ['76.0', '75.8', '71.4', '68.9', '64.7']),
    ('biomystery_bench', ['80.0', '78.2', '79.3', '82.2', '81.9']),
    ('gdp_pdf_v1_1', ['49.0', '38.8', '35.6', '44.8', '39.4']),
    ('officeqa_pro_v2', ['56.7', '48.0', '50.0', '62.2', '62.2']),
    ('osworld_2_1', ['82.1', '83.3', '80.0', '77.1', '81.8']),
    ('owe_bench_cpu_only', ['21.7', '14.0', '16.4', '59.3', '45.3']),
    ('chartography_tools', ['88.4', '83.6', '77.4', '89.2', '89.0']),
    ('zerobench_main_python_avg_pass5', ['45.6/60.0', '38.0/54.0', '31.6/49.0', '58.2/63.0', '55.8/65.0']),
    ('kimi_expert_bench', ['41.7', '42.2', '33.4', '54.1', None]),
    ('kimi_finance_excel', ['61.0', '54.1', None, '75.0', None]),
    ('kimi_finance_research', ['61.7', '37.0', None, '49.1', None]),
    ('hle_diamond', ['39.0', '33.1', '43.7', '64.0', '67.9']),
    ('gpqa_diamond', ['93.2', '92.2', '91.0', '96.2', '94.1']),
    ('chartography', ['59.6', '24.6', '28.6', '74.6', '64.4']),
    ('zerobench_main_avg5_pass5', ['31.8/40.0', '16.0/26.0', '16.6/28.0', '40.0/50.0', '35.0/43.0']),
    ('mmmu_pro', ['83.9', '82.3', '81.3', '87.6', '87.7']),
    ('perception_bench', ['68.3', '59.3', '59.6', '81.7', '72.1']),
]

LING_COLS = [
    ('Ling-3.3-flash', ''),
    ('MiniMax-M4', ''),
    ('Kimi K3.1 Pro', 'Max thinking effort'),
    ('Qwen4-Max', ''),
    ('DeepSeek-V4.1-Flash-1214', ''),
    ('GLM-5.4', ''),
    ('GPT-6.2 Sol', 'Max reasoning effort'),
    ('Claude Opus 5.5', 'Max with fallback'),
    ('Gemini 4 Neon', 'High'),
]

LING_ROWS = [
    ('terminal_bench_4_1_cheating_adjusted', ['61.1', '58.6', '69.2', '49.5', '55.6', '46.5', '60.1', '59.1', '65.2']),
    ('swe_atlas_qna', ['65.6', '62.9', '56.7', '61.3', '63.4', '56.5', '46.2', '65.9', '67.7']),
    ('deepswe_1_1', ['74.3', '74.0', '75.5', '75.7', '80.5', '63.7', None, '74.2', None]),
    ('frontiercode_2_0', ['23.9', '32.9', '25.5', '26.5', '28.4', '28.2', '44.4', '46.9', '44.4']),
    ('nl2repo', ['56.2', '71.5', '60.2', '65.8', '62.5', '59.1', None, None, None]),
    ('program_bench', ['43.3', '40.0', None, None, '52.0', None, '66.0', '65.0', '42.5']),
    ('swe_marathon', ['36.7', '44.0', '39.2', '33.3', '46.7', '40.0', '69.2', '72.5', '58.3']),
    ('cwe_bench_v2', ['63.0', '59.7', '60.8', '56.3', '68.9', '56.3', '61.7', '58.3', None]),
    ('deepsec_bench', ['35.4', '32.0', '36.7', '23.9', '32.2', '29.9', '51.6', '26.9', None]),
    ('frontierswe_v2', ['33.2', '38.8', '34.4', '26.5', '39.7', '29.6', '48.8', '62.3', '62.4']),
    ('cybergym_e2e', ['82.4', None, '94.7', None, '79.2', '77.1', None, None, None]),
    ('automation_bench_aa_v1_5', ['78.7', '71.4', '73.2', '73.6', '75.8', '57.6', '68.9', '64.7', '89.3']),
    ('skillsbench', ['78.2', '85.1', '80.1', '81.6', '83.1', '79.7', None, None, None]),
    ('toolathlon', ['77.2', '79.0', '78.4', '81.2', '80.6', '69.8', None, '77.8', None]),
    ('docops', ['61.3', '60.6', '55.4', '63.7', '60.3', '61.8', None, None, None]),
    ('browsecomp', ['93.0', '93.7', '92.1', '93.3', '93.3', '91.7', '83.0', '90.8', None]),
    ('draco', ['86.0', '80.7', '78.6', '82.3', '81.0', '80.7', None, '87.4', None]),
    ('officeqa_pro_v2', ['68.2', '61.5', '69.3', '65.2', '69.6', '65.9', '62.2', '62.2', None]),
    ('evolving_research_qup', ['83.5', '79.7', '81.7', '79.5', '80.4', '74.1', None, None, None]),
    ('apex_agents', ['63.3', '67.5', '65.5', '67.4', '74.0', '62.0', '66.6', '73.5', '82.9']),
    ('harvey_lab_aa', ['18.1', '12.1', '23.7', '15.0', '15.8', '10.0', '11.1', '8.9', '18.6']),
    ('terminal_bench_science_0_1', ['39.0', '46.2', '34.3', '23.3', '41.4', '24.8', '67.6', '59.1', '71.9']),
    ('aa_omniscience_accuracy', ['34.0', '41.0', '48.9', '43.7', '38.8', '26.0', '61.6', '65.5', '60.5']),
    ('aa_omniscience_hallucination_rate', ['20.8', '41.6', '37.3', '28.4', '64.2', '11.9', '55.4', '50.3', '14.4']),
    ('mmmu_pro', ['81.6', '81.5', '83.9', '83.4', '82.3', '79.4', '87.6', '87.7', None]),
    ('babyvision_python', ['92.0', '90.7', '95.4', '90.7', '95.4', '85.1', None, '97.7', None]),
    ('zerobench_main_python_pass5', ['58.0', '49.0', '63.0', '50.0', '54.0', '39.0', '63.0', '65.0', None]),
    ('hle_diamond', ['37.1', '43.7', '37.3', '44.9', '33.1', '36.9', '64.0', '67.9', '71.3']),
    ('medxpertqa_mm', ['80.3', '66.2', '77.6', '80.3', '74.3', '67.4', None, '86.0', None]),
    ('chartography_tools', ['76.0', '77.4', '90.2', '75.3', '83.6', '74.3', '87.7', '89.6', None]),
    ('gdp_pdf_v1_1', ['38.0', '35.6', '50.6', '35.0', '38.8', '42.8', '44.8', '39.4', '41.0']),
    ('jobbench', ['65.6', '68.9', '61.2', '68.5', '70.8', '70.3', None, '75.4', None]),
    ('gdpval_aa_v2', ['1708.0', '1746.5', '1856.9', '1815.1', '1764.3', '1709.3', '1551.8', '1866.3', None]),
    ('aa_briefcase', ['1633.0', '1623.2', '1662.5', '1676.2', '1632.1', '1652.4', '1606.6', '1787.4', '1690.7']),
    ('blenderworld', ['67.3', None, '75.5', '63.5', '77.1', '69.7', None, None, None]),
]

# Opus report uses separate column specs per image table.
OPUS_T1_COLS = [
    ('Claude Opus 5.6', ''), ('Claude Sonnet 5.6', ''), ('GPT-6.3 Astra', 'Max'),
    ('Gemini 4 Neon', 'High'), ('Gemini Helium', 'High'),
]
OPUS_T2_COLS = [
    ('Claude Opus 5.6', ''), ('Claude Opus 5.5', 'Max with fallback'),
    ('Claude Fable 5.2', 'xHigh'), ('GPT-6.3 Astra', 'Max'), ('Gemini 4 Neon', 'High'),
]
OPUS_T3_COLS = [
    ('Claude Sonnet 5.6', ''), ('Claude Sonnet 5.5', 'Max with fallback'),
    ('GPT-6.3 Astra', 'Max'), ('GPT-6.2 Sol', 'Max reasoning effort'),
    ('Gemini 4 Neon', 'High'), ('Gemini Helium', 'High'),
]

OPUS_T1_ROWS = [
    ('frontiercode_2_0_main', ['57.6', '52.1', '44.1', '46.2', '37.0']),
    ('terminal_bench_4_1_cheating_adjusted', ['73.0', '67.9', '67.3', '65.2', '60.0']),
    ('terminal_bench_science_0_1', ['79.3', '74.9', '78.9', '70.5', '61.0']),
    ('harvey_lab_2_0', ['2219', '2109', '1996', '1719', None]),
    ('aa_intelligence_index_v5_1', ['65', '59', '61', '59', '55']),
    ('automation_bench_aa_v1_5', ['63.0', '50.0', '45.0', '71.0', '52.0']),
    ('healthbench_pro', ['76.7', '76.1', '72.0', '75.1', None]),
    ('benchcad', ['91.4', '82.0', None, None, None]),
    ('robodojo_sim', ['82.2', '59.6', '75.5', '44.2', None]),
    ('cve_rediscovery', ['91.2', '85.6', None, None, None]),
    ('computational_materials_internal', ['56.6', '45.5', None, None, None]),
]

OPUS_T2_ROWS = [
    ('frontiercode_2_0_main', ['57.6', '47.3', '50.2', '44.1', '46.2']),
    ('terminal_bench_4_1_cheating_adjusted', ['73.0', '69.2', '68.0', '67.3', '65.2']),
    ('terminal_bench_science_0_1', ['79.3', '58.7', '74.6', '78.9', '70.5']),
    ('harvey_lab_2_0', ['2219', '2031', '2132', '1996', '1719']),
    ('aa_intelligence_index_v5_1', ['65', '55', '62', '61', '59']),
    ('automation_bench_aa_v1_5', ['63.0', '27.0', '45.0', '45.0', '71.0']),
    ('healthbench_pro', ['76.7', '71.4', '71.1', '72.0', '75.1']),
    ('benchcad', ['91.4', '65.3', '83.5', None, None]),
    ('robodojo_sim', ['82.2', '39.4', '64.9', '75.5', '44.2']),
    ('cve_rediscovery', ['91.2', '81.2', '91.0', None, None]),
    ('computational_materials_internal', ['56.6', '46.3', '54.1', None, None]),
]

OPUS_T3_ROWS = [
    ('frontiercode_2_0_main', ['52.1', '42.2', '44.1', '43.8', '46.2', '37.0']),
    ('terminal_bench_4_1_cheating_adjusted', ['67.9', '68.8', '67.3', '61.5', '65.2', '60.0']),
    ('terminal_bench_science_0_1', ['74.9', '59.9', '78.9', '68.0', '70.5', '61.0']),
    ('harvey_lab_2_0', ['2109', '2029', '1996', None, '1719', None]),
    ('aa_intelligence_index_v5_1', ['59', '52', '61', '54', '59', '55']),
    ('automation_bench_aa_v1_5', ['50.0', '35.0', '45.0', None, '71.0', '52.0']),
    ('healthbench_pro', ['76.1', '70.8', '72.0', '65.3', '75.1', None]),
    ('benchcad', ['82.0', '60.9', None, '73.1', None, None]),
    ('robodojo_sim', ['59.6', '37.6', '75.5', '53.2', '44.2', None]),
    ('cve_rediscovery', ['85.6', '82.5', None, None, None, None]),
    ('computational_materials_internal', ['45.5', '41.2', None, None, None, None]),
]


def ensure_model_rows(data):
    existing = {(r['model'], r.get('mode') or ''): r for r in data['rows']}
    created = []
    for model, spec in NEW_MODEL_SPECS.items():
        key = (spec['model'], spec['mode'])
        if key not in existing:
            row = dict(spec, sources=[], scores={})
            data['rows'].append(row)
            existing[key] = row
            created.append((model, spec['mode']))
    return created


def ensure_category_columns(data, new_columns):
    col_lookup = {col['key'] for cat in data['categories'] for col in cat['columns']}
    added = []
    for key, (cat_name, label) in new_columns.items():
        if key not in col_lookup:
            target = next(c for c in data['categories'] if c['name'] == cat_name)
            target['columns'].append({'key': key, 'label': label})
            added.append(key)
            col_lookup.add(key)
    # New columns never added to collections (main-table only per skill rule)
    return added


def upsert_score(row, bench, value, source):
    label, url = source
    entry = {'value': str(value), 'source_label': label, 'source_url': url}
    entries = row.setdefault('scores', {}).setdefault(bench, [])
    matches = [i for i, e in enumerate(entries) if e.get('source_label') == label]
    status = 'unchanged' if matches and entries[matches[0]] == entry else ('updated' if matches else 'added')
    if matches:
        entries[matches[0]] = entry
        for i in reversed(matches[1:]):
            del entries[i]
    else:
        entries.append(entry)
    sources = row.setdefault('sources', [])
    if not any(s.get('label') == label and s.get('url') == url for s in sources):
        sources.append({'label': label, 'url': url})
    return status


def find_row(data, model, mode):
    rows = [r for r in data['rows'] if r['model'] == model and (r.get('mode') or '') == mode]
    if not rows:
        raise KeyError(f'Missing model row: {model} | {mode}')
    return max(rows, key=lambda r: len(r.get('scores') or {}))


def apply_official(data):
    created = ensure_model_rows(data)
    added_cols = ensure_category_columns(data, NEW_CATEGORIES)
    stats = {}

    def run(cols, rows, source):
        for bench, values in rows:
            assert len(cols) == len(values), (bench, len(cols), len(values))
            for (model, mode), val in zip(cols, values):
                if val is None:
                    continue
                row = find_row(data, model, mode)
                s = upsert_score(row, bench, val, source)
                stats[s] = stats.get(s, 0) + 1

    run(KIMI_COLS, KIMI_ROWS, ('Kimi K3.2 Flash report', 'https://www.kimi.com/'))
    run(LING_COLS, LING_ROWS, ('Ling 3.3 Flash report', 'https://huggingface.co/inclusionAI/Ling-3.3-flash'))
    run(OPUS_T1_COLS, OPUS_T1_ROWS, ('Claude Opus 5.6 report', 'https://www.anthropic.com/'))
    run(OPUS_T2_COLS, OPUS_T2_ROWS, ('Claude Opus 5.6 report', 'https://www.anthropic.com/'))
    run(OPUS_T3_COLS, OPUS_T3_ROWS, ('Claude Sonnet 5.6 report', 'https://www.anthropic.com/'))

    # Confirm none of the new category keys entered collections
    collection_keys = {k for c in data['collections'].values() for k in c.get('keys', [])}
    for key in NEW_CATEGORIES:
        assert key not in collection_keys, key

    print('official created model rows:', created)
    print('official new category keys:', len(added_cols), added_cols)
    print('official score stats:', stats)


if __name__ == '__main__':
    d = yaml.safe_load(YML_PATH.read_text(encoding='utf-8'))
    apply_official(d)
