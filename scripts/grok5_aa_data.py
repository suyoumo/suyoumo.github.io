#!/usr/bin/env python3
"""Curated Artificial Analysis scores from the Grok 5 report folder (report/grok5/).

Extracted from all 31 AA bar-chart screenshots under report/grok5/ (19 benchmark charts,
including FrontierCode-AA 2.0 nested under Terminal-Bench-Science 0.1). Overlapping
screenshots and bar heights were cross-checked; Grok 5 rows use model="Grok 5" with
mode "Max" / "High", released 2026-12-31 (Grok 5 Beta).
"""

AA_SOURCE = ('Artificial Analysis', 'https://artificialanalysis.ai')

NEW_MODEL_SPECS = {
    ('Grok 5', 'Max'): {'company': 'xAI', 'model': 'Grok 5', 'mode': 'Max', 'released': '2026-12-31'},
    ('Grok 5', 'High'): {'company': 'xAI', 'model': 'Grok 5', 'mode': 'High', 'released': '2026-12-31'},
}

AA_SCORES = {
    'aa_3d_v2': [
        ('GPT-6.3 Astra', 'Max', '1360'),  # GPT-6.3 Astra (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '1281'),  # GPT-6.2 Sol (max)
        ('Claude Sonnet 5.6', '', '1259'),  # Claude Sonnet 5.6 (max)
        ('Claude Opus 5.6', '', '1246'),  # Claude Opus 5.6 (max)
        ('Gemini 4 Neon', 'High', '1219'),  # Gemini 4 Neon (xhigh)
        ('Claude Fable 5.2', 'Max', '1208'),  # Claude Fable 5.2 (max)
        ('Gemini 4 Carbon', 'High', '1174'),  # Gemini 4 Carbon (high)
        ('Kimi K3.1 Pro', 'Max thinking effort', '1114'),  # Kimi K3.1 Pro (max)
        ('Muse Ember 1.1', 'Max', '1101'),  # Muse Ember 1.1 (max)
        ('GLM-5.4', '', '1046'),  # GLM-5.4 (max)
        ('GPT-6 Luna', '', '1000'),  # GPT-6 Luna (max)
        ('Amazon Ergo', '', '920'),  # Amazon Ergo
        ('Claude Haiku 5.5', 'Max', '891'),  # Claude Haiku 5.5 (max)
    ],
    'aa_briefcase': [
        ('Grok 5', 'Max', '1822'),  # Grok 5 (max)
        ('Grok 5', 'High', '1790'),  # Grok 5 (high)
        ('Claude Fable 5.2', 'Max', '1777'),  # Claude Fable 5.2 (max)
        ('Claude Opus 5.6', '', '1756'),  # Claude Opus 5.6 (max)
        ('Gemini Helium', 'High', '1752'),  # Gemini Helium (xhigh)
        ('GPT-6.3 Astra', 'Max', '1747'),  # GPT-6.3 Astra (max)
        ('Kimi K3.2 Flash', '', '1747'),  # Kimi K3.2 Flash (Max)
        ('Claude Sonnet 5.6', '', '1732'),  # Claude Sonnet 5.6 (max)
        ('Muse Wonder Full', 'Max', '1714'),  # Muse Wonder Full (max)
        ('Gemini 4 Neon', 'High', '1691'),  # Gemini 4 Neon (xhigh)
        ('Qwen4-Max', '', '1676'),  # Qwen4 Max
        ('Mistral 5 Flash', '', '1672'),  # Mistral 5 Flash (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '1661'),  # Kimi K3.1 Pro (max)
        ('GLM-5.4', '', '1652'),  # GLM-5.4 (max)
        ('Muse Wonder', 'Max', '1645'),  # Muse Wonder (max)
        ('Ling-3.3-flash', '', '1632'),  # Ling 3.3 Flash
        ('DeepSeek-V4.1-Flash-1214', '', '1632'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Amazon Ergo', '', '1627'),  # Amazon Ergo
        ('MiniMax-M4', '', '1623'),  # MiniMax-M4 (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '1607'),  # GPT-6.2 Sol (max)
        ('Gemini 4 Carbon', 'High', '1603'),  # Gemini 4 Carbon (high)
        ('Muse Ember 1.1', 'Max', '1567'),  # Muse Ember 1.1 (max)
        ('Claude Haiku 5.5', 'Max', '1567'),  # Claude Haiku 5.5 (max)
        ('Muse Glimmer 1.5', 'xHigh', '1545'),  # Muse Glimmer 1.5 (xhigh)
        ('Ling-3.2-Flash', '', '1535'),  # Ling 3.2 Flash
        ('Ling-3.1-Flash-1019', '', '1510'),  # Ling 3.1 Flash 1019
        ('MiMo-V2.6-Pro', 'Thinking', '1508'),  # MiMo-V2.6-Pro
        ('Kimi K3', '', '1492'),  # Kimi K3 (max)
        ('Qwen4-35B-A3B', 'xHigh', '1489'),  # Qwen4 35B A3B (xhigh)
        ('Step 5', '', '1473'),  # Step 5
        ('JoyAI-VL-Preview', '', '1458'),  # JoyAI-VL-Preview
        ('GLM-5.3-Flash', '', '1443'),  # GLM-5.3-Flash (max)
        ('Hy4', '', '1441'),  # Tencent Hy4
        ('Step 5 Preview', 'High', '1419'),  # Step 5 Preview
        ('GPT-6.1 Terra', 'Max', '1397'),  # GPT-6.1 Terra (max)
        ('GPT-6 Luna', '', '1335'),  # GPT-6 Luna (max)
        ('Hy4 Flash', '', '1324'),  # Tencent Hy4 Flash
    ],
    'aa_calendar_bench': [
        ('Claude Fable 5.2', 'Max', '85'),  # Claude Fable 5.2 (max)
        ('Gemini 4 Neon', 'High', '77'),  # Gemini 4 Neon (xhigh)
        ('GPT-6.2 Sol', 'Max reasoning effort', '77'),  # GPT-6.2 Sol (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '46'),  # Kimi K3.1 Pro (max)
        ('GPT-6.1 Terra', 'Max', '46'),  # GPT-6.1 Terra (max)
        ('Qwen4-Max', '', '15'),  # Qwen4 Max
        ('MiMo-V2.6-Pro', 'Thinking', '8'),  # MiMo-V2.6-Pro
        ('Claude Haiku 5.5', 'Max', '8'),  # Claude Haiku 5.5 (max)
        ('Step 5', '', '0'),  # Step 5
        ('GPT-6 Luna', '', '0'),  # GPT-6 Luna (max)
    ],
    'aa_inbox_bench': [
        ('GPT-6.3 Astra', 'Max', '60'),  # GPT-6.3 Astra (max)
        ('Claude Opus 5.6', '', '53'),  # Claude Opus 5.6 (max)
        ('Gemini 4 Neon', 'High', '40'),  # Gemini 4 Neon (xhigh)
        ('Claude Sonnet 5.6', '', '33'),  # Claude Sonnet 5.6 (max)
        ('Claude Fable 5.2', 'Max', '27'),  # Claude Fable 5.2 (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '27'),  # GPT-6.2 Sol (max)
        ('GPT-6.1 Terra', 'Max', '27'),  # GPT-6.1 Terra (max)
        ('Gemini Helium', 'High', '27'),  # Gemini Helium (xhigh)
        ('MiniMax-M4', '', '7'),  # MiniMax-M4 (max)
        ('Mistral 5 Flash', '', '7'),  # Mistral 5 Flash (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '7'),  # Kimi K3.1 Pro (max)
        ('Claude Haiku 5.5', 'Max', '7'),  # Claude Haiku 5.5 (max)
        ('Hy4', '', '7'),  # Tencent Hy4
        ('GLM-5.4', '', '7'),  # GLM-5.4 (max)
        ('Qwen4-Max', '', '7'),  # Qwen4 Max
        ('GPT-6 Luna', '', '0'),  # GPT-6 Luna (max)
        ('Muse Ember 1.1', 'Max', '0'),  # Muse Ember 1.1 (max)
        ('DeepSeek-V4.1-Flash-1214', '', '0'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Amazon Ergo', '', '0'),  # Amazon Ergo
        ('Qwen4-35B-A3B', 'xHigh', '0'),  # Qwen4 35B A3B (xhigh)
    ],
    'aa_lcr_v1_1': [
        ('Kimi K3', '', '89'),  # Kimi K3 (max)
        ('Step 5 Preview', 'High', '88'),  # Step 5 Preview
        ('MiMo-V2.6-Pro', 'Thinking', '86'),  # MiMo-V2.6-Pro
        ('Kimi K3.1 Pro', 'Max thinking effort', '86'),  # Kimi K3.1 Pro (max)
        ('Muse Wonder Full', 'Max', '84'),  # Muse Wonder Full (max)
        ('Claude Fable 5.2', 'Max', '83'),  # Claude Fable 5.2 (max)
        ('GPT-6 Luna', '', '83'),  # GPT-6 Luna (max)
        ('Claude Haiku 5.5', 'Max', '83'),  # Claude Haiku 5.5 (max)
        ('GPT-6.1 Terra', 'Max', '83'),  # GPT-6.1 Terra (max)
        ('Ling-3.1-Flash-1019', '', '82'),  # Ling 3.1 Flash 1019
        ('Muse Wonder', 'Max', '81'),  # Muse Wonder (max)
        ('GLM-5.3-Flash', '', '80'),  # GLM-5.3-Flash (max)
    ],
    'aa_omniscience_accuracy': [
        ('Claude Fable 5.2', 'Max', '79'),  # Claude Fable 5.2 (max)
        ('Claude Opus 5.6', '', '76'),  # Claude Opus 5.6 (max)
        ('Claude Sonnet 5.6', '', '72'),  # Claude Sonnet 5.6 (max)
        ('GPT-6.3 Astra', 'Max', '65'),  # GPT-6.3 Astra (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '62'),  # GPT-6.2 Sol (max)
        ('Gemini 4 Neon', 'High', '60'),  # Gemini 4 Neon (xhigh)
        ('Gemini 4 Carbon', 'High', '58'),  # Gemini 4 Carbon (high)
        ('Gemini Helium', 'High', '56'),  # Gemini Helium (xhigh)
        ('Grok 5', 'High', '54'),  # Grok 5 (high)
        ('Step 5', '', '50'),  # Step 5
        ('Hy4', '', '50'),  # Tencent Hy4
        ('Kimi K3.1 Pro', 'Max thinking effort', '49'),  # Kimi K3.1 Pro (max)
        ('Grok 5', 'Max', '49'),  # Grok 5 (max)
        ('GPT-6.1 Terra', 'Max', '48'),  # GPT-6.1 Terra (max)
        ('Qwen4-Max', '', '44'),  # Qwen4 Max
        ('MiniMax-M4', '', '41'),  # MiniMax-M4 (max)
        ('Muse Wonder Full', 'Max', '41'),  # Muse Wonder Full (max)
        ('GPT-6 Luna', '', '40'),  # GPT-6 Luna (max)
        ('DeepSeek-V4.1-Flash-1214', '', '39'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Muse Wonder', 'Max', '38'),  # Muse Wonder (max)
        ('Mistral 5 Flash', '', '37'),  # Mistral 5 Flash (max)
        ('Step 5 Preview', 'High', '36'),  # Step 5 Preview
        ('Kimi K3.2 Flash', '', '36'),  # Kimi K3.2 Flash (Max)
        ('Hy4 Flash', '', '35'),  # Tencent Hy4 Flash
        ('MiMo-V2.6-Pro', 'Thinking', '35'),  # MiMo-V2.6-Pro
        ('Claude Haiku 5.5', 'Max', '35'),  # Claude Haiku 5.5 (max)
        ('Ling-3.3-flash', '', '34'),  # Ling 3.3 Flash
        ('Amazon Ergo', '', '34'),  # Amazon Ergo
        ('JoyAI-VL-Preview', '', '34'),  # JoyAI-VL-Preview
        ('Ling-3.2-Flash', '', '32'),  # Ling 3.2 Flash
        ('GLM-5.3-Flash', '', '28'),  # GLM-5.3-Flash (max)
        ('Ling-3.1-Flash-1019', '', '27'),  # Ling 3.1 Flash 1019
        ('GLM-5.4', '', '26'),  # GLM-5.4 (max)
        ('Muse Ember 1.1', 'Max', '25'),  # Muse Ember 1.1 (max)
        ('Muse Glimmer 1.5', 'xHigh', '21'),  # Muse Glimmer 1.5 (xhigh)
        ('Qwen4-35B-A3B', 'xHigh', '19'),  # Qwen4 35B A3B (xhigh)
    ],
    'aa_omniscience_non_hallucination': [
        ('Grok 5', 'Max', '94'),  # Grok 5 (max)
        ('Grok 5', 'High', '89'),  # Grok 5 (high)
        ('Gemini 4 Carbon', 'High', '89'),  # Gemini 4 Carbon (high)
        ('GLM-5.4', '', '88'),  # GLM-5.4 (max)
        ('Gemini 4 Neon', 'High', '86'),  # Gemini 4 Neon (xhigh)
        ('Muse Wonder Full', 'Max', '82'),  # Muse Wonder Full (max)
        ('Gemini Helium', 'High', '82'),  # Gemini Helium (xhigh)
        ('Qwen4-35B-A3B', 'xHigh', '80'),  # Qwen4 35B A3B (xhigh)
        ('Ling-3.3-flash', '', '79'),  # Ling 3.3 Flash
        ('Muse Wonder', 'Max', '79'),  # Muse Wonder (max)
        ('Amazon Ergo', '', '77'),  # Amazon Ergo
        ('Muse Ember 1.1', 'Max', '76'),  # Muse Ember 1.1 (max)
        ('Qwen4-Max', '', '72'),  # Qwen4 Max
        ('Kimi K3.2 Flash', '', '69'),  # Kimi K3.2 Flash (Max)
        ('Claude Opus 5.6', '', '69'),  # Claude Opus 5.6 (max)
        ('Step 5 Preview', 'High', '69'),  # Step 5 Preview
        ('Muse Glimmer 1.5', 'xHigh', '66'),  # Muse Glimmer 1.5 (xhigh)
        ('Claude Haiku 5.5', 'Max', '66'),  # Claude Haiku 5.5 (max)
        ('GPT-6.1 Terra', 'Max', '65'),  # GPT-6.1 Terra (max)
        ('Claude Sonnet 5.6', '', '65'),  # Claude Sonnet 5.6 (max)
        ('Ling-3.2-Flash', '', '65'),  # Ling 3.2 Flash
        ('Step 5', '', '64'),  # Step 5
        ('Ling-3.1-Flash-1019', '', '64'),  # Ling 3.1 Flash 1019
        ('Kimi K3.1 Pro', 'Max thinking effort', '63'),  # Kimi K3.1 Pro (max)
        ('GLM-5.3-Flash', '', '62'),  # GLM-5.3-Flash (max)
        ('MiniMax-M4', '', '58'),  # MiniMax-M4 (max)
        ('Mistral 5 Flash', '', '55'),  # Mistral 5 Flash (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '45'),  # GPT-6.2 Sol (max)
        ('Claude Fable 5.2', 'Max', '41'),  # Claude Fable 5.2 (max)
        ('MiMo-V2.6-Pro', 'Thinking', '40'),  # MiMo-V2.6-Pro
        ('GPT-6.3 Astra', 'Max', '36'),  # GPT-6.3 Astra (max)
        ('DeepSeek-V4.1-Flash-1214', '', '36'),  # DeepSeek V4.1 Flash 1214 (max)
        ('JoyAI-VL-Preview', '', '35'),  # JoyAI-VL-Preview
        ('GPT-6 Luna', '', '21'),  # GPT-6 Luna (max)
        ('Hy4', '', '11'),  # Tencent Hy4
        ('Hy4 Flash', '', '8'),  # Tencent Hy4 Flash
    ],
    'automation_bench_aa_v1_5': [
        ('Claude Opus 5.6', '', '92'),  # Claude Opus 5.6 (max)
        ('Gemini 4 Neon', 'High', '89'),  # Gemini 4 Neon (xhigh)
        ('Grok 5', 'Max', '88'),  # Grok 5 (max)
        ('Grok 5', 'High', '86'),  # Grok 5 (high)
        ('Gemini Helium', 'High', '85'),  # Gemini Helium (xhigh)
        ('Claude Sonnet 5.6', '', '83'),  # Claude Sonnet 5.6 (max)
        ('GPT-6.3 Astra', 'Max', '82'),  # GPT-6.3 Astra (max)
        ('Claude Fable 5.2', 'Max', '81'),  # Claude Fable 5.2 (max)
        ('Mistral 5 Flash', '', '79'),  # Mistral 5 Flash (max)
        ('Ling-3.3-flash', '', '79'),  # Ling 3.3 Flash
        ('Gemini 4 Carbon', 'High', '78'),  # Gemini 4 Carbon (high)
        ('DeepSeek-V4.1-Flash-1214', '', '76'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Kimi K3.2 Flash', '', '76'),  # Kimi K3.2 Flash (Max)
        ('Qwen4-Max', '', '74'),  # Qwen4 Max
        ('Kimi K3.1 Pro', 'Max thinking effort', '73'),  # Kimi K3.1 Pro (max)
        ('MiniMax-M4', '', '71'),  # MiniMax-M4 (max)
        ('Amazon Ergo', '', '70'),  # Amazon Ergo
        ('Hy4', '', '69'),  # Tencent Hy4
        ('GPT-6.2 Sol', 'Max reasoning effort', '69'),  # GPT-6.2 Sol (max)
        ('Muse Wonder Full', 'Max', '67'),  # Muse Wonder Full (max)
        ('Ling-3.1-Flash-1019', '', '66'),  # Ling 3.1 Flash 1019
        ('GPT-6.1 Terra', 'Max', '64'),  # GPT-6.1 Terra (max)
        ('Step 5', '', '63'),  # Step 5
        ('Muse Ember 1.1', 'Max', '61'),  # Muse Ember 1.1 (max)
        ('Hy4 Flash', '', '60'),  # Tencent Hy4 Flash
        ('GLM-5.4', '', '58'),  # GLM-5.4 (max)
        ('MiMo-V2.6-Pro', 'Thinking', '56'),  # MiMo-V2.6-Pro
        ('Muse Wonder', 'Max', '56'),  # Muse Wonder (max)
        ('Muse Glimmer 1.5', 'xHigh', '55'),  # Muse Glimmer 1.5 (xhigh)
        ('Ling-3.2-Flash', '', '54'),  # Ling 3.2 Flash
        ('GLM-5.3-Flash', '', '54'),  # GLM-5.3-Flash (max)
        ('Qwen4-35B-A3B', 'xHigh', '49'),  # Qwen4 35B A3B (xhigh)
        ('GPT-6 Luna', '', '46'),  # GPT-6 Luna (max)
        ('Claude Haiku 5.5', 'Max', '46'),  # Claude Haiku 5.5 (max)
    ],
    'code2video_aa': [
        ('Claude Haiku 5.5', 'Max', '1189'),  # Claude Haiku 5.5 (max)
        ('MiMo-V2.6-Pro', 'Thinking', '1052'),  # MiMo-V2.6-Pro
        ('Kimi K3', '', '1041'),  # Kimi K3 (max)
        ('GPT-6 Luna', '', '1032'),  # GPT-6 Luna (max)
        ('Step 5', '', '1017'),  # Step 5
        ('Muse Wonder', 'Max', '997'),  # Muse Wonder (max)
        ('GLM-5.3-Flash', '', '980'),  # GLM-5.3-Flash (max)
        ('Step 5 Preview', 'High', '822'),  # Step 5 Preview
    ],
    'deeprsi_v1_1': [
        ('Claude Opus 5.6', '', '1987'),  # Claude Opus 5.6 (max)
        ('GPT-6.3 Astra', 'Max', '1794'),  # GPT-6.3 Astra (max)
        ('Claude Fable 5.2', 'Max', '1690'),  # Claude Fable 5.2 (max)
        ('Gemini 4 Carbon', 'High', '1649'),  # Gemini 4 Carbon (high)
        ('Gemini 4 Neon', 'High', '1642'),  # Gemini 4 Neon (xhigh)
        ('GPT-6.2 Sol', 'Max reasoning effort', '1570'),  # GPT-6.2 Sol (max)
        ('Muse Wonder Full', 'Max', '1449'),  # Muse Wonder Full (max)
        ('MiniMax-M4', '', '1412'),  # MiniMax-M4 (max)
        ('DeepSeek-V4.1-Flash-1214', '', '1272'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '1251'),  # Kimi K3.1 Pro (max)
    ],
    'frontier_physics': [
        ('GPT-6.3 Astra', 'Max', '35'),  # GPT-6.3 Astra (max)
        ('Claude Opus 5.6', '', '34'),  # Claude Opus 5.6 (max)
        ('Claude Fable 5.2', 'Max', '33'),  # Claude Fable 5.2 (max)
        ('Claude Sonnet 5.6', '', '27'),  # Claude Sonnet 5.6 (max)
        ('Gemini 4 Neon', 'High', '25'),  # Gemini 4 Neon (xhigh)
        ('Grok 5', 'High', '22'),  # Grok 5 (high)
        ('Grok 5', 'Max', '22'),  # Grok 5 (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '22'),  # GPT-6.2 Sol (max)
        ('Gemini Helium', 'High', '20'),  # Gemini Helium (xhigh)
        ('Muse Wonder Full', 'Max', '16'),  # Muse Wonder Full (max)
        ('GPT-6.1 Terra', 'Max', '15'),  # GPT-6.1 Terra (max)
        ('Gemini 4 Carbon', 'High', '13'),  # Gemini 4 Carbon (high)
        ('Kimi K3.2 Flash', '', '10'),  # Kimi K3.2 Flash (Max)
        ('Muse Wonder', 'Max', '10'),  # Muse Wonder (max)
        ('Muse Ember 1.1', 'Max', '7'),  # Muse Ember 1.1 (max)
        ('Claude Haiku 5.5', 'Max', '6'),  # Claude Haiku 5.5 (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '5'),  # Kimi K3.1 Pro (max)
        ('MiniMax-M4', '', '5'),  # MiniMax-M4 (max)
        ('Hy4', '', '5'),  # Tencent Hy4
        ('GPT-6 Luna', '', '3'),  # GPT-6 Luna (max)
        ('DeepSeek-V4.1-Flash-1214', '', '3'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Qwen4-Max', '', '3'),  # Qwen4 Max
        ('GLM-5.4', '', '2'),  # GLM-5.4 (max)
        ('Mistral 5 Flash', '', '2'),  # Mistral 5 Flash (max)
        ('Qwen4-35B-A3B', 'xHigh', '2'),  # Qwen4 35B A3B (xhigh)
        ('MiMo-V2.6-Pro', 'Thinking', '2'),  # MiMo-V2.6-Pro
        ('Ling-3.2-Flash', '', '2'),  # Ling 3.2 Flash
        ('Muse Glimmer 1.5', 'xHigh', '2'),  # Muse Glimmer 1.5 (xhigh)
        ('GLM-5.3-Flash', '', '2'),  # GLM-5.3-Flash (max)
        ('Ling-3.3-flash', '', '1'),  # Ling 3.3 Flash
        ('Amazon Ergo', '', '1'),  # Amazon Ergo
        ('Hy4 Flash', '', '1'),  # Tencent Hy4 Flash
        ('Step 5', '', '1'),  # Step 5
    ],
    'frontiercode_2_0': [
        ('Claude Opus 5.6', '', '51'),  # Claude Opus 5.6 (max)
        ('Claude Sonnet 5.6', '', '49'),  # Claude Sonnet 5.6 (max)
        ('Claude Fable 5.2', 'Max', '49'),  # Claude Fable 5.2 (max)
        ('GPT-6.3 Astra', 'Max', '48'),  # GPT-6.3 Astra (max)
        ('Grok 5', 'High', '48'),  # Grok 5 (high)
        ('Grok 5', 'Max', '45'),  # Grok 5 (max)
        ('Gemini 4 Neon', 'High', '44'),  # Gemini 4 Neon (xhigh)
        ('GPT-6.2 Sol', 'Max reasoning effort', '44'),  # GPT-6.2 Sol (max)
        ('GPT-6.1 Terra', 'Max', '42'),  # GPT-6.1 Terra (max)
        ('Gemini 4 Carbon', 'High', '41'),  # Gemini 4 Carbon (high)
        ('Gemini Helium', 'High', '40'),  # Gemini Helium (xhigh)
        ('Muse Wonder Full', 'Max', '38'),  # Muse Wonder Full (max)
        ('Claude Haiku 5.5', 'Max', '35'),  # Claude Haiku 5.5 (max)
        ('MiniMax-M4', '', '33'),  # MiniMax-M4 (max)
        ('Hy4', '', '31'),  # Tencent Hy4
        ('Muse Ember 1.1', 'Max', '30'),  # Muse Ember 1.1 (max)
        ('Kimi K3.2 Flash', '', '30'),  # Kimi K3.2 Flash (Max)
        ('Amazon Ergo', '', '29'),  # Amazon Ergo
        ('DeepSeek-V4.1-Flash-1214', '', '28'),  # DeepSeek V4.1 Flash 1214 (max)
        ('GLM-5.4', '', '28'),  # GLM-5.4 (max)
        ('Muse Wonder', 'Max', '28'),  # Muse Wonder (max)
        ('Qwen4-Max', '', '26'),  # Qwen4 Max
        ('Muse Glimmer 1.5', 'xHigh', '26'),  # Muse Glimmer 1.5 (xhigh)
        ('Kimi K3.1 Pro', 'Max thinking effort', '25'),  # Kimi K3.1 Pro (max)
        ('GPT-6 Luna', '', '25'),  # GPT-6 Luna (max)
        ('Step 5', '', '25'),  # Step 5
        ('Mistral 5 Flash', '', '25'),  # Mistral 5 Flash (max)
        ('MiMo-V2.6-Pro', 'Thinking', '24'),  # MiMo-V2.6-Pro
        ('Ling-3.3-flash', '', '24'),  # Ling 3.3 Flash
        ('Hy4 Flash', '', '20'),  # Tencent Hy4 Flash
        ('JoyAI-VL-Preview', '', '19'),  # JoyAI-VL-Preview
        ('Ling-3.2-Flash', '', '17'),  # Ling 3.2 Flash
        ('Ling-3.1-Flash-1019', '', '17'),  # Ling 3.1 Flash 1019
        ('GLM-5.3-Flash', '', '17'),  # GLM-5.3-Flash (max)
        ('Qwen4-35B-A3B', 'xHigh', '16'),  # Qwen4 35B A3B (xhigh)
        ('Step 5 Preview', 'High', '12'),  # Step 5 Preview
    ],
    'gdp_pdf_v1_1': [
        ('Kimi K3.1 Pro', 'Max thinking effort', '51'),  # Kimi K3.1 Pro (max)
        ('Muse Wonder Full', 'Max', '50'),  # Muse Wonder Full (max)
        ('Kimi K3.2 Flash', '', '49'),  # Kimi K3.2 Flash (Max)
        ('Mistral 5 Flash', '', '48'),  # Mistral 5 Flash (max)
        ('Grok 5', 'High', '48'),  # Grok 5 (high)
        ('GPT-6.3 Astra', 'Max', '48'),  # GPT-6.3 Astra (max)
        ('Muse Wonder', 'Max', '46'),  # Muse Wonder (max)
        ('Grok 5', 'Max', '46'),  # Grok 5 (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '45'),  # GPT-6.2 Sol (max)
        ('Muse Glimmer 1.5', 'xHigh', '44'),  # Muse Glimmer 1.5 (xhigh)
        ('Claude Fable 5.2', 'Max', '44'),  # Claude Fable 5.2 (max)
        ('Muse Ember 1.1', 'Max', '43'),  # Muse Ember 1.1 (max)
        ('GLM-5.4', '', '43'),  # GLM-5.4 (max)
        ('GPT-6.1 Terra', 'Max', '43'),  # GPT-6.1 Terra (max)
        ('Claude Opus 5.6', '', '42'),  # Claude Opus 5.6 (max)
        ('Gemini 4 Carbon', 'High', '41'),  # Gemini 4 Carbon (high)
        ('Gemini 4 Neon', 'High', '41'),  # Gemini 4 Neon (xhigh)
        ('Hy4', '', '40'),  # Tencent Hy4
        ('Claude Sonnet 5.6', '', '39'),  # Claude Sonnet 5.6 (max)
        ('DeepSeek-V4.1-Flash-1214', '', '39'),  # DeepSeek V4.1 Flash 1214 (max)
        ('GPT-6 Luna', '', '39'),  # GPT-6 Luna (max)
        ('Ling-3.3-flash', '', '38'),  # Ling 3.3 Flash
        ('Hy4 Flash', '', '38'),  # Tencent Hy4 Flash
        ('Gemini Helium', 'High', '37'),  # Gemini Helium (xhigh)
        ('Claude Haiku 5.5', 'Max', '36'),  # Claude Haiku 5.5 (max)
        ('MiniMax-M4', '', '36'),  # MiniMax-M4 (max)
        ('MiMo-V2.6-Pro', 'Thinking', '36'),  # MiMo-V2.6-Pro
        ('Qwen4-Max', '', '35'),  # Qwen4 Max
        ('Step 5', '', '33'),  # Step 5
        ('Qwen4-35B-A3B', 'xHigh', '31'),  # Qwen4 35B A3B (xhigh)
        ('GLM-5.3-Flash', '', '31'),  # GLM-5.3-Flash (max)
        ('Ling-3.2-Flash', '', '30'),  # Ling 3.2 Flash
        ('Amazon Ergo', '', '25'),  # Amazon Ergo
    ],
    'gdpval_aa_v2': [
        ('Muse Wonder Full', 'Max', '1858'),  # Muse Wonder Full (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '1857'),  # Kimi K3.1 Pro (max)
        ('Claude Fable 5.2', 'Max', '1833'),  # Claude Fable 5.2 (max)
        ('Qwen4-Max', '', '1815'),  # Qwen4 Max
        ('Claude Sonnet 5.6', '', '1804'),  # Claude Sonnet 5.6 (max)
        ('Muse Wonder', 'Max', '1787'),  # Muse Wonder (max)
        ('Claude Opus 5.6', '', '1769'),  # Claude Opus 5.6 (max)
        ('Gemini 4 Carbon', 'High', '1734'),  # Gemini 4 Carbon (high)
        ('MiMo-V2.6-Pro', 'Thinking', '1693'),  # MiMo-V2.6-Pro
        ('Ling-3.1-Flash-1019', '', '1667'),  # Ling 3.1 Flash 1019
        ('GLM-5.3-Flash', '', '1655'),  # GLM-5.3-Flash (max)
        ('Claude Haiku 5.5', 'Max', '1632'),  # Claude Haiku 5.5 (max)
        ('Step 5 Preview', 'High', '1602'),  # Step 5 Preview
        ('GPT-6.2 Sol', 'Max reasoning effort', '1552'),  # GPT-6.2 Sol (max)
        ('Kimi K3', '', '1524'),  # Kimi K3 (max)
        ('GPT-6.1 Terra', 'Max', '1481'),  # GPT-6.1 Terra (max)
        ('GPT-6 Luna', '', '1451'),  # GPT-6 Luna (max)
    ],
    'hle_diamond': [
        ('Claude Fable 5.2', 'Max', '80'),  # Claude Fable 5.2 (max)
        ('Claude Opus 5.6', '', '76'),  # Claude Opus 5.6 (max)
        ('GPT-6.3 Astra', 'Max', '74'),  # GPT-6.3 Astra (max)
        ('Gemini 4 Neon', 'High', '71'),  # Gemini 4 Neon (xhigh)
        ('Gemini 4 Carbon', 'High', '69'),  # Gemini 4 Carbon (high)
        ('Claude Sonnet 5.6', '', '66'),  # Claude Sonnet 5.6 (max)
        ('Gemini Helium', 'High', '65'),  # Gemini Helium (xhigh)
        ('GPT-6.2 Sol', 'Max reasoning effort', '64'),  # GPT-6.2 Sol (max)
        ('Grok 5', 'Max', '60'),  # Grok 5 (max)
        ('Grok 5', 'High', '59'),  # Grok 5 (high)
        ('Muse Wonder Full', 'Max', '49'),  # Muse Wonder Full (max)
        ('GPT-6.1 Terra', 'Max', '47'),  # GPT-6.1 Terra (max)
        ('Qwen4-Max', '', '45'),  # Qwen4 Max
        ('MiniMax-M4', '', '44'),  # MiniMax-M4 (max)
        ('Step 5', '', '44'),  # Step 5
        ('Kimi K3.2 Flash', '', '39'),  # Kimi K3.2 Flash (Max)
        ('Muse Wonder', 'Max', '39'),  # Muse Wonder (max)
        ('GLM-5.4', '', '37'),  # GLM-5.4 (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '37'),  # Kimi K3.1 Pro (max)
        ('Ling-3.3-flash', '', '37'),  # Ling 3.3 Flash
        ('DeepSeek-V4.1-Flash-1214', '', '33'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Mistral 5 Flash', '', '33'),  # Mistral 5 Flash (max)
        ('Hy4', '', '33'),  # Tencent Hy4
        ('Claude Haiku 5.5', 'Max', '30'),  # Claude Haiku 5.5 (max)
        ('Muse Ember 1.1', 'Max', '29'),  # Muse Ember 1.1 (max)
        ('Kimi K3', '', '27'),  # Kimi K3 (max)
        ('JoyAI-VL-Preview', '', '27'),  # JoyAI-VL-Preview
        ('Muse Glimmer 1.5', 'xHigh', '25'),  # Muse Glimmer 1.5 (xhigh)
        ('Step 5 Preview', 'High', '24'),  # Step 5 Preview
        ('GPT-6 Luna', '', '22'),  # GPT-6 Luna (max)
        ('Amazon Ergo', '', '21'),  # Amazon Ergo
        ('Ling-3.2-Flash', '', '19'),  # Ling 3.2 Flash
        ('GLM-5.3-Flash', '', '18'),  # GLM-5.3-Flash (max)
        ('Hy4 Flash', '', '18'),  # Tencent Hy4 Flash
        ('Ling-3.1-Flash-1019', '', '17'),  # Ling 3.1 Flash 1019
        ('MiMo-V2.6-Pro', 'Thinking', '15'),  # MiMo-V2.6-Pro
        ('Qwen4-35B-A3B', 'xHigh', '11'),  # Qwen4 35B A3B (xhigh)
    ],
    'mlcr_aa': [
        ('Claude Opus 5.6', '', '59'),  # Claude Opus 5.6 (max)
        ('Claude Sonnet 5.6', '', '48'),  # Claude Sonnet 5.6 (max)
        ('Grok 5', 'Max', '45'),  # Grok 5 (max)
        ('Claude Fable 5.2', 'Max', '44'),  # Claude Fable 5.2 (max)
        ('GPT-6.3 Astra', 'Max', '41'),  # GPT-6.3 Astra (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '38'),  # Kimi K3.1 Pro (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '37'),  # GPT-6.2 Sol (max)
        ('Gemini Helium', 'High', '36'),  # Gemini Helium (xhigh)
        ('Claude Haiku 5.5', 'Max', '35'),  # Claude Haiku 5.5 (max)
        ('MiniMax-M4', '', '34'),  # MiniMax-M4 (max)
        ('Step 5', '', '33'),  # Step 5
        ('Hy4', '', '33'),  # Tencent Hy4
        ('DeepSeek-V4.1-Flash-1214', '', '32'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Gemini 4 Neon', 'High', '32'),  # Gemini 4 Neon (xhigh)
        ('GPT-6.1 Terra', 'Max', '31'),  # GPT-6.1 Terra (max)
        ('Amazon Ergo', '', '31'),  # Amazon Ergo
        ('Mistral 5 Flash', '', '31'),  # Mistral 5 Flash (max)
        ('Ling-3.3-flash', '', '27'),  # Ling 3.3 Flash
        ('GPT-6 Luna', '', '26'),  # GPT-6 Luna (max)
        ('Kimi K3.2 Flash', '', '26'),  # Kimi K3.2 Flash (Max)
        ('Muse Glimmer 1.5', 'xHigh', '23'),  # Muse Glimmer 1.5 (xhigh)
        ('Muse Ember 1.1', 'Max', '23'),  # Muse Ember 1.1 (max)
        ('Muse Wonder Full', 'Max', '22'),  # Muse Wonder Full (max)
        ('Muse Wonder', 'Max', '22'),  # Muse Wonder (max)
        ('Kimi K3', '', '22'),  # Kimi K3 (max)
        ('GLM-5.4', '', '21'),  # GLM-5.4 (max)
        ('Gemini 4 Carbon', 'High', '19'),  # Gemini 4 Carbon (high)
        ('Qwen4-Max', '', '19'),  # Qwen4 Max
        ('Step 5 Preview', 'High', '18'),  # Step 5 Preview
        ('Ling-3.1-Flash-1019', '', '15'),  # Ling 3.1 Flash 1019
        ('MiMo-V2.6-Pro', 'Thinking', '13'),  # MiMo-V2.6-Pro
        ('GLM-5.3-Flash', '', '12'),  # GLM-5.3-Flash (max)
        ('Ling-3.2-Flash', '', '12'),  # Ling 3.2 Flash
        ('Qwen4-35B-A3B', 'xHigh', '6'),  # Qwen4 35B A3B (xhigh)
    ],
    'terminal_bench_4_1_cheating_adjusted': [
        ('Claude Opus 5.6', '', '74'),  # Claude Opus 5.6 (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '69'),  # Kimi K3.1 Pro (max)
        ('Grok 5', 'High', '68'),  # Grok 5 (high)
        ('Grok 5', 'Max', '68'),  # Grok 5 (max)
        ('Gemini 4 Carbon', 'High', '67'),  # Gemini 4 Carbon (high)
        ('GPT-6.3 Astra', 'Max', '66'),  # GPT-6.3 Astra (max)
        ('Gemini 4 Neon', 'High', '65'),  # Gemini 4 Neon (xhigh)
        ('Claude Sonnet 5.6', '', '63'),  # Claude Sonnet 5.6 (max)
        ('Claude Fable 5.2', 'Max', '62'),  # Claude Fable 5.2 (max)
        ('Gemini Helium', 'High', '62'),  # Gemini Helium (xhigh)
        ('Ling-3.3-flash', '', '61'),  # Ling 3.3 Flash
        ('GPT-6.2 Sol', 'Max reasoning effort', '60'),  # GPT-6.2 Sol (max)
        ('MiniMax-M4', '', '59'),  # MiniMax-M4 (max)
        ('Kimi K3.2 Flash', '', '59'),  # Kimi K3.2 Flash (Max)
        ('GPT-6.1 Terra', 'Max', '57'),  # GPT-6.1 Terra (max)
        ('Muse Wonder Full', 'Max', '56'),  # Muse Wonder Full (max)
        ('DeepSeek-V4.1-Flash-1214', '', '56'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Muse Wonder', 'Max', '54'),  # Muse Wonder (max)
        ('Muse Ember 1.1', 'Max', '54'),  # Muse Ember 1.1 (max)
        ('Amazon Ergo', '', '50'),  # Amazon Ergo
        ('Qwen4-Max', '', '49'),  # Qwen4 Max
        ('GLM-5.4', '', '46'),  # GLM-5.4 (max)
        ('Step 5', '', '45'),  # Step 5
        ('Mistral 5 Flash', '', '44'),  # Mistral 5 Flash (max)
        ('Hy4', '', '38'),  # Tencent Hy4
        ('MiMo-V2.6-Pro', 'Thinking', '36'),  # MiMo-V2.6-Pro
        ('Ling-3.2-Flash', '', '35'),  # Ling 3.2 Flash
        ('Muse Glimmer 1.5', 'xHigh', '35'),  # Muse Glimmer 1.5 (xhigh)
        ('Step 5 Preview', 'High', '34'),  # Step 5 Preview
        ('Claude Haiku 5.5', 'Max', '34'),  # Claude Haiku 5.5 (max)
        ('Ling-3.1-Flash-1019', '', '33'),  # Ling 3.1 Flash 1019
        ('GLM-5.3-Flash', '', '33'),  # GLM-5.3-Flash (max)
        ('JoyAI-VL-Preview', '', '23'),  # JoyAI-VL-Preview
        ('Qwen4-35B-A3B', 'xHigh', '22'),  # Qwen4 35B A3B (xhigh)
        ('Hy4 Flash', '', '17'),  # Tencent Hy4 Flash
        ('GPT-6 Luna', '', '13'),  # GPT-6 Luna (max)
        ('Kimi K3', '', '13'),  # Kimi K3 (max)
    ],
    'terminal_bench_science_0_1': [
        ('GPT-6.3 Astra', 'Max', '83'),  # GPT-6.3 Astra (max)
        ('Claude Opus 5.6', '', '80'),  # Claude Opus 5.6 (max)
        ('Grok 5', 'Max', '79'),  # Grok 5 (max)
        ('Grok 5', 'High', '76'),  # Grok 5 (high)
        ('Claude Fable 5.2', 'Max', '75'),  # Claude Fable 5.2 (max)
        ('Gemini 4 Neon', 'High', '72'),  # Gemini 4 Neon (xhigh)
        ('Claude Sonnet 5.6', '', '71'),  # Claude Sonnet 5.6 (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '68'),  # GPT-6.2 Sol (max)
        ('Gemini 4 Carbon', 'High', '66'),  # Gemini 4 Carbon (high)
        ('Gemini Helium', 'High', '62'),  # Gemini Helium (xhigh)
        ('GPT-6.1 Terra', 'Max', '58'),  # GPT-6.1 Terra (max)
        ('MiniMax-M4', '', '46'),  # MiniMax-M4 (max)
        ('DeepSeek-V4.1-Flash-1214', '', '41'),  # DeepSeek V4.1 Flash 1214 (max)
        ('Ling-3.3-flash', '', '39'),  # Ling 3.3 Flash
        ('Kimi K3.2 Flash', '', '38'),  # Kimi K3.2 Flash (Max)
        ('Muse Wonder Full', 'Max', '37'),  # Muse Wonder Full (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '34'),  # Kimi K3.1 Pro (max)
        ('Muse Wonder', 'Max', '29'),  # Muse Wonder (max)
        ('Muse Ember 1.1', 'Max', '29'),  # Muse Ember 1.1 (max)
        ('GLM-5.4', '', '25'),  # GLM-5.4 (max)
        ('Mistral 5 Flash', '', '23'),  # Mistral 5 Flash (max)
        ('Qwen4-Max', '', '23'),  # Qwen4 Max
        ('Step 5', '', '23'),  # Step 5
        ('Amazon Ergo', '', '20'),  # Amazon Ergo
        ('Claude Haiku 5.5', 'Max', '20'),  # Claude Haiku 5.5 (max)
        ('Ling-3.2-Flash', '', '20'),  # Ling 3.2 Flash
        ('Muse Glimmer 1.5', 'xHigh', '18'),  # Muse Glimmer 1.5 (xhigh)
        ('Hy4', '', '13'),  # Tencent Hy4
        ('GPT-6 Luna', '', '9'),  # GPT-6 Luna (max)
        ('Kimi K3', '', '8'),  # Kimi K3 (max)
        ('MiMo-V2.6-Pro', 'Thinking', '6'),  # MiMo-V2.6-Pro
        ('Qwen4-35B-A3B', 'xHigh', '5'),  # Qwen4 35B A3B (xhigh)
        ('GLM-5.3-Flash', '', '5'),  # GLM-5.3-Flash (max)
        ('Ling-3.1-Flash-1019', '', '4'),  # Ling 3.1 Flash 1019
        ('Hy4 Flash', '', '4'),  # Tencent Hy4 Flash
        ('JoyAI-VL-Preview', '', '4'),  # JoyAI-VL-Preview
        ('Step 5 Preview', 'High', '2'),  # Step 5 Preview
    ],
    'tinker_bench_aa': [
        ('GPT-6.3 Astra', 'Max', '31'),  # GPT-6.3 Astra (max)
        ('Claude Opus 5.6', '', '29'),  # Claude Opus 5.6 (max)
        ('Claude Fable 5.2', 'Max', '27'),  # Claude Fable 5.2 (max)
        ('Gemini 4 Neon', 'High', '23'),  # Gemini 4 Neon (xhigh)
        ('Gemini 4 Carbon', 'High', '20'),  # Gemini 4 Carbon (high)
        ('MiniMax-M4', '', '18'),  # MiniMax-M4 (max)
        ('Muse Wonder Full', 'Max', '18'),  # Muse Wonder Full (max)
        ('GPT-6.2 Sol', 'Max reasoning effort', '17'),  # GPT-6.2 Sol (max)
        ('Muse Wonder', 'Max', '17'),  # Muse Wonder (max)
        ('Kimi K3.1 Pro', 'Max thinking effort', '13'),  # Kimi K3.1 Pro (max)
        ('DeepSeek-V4.1-Flash-1214', '', '12'),  # DeepSeek V4.1 Flash 1214 (max)
    ],
}
