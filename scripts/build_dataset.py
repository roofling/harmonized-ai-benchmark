import json
from pathlib import Path

VALS_DENOM = 15.3

SUB_BENCHMARKS = [
    # --- Pillar 1: Knowledge Work & Enterprise Ops (AA Knowledge Work: 25%) ---
    {
        "id": "aa_briefcase",
        "name": "AA-Briefcase v1.1",
        "short_name": "AA-Briefcase",
        "source": "Artificial Analysis",
        "category": "Knowledge Work",
        "aa_weight": 15.0,
        "vals_weight": 0.0,
        "default_harmonized_weight": 14.0,
        "tasks": 91,
        "is_agentic": True,
        "cost_intensity": 1.38,
        "avg_input_tokens_k": 420,
        "avg_cached_tokens_k": 1850,
        "avg_output_tokens_k": 95,
        "description": "Long-horizon agentic business workflows generating spreadsheets, presentations, and executive memos across 4 scenarios (91 tasks)."
    },
    {
        "id": "automation_bench",
        "name": "AutomationBench-AA 1.5",
        "short_name": "AutomationBench 1.5",
        "source": "Artificial Analysis",
        "category": "Knowledge Work",
        "aa_weight": 5.0,
        "vals_weight": 0.0,
        "default_harmonized_weight": 5.0,
        "tasks": 657,
        "is_agentic": True,
        "cost_intensity": 0.68,
        "avg_input_tokens_k": 195,
        "avg_cached_tokens_k": 680,
        "avg_output_tokens_k": 45,
        "description": "Upgraded in AA v5.1 (from 1.0.6): stateful multi-step SaaS workflow automation across enterprise apps (Salesforce, Slack, Gmail) via REST APIs."
    },
    {
        "id": "gdp_pdf",
        "name": "GDP.pdf v1.1",
        "short_name": "GDP.pdf v1.1",
        "source": "Artificial Analysis",
        "category": "Knowledge Work",
        "aa_weight": 5.0,
        "vals_weight": 0.0,
        "default_harmonized_weight": 5.0,
        "tasks": 100,
        "is_agentic": True,
        "cost_intensity": 0.55,
        "avg_input_tokens_k": 210,
        "avg_cached_tokens_k": 720,
        "avg_output_tokens_k": 32,
        "description": "Upgraded in AA v5.1 (from v1.0): agentic document comprehension and reconciliation directly on visually dense professional PDFs (All-pass Rate)."
    },

    # --- Pillar 2: Software Engineering & Coding (AA Coding: 25%, Vals Coding: 36.60%) ---
    {
        "id": "frontier_code",
        "name": "FrontierCode-AA 2.0",
        "short_name": "FrontierCode 2.0",
        "source": "Artificial Analysis",
        "category": "Coding",
        "aa_weight": 15.0,
        "vals_weight": 0.0,
        "default_harmonized_weight": 12.0,
        "tasks": 132,
        "is_agentic": True,
        "cost_intensity": 1.65,
        "avg_input_tokens_k": 510,
        "avg_cached_tokens_k": 2400,
        "avg_output_tokens_k": 115,
        "description": "Repository-level software engineering evaluated on whether open-source maintainers would merge the pull request (132 tasks)."
    },
    {
        "id": "terminal_bench",
        "name": "Terminal-Bench 4.1",
        "short_name": "Terminal-Bench 4.1",
        "source": "Both (AA & Vals)",
        "category": "Coding",
        "aa_weight": 10.0,
        "vals_weight": (5.6 / 3.0) / VALS_DENOM * 100.0,  # 12.2004357%
        "default_harmonized_weight": 12.0,
        "tasks": 89,
        "is_agentic": True,
        "cost_intensity": 1.28,
        "avg_input_tokens_k": 390,
        "avg_cached_tokens_k": 1950,
        "avg_output_tokens_k": 88,
        "description": "Shared benchmark in both AA v5.1 and Vals v2.3 measuring multi-step CLI, sysadmin, security, and software engineering in a live terminal (89 tasks)."
    },
    {
        "id": "vibe_code",
        "name": "Vibe Code Bench v1.1.1",
        "short_name": "Vibe Code v1.1.1",
        "source": "Vals Index",
        "category": "Coding",
        "aa_weight": 0.0,
        "vals_weight": (5.6 / 3.0) / VALS_DENOM * 100.0,  # 12.2004357%
        "default_harmonized_weight": 8.0,
        "tasks": 75,
        "is_agentic": True,
        "cost_intensity": 1.05,
        "avg_input_tokens_k": 460,
        "avg_cached_tokens_k": 2100,
        "avg_output_tokens_k": 105,
        "description": "End-to-end full-stack web application building, UI craftsmanship, and interactive verification from natural language prompts."
    },
    {
        "id": "code_migration",
        "name": "Code Migration v1.1",
        "short_name": "Code Migration",
        "source": "Vals Index",
        "category": "Coding",
        "aa_weight": 0.0,
        "vals_weight": (5.6 / 3.0) / VALS_DENOM * 100.0,  # 12.2004357%
        "default_harmonized_weight": 6.0,
        "tasks": 60,
        "is_agentic": True,
        "cost_intensity": 1.22,
        "avg_input_tokens_k": 540,
        "avg_cached_tokens_k": 2600,
        "avg_output_tokens_k": 122,
        "description": "Porting legacy codebases and multi-file projects across programming languages, including COBOL modernization."
    },

    # --- Pillar 3: Finance, Legal & Tax (Vals GDP Sectors: 63.40%) ---
    {
        "id": "finance_agent",
        "name": "Finance Agent v2.1",
        "short_name": "Finance Agent",
        "source": "Vals Index",
        "category": "Finance, Legal & Tax",
        "aa_weight": 0.0,
        "vals_weight": 4.0 / VALS_DENOM * 100.0,  # 26.14379%
        "default_harmonized_weight": 10.0,
        "tasks": 120,
        "is_agentic": True,
        "cost_intensity": 0.94,
        "avg_input_tokens_k": 480,
        "avg_cached_tokens_k": 2250,
        "avg_output_tokens_k": 92,
        "description": "Multi-step corporate financial analyst research, SEC EDGAR 10-K/10-Q parsing, variance analysis, and quantitative retrieval."
    },
    {
        "id": "emb_excel",
        "name": "EMB v1.1 (Excel Modeling)",
        "short_name": "EMB v1.1 (Excel)",
        "source": "Vals Index",
        "category": "Finance, Legal & Tax",
        "aa_weight": 0.0,
        "vals_weight": 4.0 / VALS_DENOM * 100.0,  # 26.14379%
        "default_harmonized_weight": 10.0,
        "tasks": 85,
        "is_agentic": True,
        "cost_intensity": 1.08,
        "avg_input_tokens_k": 520,
        "avg_cached_tokens_k": 2450,
        "avg_output_tokens_k": 110,
        "description": "Constructing and auditing institutional-grade 3-statement financial models, DCFs, and LBOs in spreadsheets."
    },
    {
        "id": "legal_research",
        "name": "Legal Research Bench v2",
        "short_name": "Legal Research v2",
        "source": "Vals Index",
        "category": "Finance, Legal & Tax",
        "aa_weight": 0.0,
        "vals_weight": 0.6 / VALS_DENOM * 100.0,  # 3.92157%
        "default_harmonized_weight": 3.0,
        "tasks": 104,
        "is_agentic": True,
        "cost_intensity": 0.82,
        "avg_input_tokens_k": 410,
        "avg_cached_tokens_k": 1900,
        "avg_output_tokens_k": 78,
        "description": "Upgraded in Vals v2.3: grounded case-law, statutory, and multi-jurisdictional legal research evaluated against expert citation rubrics."
    },
    {
        "id": "hlab_legal",
        "name": "HLAB-Vals-1.1 (Harvey Legal)",
        "short_name": "HLAB-Vals-1.1",
        "source": "Vals Index",
        "category": "Finance, Legal & Tax",
        "aa_weight": 0.0,
        "vals_weight": 0.6 / VALS_DENOM * 100.0,  # 3.92157%
        "default_harmonized_weight": 2.0,
        "tasks": 60,
        "is_agentic": True,
        "cost_intensity": 1.32,
        "avg_input_tokens_k": 580,
        "avg_cached_tokens_k": 2800,
        "avg_output_tokens_k": 125,
        "description": "Harvey Legal Agent Benchmark testing long-horizon legal work product creation, contract review, and deal diligence."
    },
    {
        "id": "tax_agent",
        "name": "Tax Agent Bench",
        "short_name": "Tax Agent",
        "source": "Vals Index",
        "category": "Finance, Legal & Tax",
        "aa_weight": 0.0,
        "vals_weight": 0.5 / VALS_DENOM * 100.0,  # 3.26797%
        "default_harmonized_weight": 2.0,
        "tasks": 90,
        "is_agentic": True,
        "cost_intensity": 0.88,
        "avg_input_tokens_k": 440,
        "avg_cached_tokens_k": 2050,
        "avg_output_tokens_k": 86,
        "description": "Research-grade US corporate tax compliance, IRC code interpretation, and multi-state tax advisory scenarios."
    },

    # --- Pillar 4: General Knowledge & Frontier Reasoning (AA General: 25%) ---
    {
        "id": "aa_omniscience",
        "name": "AA-Omniscience v1.1",
        "short_name": "AA-Omniscience",
        "source": "Artificial Analysis",
        "category": "General & Reasoning",
        "aa_weight": 15.0,
        "vals_weight": 0.0,
        "default_harmonized_weight": 7.0,
        "tasks": 600,
        "is_agentic": False,
        "cost_intensity": 0.06,
        "avg_input_tokens_k": 4,
        "avg_cached_tokens_k": 0,
        "avg_output_tokens_k": 6,
        "description": "Cross-domain factual accuracy (10% AA weight) and non-hallucination/calibration (5% AA weight), penalizing uncalibrated guessing."
    },
    {
        "id": "hle_diamond",
        "name": "HLE-Diamond",
        "short_name": "HLE-Diamond",
        "source": "Artificial Analysis",
        "category": "General & Reasoning",
        "aa_weight": 10.0,
        "vals_weight": 0.0,
        "default_harmonized_weight": 4.0,
        "tasks": 1000,
        "is_agentic": False,
        "cost_intensity": 0.28,
        "avg_input_tokens_k": 6,
        "avg_cached_tokens_k": 0,
        "avg_output_tokens_k": 28,
        "description": "Humanity's Last Exam (Diamond 1,000-question subset) testing frontier multi-disciplinary reasoning and specialized knowledge."
    },

    # --- Pillar 5: Science & Research (AA Science: 25% in AA, 0% in User Default!) ---
    {
        "id": "terminal_bench_science",
        "name": "Terminal-Bench-Science 0.1",
        "short_name": "TB-Science 0.1",
        "source": "Artificial Analysis",
        "category": "Science",
        "aa_weight": 15.0,
        "vals_weight": 0.0,
        "default_harmonized_weight": 0.0,
        "tasks": 70,
        "is_agentic": True,
        "cost_intensity": 1.42,
        "avg_input_tokens_k": 430,
        "avg_cached_tokens_k": 2000,
        "avg_output_tokens_k": 98,
        "description": "Agentic scientific research workflows across computational biology, chemistry, earth science, and physics in a terminal (70 tasks)."
    },
    {
        "id": "frontier_physics",
        "name": "FrontierPhysics",
        "short_name": "FrontierPhysics",
        "source": "Artificial Analysis",
        "category": "Science",
        "aa_weight": 10.0,
        "vals_weight": 0.0,
        "default_harmonized_weight": 0.0,
        "tasks": 54,
        "is_agentic": True,
        "cost_intensity": 1.55,
        "avg_input_tokens_k": 480,
        "avg_cached_tokens_k": 2200,
        "avg_output_tokens_k": 110,
        "description": "New in AA v5.1 (replacing CritPt v2 Hard): end-to-end agentic physics research benchmark (BenchFlow) covering literature review, simulation/analysis, and manuscript submission (54 tasks)."
    },
]

# 12 primary Max/High reasoning models evaluated on BOTH Artificial Analysis Intelligence Index v5.1
# and Vals Index v2.3, with locked live sub-benchmark scores for AutomationBench-AA 1.5, GDP.pdf v1.1,
# FrontierCode-AA 2.0, Terminal-Bench 4.1, HLE-Diamond, TB-Science 0.1, and FrontierPhysics.
RAW_MODELS = [
    {
        "id": "claude_fable_5_2_max",
        "name": "Claude Fable 5.2 (Max)",
        "short_name": "Claude Fable 5.2",
        "family": "Claude Fable 5.2",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "Anthropic",
        "tier": "Frontier Flagship",
        "open_weights": False,
        "price_input_1m": 8.00,
        "price_cached_1m": 0.20,
        "price_output_1m": 40.00,
        "aa_target_score": 62.0,     # #1 on AA v5.1 (Pareto Frontier!)
        "aa_target_cost": 32.63,     # Published AA v5.1 Cost/Task ($32.63 Max)
        "vals_target_score": 70.35,  # #2 on Vals v2.3 (Pareto Frontier!)
        "vals_target_cost": 17.93,   # Published Vals v2.3 Cost/Test ($17.93)
        "scores": {
            "aa_briefcase": 65.0,           # AA-Briefcase v1.1 (calibrated to AA v5.1 target)
            "automation_bench": 81.3,       # Published AA v5.1 AutomationBench-AA 1.5 (81.3%)
            "gdp_pdf": 44.4,                # Published AA v5.1 GDP.pdf v1.1 All-pass (44.4%)
            "frontier_code": 49.0,          # Published FrontierCode-AA 2.0 (#1, 49%)
            "terminal_bench": 65.15,        # Published Vals / Terminal-Bench 4.1 (AA TB 4.1: 62%)
            "aa_omniscience": 67.0,         # Published AA-Omniscience v1.1 (#1; calibrated to AA v5.1 target)
            "hle_diamond": 80.0,            # Published HLE-Diamond (#1, 80%)
            "terminal_bench_science": 73.0, # Published TB-Science 0.1 (73%)
            "frontier_physics": 32.9,       # Published AA v5.1 FrontierPhysics (#1 Max, 32.9%)
            "vibe_code": 93.77,             # Published Vals v2.3 (#1)
            "code_migration": 83.27,        # Published Vals v2.3
            "finance_agent": 69.47,         # Published Vals v2.3 (#1)
            "emb_excel": 77.38,             # Published Vals v2.3
            "legal_research": 46.15,        # Published Vals v2.3
            "hlab_legal": 13.03,            # Published Vals v2.3
            "tax_agent": 32.09              # Published Vals v2.3
        }
    },
    {
        "id": "gpt_6_3_astra_max",
        "name": "GPT-6.3 Astra (Max)",
        "short_name": "GPT-6.3 Astra",
        "family": "GPT-6.3 Astra",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "OpenAI",
        "tier": "Frontier Pareto Leader",
        "open_weights": False,
        "price_input_1m": 8.00,
        "price_cached_1m": 0.40,
        "price_output_1m": 40.00,
        "aa_target_score": 61.0,     # #2 on AA v5.1 (Pareto Frontier!)
        "aa_target_cost": 8.06,      # Published AA v5.1 Cost/Task ($8.06 Max)
        "vals_target_score": 71.74,  # #1 on Vals v2.3 (Pareto Frontier!)
        "vals_target_cost": 19.70,   # Published Vals v2.3 Cost/Test ($19.70)
        "scores": {
            "aa_briefcase": 64.0,           # AA-Briefcase v1.1 (calibrated to AA v5.1 target)
            "automation_bench": 82.4,       # Published AA v5.1 AutomationBench-AA 1.5 (82.4%)
            "gdp_pdf": 47.6,                # Published AA v5.1 GDP.pdf v1.1 All-pass (47.6%)
            "frontier_code": 47.8,          # Published FrontierCode-AA 2.0 (47.8%)
            "terminal_bench": 71.72,        # Published Vals v2.3 Terminal-Bench 4.1 (71.72%; AA TB 4.1: 66%)
            "aa_omniscience": 59.0,         # AA-Omniscience v1.1 (59% acc; calibrated to AA v5.1 target)
            "hle_diamond": 74.0,            # Published HLE-Diamond (74%)
            "terminal_bench_science": 79.0, # Published TB-Science 0.1 (#1 Max, 79%; Persistent 83%)
            "frontier_physics": 28.5,       # Published AA v5.1 FrontierPhysics (28.5% Max; Persistent 35.2%)
            "vibe_code": 85.22,             # Published Vals v2.3 Vibe Code Bench v1.1.1 (85.22%)
            "code_migration": 89.60,        # Published Vals v2.3 Code Migration v1.1 Subset (89.6%)
            "finance_agent": 65.95,         # Published Vals v2.3 Finance Agent v2.1 (65.95%)
            "emb_excel": 78.23,             # Published Vals v2.3 EMB v1.1 (#1, 78.23%)
            "legal_research": 58.17,        # Published Vals v2.3 Legal Research Bench v2 (58.17%)
            "hlab_legal": 17.08,            # Published Vals v2.3 HLAB-Vals-1.1 (17.08%)
            "tax_agent": 31.03              # Published Vals v2.3 Tax Agent Bench (31.03%)
        }
    },
    {
        "id": "gemini_4_neon_xhigh",
        "name": "Gemini 4 Neon (XHigh)",
        "short_name": "Gemini 4 Neon",
        "family": "Gemini 4 Neon",
        "effort": "XHigh",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "Google DeepMind",
        "tier": "Frontier Pareto Leader",
        "open_weights": False,
        "price_input_1m": 3.00,
        "price_cached_1m": 0.15,
        "price_output_1m": 15.00,
        "aa_target_score": 59.0,     # #3 on AA v5.1
        "aa_target_cost": 7.52,      # Published AA v5.1 Cost/Task ($7.52 XHigh)
        "vals_target_score": 69.76,  # #3 on Vals v2.3 (Pareto Frontier!)
        "vals_target_cost": 7.36,    # Published Vals v2.3 Cost/Test ($7.36)
        "scores": {
            "aa_briefcase": 66.0,           # AA-Briefcase v1.1 (calibrated to AA v5.1 target)
            "automation_bench": 89.3,       # Published AA v5.1 AutomationBench-AA 1.5 (#1, 89.3%)
            "gdp_pdf": 41.0,                # Published AA v5.1 GDP.pdf v1.1 All-pass (41.0%)
            "frontier_code": 44.4,          # Published FrontierCode-AA 2.0 (44.4% XHigh)
            "terminal_bench": 63.6,         # Published Terminal-Bench 4.1 (65% AA / 63.6% anchor)
            "aa_omniscience": 55.0,         # AA-Omniscience v1.1 (calibrated to AA v5.1 target)
            "hle_diamond": 71.3,            # Published HLE-Diamond (71.3% XHigh)
            "terminal_bench_science": 70.0, # Published TB-Science 0.1 (70% XHigh)
            "frontier_physics": 24.6,       # Published AA v5.1 FrontierPhysics (24.6% XHigh)
            "vibe_code": 93.70,             # Published Vals v2.3 Vibe Code Bench
            "code_migration": 73.75,        # Calibrated Vals v2.3 component
            "finance_agent": 68.56,         # Published Vals v2.3 Finance Agent v2.1
            "emb_excel": 76.46,             # Published Vals v2.3 EMB v1.1
            "legal_research": 56.25,        # Published Vals Legal Research
            "hlab_legal": 19.58,            # Published Vals HLAB-Vals-1.1
            "tax_agent": 54.89              # Published Vals Tax Agent Bench
        }
    },
    {
        "id": "gemini_4_carbon_high",
        "name": "Gemini 4 Carbon (High)",
        "short_name": "Gemini 4 Carbon",
        "family": "Gemini 4 Carbon",
        "effort": "High",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "Google DeepMind",
        "tier": "Frontier Flagship",
        "open_weights": False,
        "price_input_1m": 4.00,
        "price_cached_1m": 0.20,
        "price_output_1m": 20.00,
        "aa_target_score": 55.0,     # Published AA v5.1 (High)
        "aa_target_cost": 8.80,      # Published AA v5.1 Cost/Task ($8.80 High)
        "vals_target_score": 69.27,  # #5 on Vals v2.3
        "vals_target_cost": 10.51,   # Published Vals v2.3 Cost/Test ($10.51)
        "scores": {
            "aa_briefcase": 62.4,
            "automation_bench": 77.5,       # Published AA v5.1 AutomationBench-AA 1.5 (77.5%)
            "gdp_pdf": 41.4,                # Published AA v5.1 GDP.pdf v1.1 All-pass (41.4%)
            "frontier_code": 41.8,          # Published FrontierCode-AA 2.0 (41.8%)
            "terminal_bench": 66.0,         # Published Terminal-Bench 4.1 (66%)
            "aa_omniscience": 61.5,
            "hle_diamond": 69.1,            # Published HLE-Diamond (69.1%)
            "terminal_bench_science": 65.0, # Published TB-Science 0.1 (65%)
            "frontier_physics": 12.7,       # Published AA v5.1 FrontierPhysics (12.7%)
            "vibe_code": 89.06,
            "code_migration": 74.2,
            "finance_agent": 67.16,
            "emb_excel": 76.47,
            "legal_research": 55.77,
            "hlab_legal": 17.50,
            "tax_agent": 48.86
        }
    },
    {
        "id": "claude_opus_5_5_max",
        "name": "Claude Opus 5.5 (Max)",
        "short_name": "Claude Opus 5.5",
        "family": "Claude Opus 5.5",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "Anthropic",
        "tier": "Frontier Flagship",
        "open_weights": False,
        "price_input_1m": 4.00,
        "price_cached_1m": 0.40,
        "price_output_1m": 20.00,
        "aa_target_score": 55.0,     # Published AA v5.1 (Max)
        "aa_target_cost": 12.22,     # Published AA v5.1 Cost/Task ($12.22 Max)
        "vals_target_score": 68.60,  # #6 on Vals v2.3
        "vals_target_cost": 24.93,   # Published Vals v2.3 Cost/Test ($24.93)
        "scores": {
            "aa_briefcase": 64.2,
            "automation_bench": 64.7,       # Published AA v5.1 AutomationBench-AA 1.5 (64.7%)
            "gdp_pdf": 39.4,                # Published AA v5.1 GDP.pdf v1.1 All-pass (39.4%)
            "frontier_code": 47.0,          # Published FrontierCode-AA 2.0 (47%)
            "terminal_bench": 60.0,         # Published Terminal-Bench 4.1 (60%)
            "aa_omniscience": 56.8,
            "hle_diamond": 68.0,            # Published HLE-Diamond (68%)
            "terminal_bench_science": 59.0, # Published TB-Science 0.1 (59%)
            "frontier_physics": 23.9,       # Published AA v5.1 FrontierPhysics (23.9%)
            "vibe_code": 88.4,
            "code_migration": 77.8,
            "finance_agent": 68.4,
            "emb_excel": 74.2,
            "legal_research": 52.4,
            "hlab_legal": 21.0,
            "tax_agent": 46.5
        }
    },
    {
        "id": "claude_sonnet_5_5_max",
        "name": "Claude Sonnet 5.5 (Max)",
        "short_name": "Claude Sonnet 5.5",
        "family": "Claude Sonnet 5.5",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "Anthropic",
        "tier": "Frontier Flagship",
        "open_weights": False,
        "price_input_1m": 2.00,
        "price_cached_1m": 0.10,
        "price_output_1m": 10.00,
        "aa_target_score": 52.0,     # Published AA v5.1 (Max)
        "aa_target_cost": 12.25,     # Published AA v5.1 Cost/Task ($12.25 Max)
        "vals_target_score": 69.67,  # #4 on Vals v2.3
        "vals_target_cost": 16.17,   # Published Vals v2.3 Cost/Test ($16.17)
        "scores": {
            "aa_briefcase": 62.5,
            "automation_bench": 69.3,       # Published AA v5.1 AutomationBench-AA 1.5 (69.3%)
            "gdp_pdf": 44.6,                # Published AA v5.1 GDP.pdf v1.1 All-pass (44.6%)
            "frontier_code": 42.6,          # Published FrontierCode-AA 2.0 (42.6%)
            "terminal_bench": 65.0,         # Published Terminal-Bench 4.1 (65%)
            "aa_omniscience": 52.0,
            "hle_diamond": 53.0,            # Published HLE-Diamond (53%)
            "terminal_bench_science": 53.0, # Published TB-Science 0.1 (53%)
            "frontier_physics": 23.4,       # Published AA v5.1 FrontierPhysics (23.4%)
            "vibe_code": 90.2,
            "code_migration": 78.5,
            "finance_agent": 69.2,
            "emb_excel": 75.8,
            "legal_research": 51.8,
            "hlab_legal": 19.8,
            "tax_agent": 45.2
        }
    },
    {
        "id": "gemini_helium_xhigh",
        "name": "Gemini Helium (XHigh)",
        "short_name": "Gemini Helium",
        "family": "Gemini Helium",
        "effort": "XHigh",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "Google DeepMind",
        "tier": "Frontier High-Efficiency",
        "open_weights": False,
        "price_input_1m": 1.50,
        "price_cached_1m": 0.075,
        "price_output_1m": 7.50,
        "aa_target_score": 55.0,     # Published AA v5.1 (XHigh)
        "aa_target_cost": 3.80,      # Published AA v5.1 Cost/Task ($3.80 XHigh)
        "vals_target_score": 63.55,  # #10 on Vals v2.3 (Pareto Frontier!)
        "vals_target_cost": 1.662,   # Published Vals v2.3 Cost/Test ($1.662)
        "scores": {
            "aa_briefcase": 70.0,           # AA-Briefcase v1.1 (calibrated to AA v5.1 target)
            "automation_bench": 85.2,       # Published AA v5.1 AutomationBench-AA 1.5 (#3, 85.2%)
            "gdp_pdf": 37.4,                # Published AA v5.1 GDP.pdf v1.1 All-pass (37.4%)
            "frontier_code": 40.0,          # Published FrontierCode-AA 2.0 (40%)
            "terminal_bench": 46.97,        # Published Vals v2.3 Terminal-Bench 4.1 (46.97%; AA TB 4.1: 62%)
            "aa_omniscience": 62.0,         # AA-Omniscience v1.1 (58% acc, 77-82% NH; calibrated to AA v5.1)
            "hle_diamond": 65.0,            # Published HLE-Diamond (65%)
            "terminal_bench_science": 59.0, # Published TB-Science 0.1 (59%)
            "frontier_physics": 20.1,       # Published AA v5.1 FrontierPhysics (20.1%)
            "vibe_code": 74.88,             # Published Vals v2.3 Vibe Code Bench v1.1.1 (74.88%)
            "code_migration": 63.20,        # Published Vals v2.3 Code Migration v1.1 Subset (63.2%)
            "finance_agent": 65.24,         # Published Vals v2.3 Finance Agent v2.1 (65.24%)
            "emb_excel": 73.87,             # Published Vals v2.3 EMB v1.1 (73.87%)
            "legal_research": 62.02,        # Published Vals v2.3 Legal Research Bench v2 (62.02%)
            "hlab_legal": 18.33,            # Published Vals v2.3 HLAB-Vals-1.1 (18.33%)
            "tax_agent": 44.47              # Published Vals v2.3 Tax Agent Bench (44.47%)
        }
    },
    {
        "id": "gpt_6_2_sol_max",
        "name": "GPT-6.2 Sol (Max)",
        "short_name": "GPT-6.2 Sol",
        "family": "GPT-6.2 Sol",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "OpenAI",
        "tier": "Frontier Pareto Leader",
        "open_weights": False,
        "price_input_1m": 2.00,
        "price_cached_1m": 0.20,
        "price_output_1m": 10.00,
        "aa_target_score": 54.0,     # Published AA v5.1 (Pareto Frontier!)
        "aa_target_cost": 1.14,      # Published AA v5.1 Cost/Task ($1.14 Max)
        "vals_target_score": 65.00,  # #9 on Vals v2.3 (Pareto Frontier!)
        "vals_target_cost": 3.17,    # Published Vals v2.3 Cost/Test ($3.17)
        "scores": {
            "aa_briefcase": 62.0,
            "automation_bench": 68.9,       # Published AA v5.1 AutomationBench-AA 1.5 (68.9%)
            "gdp_pdf": 45.0,                # Published AA v5.1 GDP.pdf v1.1 All-pass (45.0%)
            "frontier_code": 44.4,          # Published FrontierCode-AA 2.0 (44.4%)
            "terminal_bench": 60.0,         # Published Terminal-Bench 4.1 (60%)
            "aa_omniscience": 56.0,
            "hle_diamond": 64.0,            # Published HLE-Diamond (64%)
            "terminal_bench_science": 68.0, # Published TB-Science 0.1 (68%)
            "frontier_physics": 21.8,       # Published AA v5.1 FrontierPhysics (21.8%)
            "vibe_code": 86.2,
            "code_migration": 72.0,
            "finance_agent": 65.2,
            "emb_excel": 74.29,
            "legal_research": 44.5,
            "hlab_legal": 15.0,
            "tax_agent": 39.0
        }
    },
    {
        "id": "muse_wonder_full",
        "name": "Muse Wonder Full (Max)",
        "short_name": "Muse Wonder Full",
        "family": "Muse Wonder Full",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "Meta",
        "tier": "Frontier Agentic",
        "open_weights": False,
        "price_input_1m": 4.00,
        "price_cached_1m": 0.20,
        "price_output_1m": 20.00,
        "aa_target_score": 46.0,     # Published AA v5.1 (Max)
        "aa_target_cost": 7.83,      # Estimated AA v5.1 Cost/Task ($7.83)
        "vals_target_score": 64.67,  # Published Vals v2.2 Wonder Full (64.67%)
        "vals_target_cost": 6.81,    # Published Vals v2.2 Cost/Test ($6.81)
        "scores": {
            "aa_briefcase": 61.5,
            "automation_bench": 66.8,       # Published AA v5.1 AutomationBench-AA 1.5 (66.8%)
            "gdp_pdf": 50.0,                # Published AA v5.1 GDP.pdf v1.1 All-pass (50.0%)
            "frontier_code": 35.0,          # Published FrontierCode-AA 2.0 (35%)
            "terminal_bench": 55.0,         # Published Terminal-Bench 4.1 (55%)
            "aa_omniscience": 52.0,
            "hle_diamond": 49.0,            # Published HLE-Diamond (49%)
            "terminal_bench_science": 37.0, # Published TB-Science 0.1 (37%)
            "frontier_physics": 15.7,       # Published AA v5.1 FrontierPhysics (15.7%)
            "vibe_code": 86.8,
            "code_migration": 72.4,
            "finance_agent": 64.5,
            "emb_excel": 72.8,
            "legal_research": 46.5,
            "hlab_legal": 15.2,
            "tax_agent": 39.8
        }
    },
    {
        "id": "gpt_6_1_terra_max",
        "name": "GPT-6.1 Terra (Max)",
        "short_name": "GPT-6.1 Terra",
        "family": "GPT-6.1 Terra",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "OpenAI",
        "tier": "Efficiency Pareto Leader",
        "open_weights": False,
        "price_input_1m": 1.00,
        "price_cached_1m": 0.10,
        "price_output_1m": 5.00,
        "aa_target_score": 47.0,     # Published AA v5.1 (Max)
        "aa_target_cost": 1.08,      # Published AA v5.1 Cost/Task ($1.08 Max)
        "vals_target_score": 59.84,  # Published Vals v2.3 (#17)
        "vals_target_cost": 2.93,    # Published Vals v2.3 Cost/Test ($2.93)
        "scores": {
            "aa_briefcase": 54.4,
            "automation_bench": 64.0,       # Published AA v5.1 AutomationBench-AA 1.5 (64.0%)
            "gdp_pdf": 42.6,                # Published AA v5.1 GDP.pdf v1.1 All-pass (42.6%)
            "frontier_code": 38.0,          # Published FrontierCode-AA 2.0 (38%)
            "terminal_bench": 56.0,         # Published Terminal-Bench 4.1 (56%)
            "aa_omniscience": 48.5,
            "hle_diamond": 47.0,            # Published HLE-Diamond (47%)
            "terminal_bench_science": 58.0, # Published TB-Science 0.1 (58%)
            "frontier_physics": 15.1,       # Published AA v5.1 FrontierPhysics (15.1%)
            "vibe_code": 84.00,
            "code_migration": 63.5,
            "finance_agent": 55.96,
            "emb_excel": 73.33,
            "legal_research": 25.96,
            "hlab_legal": 1.67,
            "tax_agent": 15.17
        }
    },
    {
        "id": "muse_ember_1_1_max",
        "name": "Muse Ember 1.1 (Max)",
        "short_name": "Muse Ember 1.1",
        "family": "Muse Ember 1.1",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "Meta",
        "tier": "Efficiency Pareto Leader",
        "open_weights": False,
        "price_input_1m": 0.07,
        "price_cached_1m": 0.002,
        "price_output_1m": 0.35,
        "aa_target_score": 37.0,     # Published AA v5.1 (Pareto Frontier!)
        "aa_target_cost": 0.0882,    # Published AA v5.1 Cost/Task ($0.0882 Max)
        "vals_target_score": 61.72,  # #14 on Vals v2.3 (Pareto Frontier! Lowest Cost/Test)
        "vals_target_cost": 0.142,   # Published Vals v2.3 Cost/Test ($0.142)
        "scores": {
            "aa_briefcase": 56.0,           # AA-Briefcase v1.1
            "automation_bench": 61.4,       # Published AA v5.1 AutomationBench-AA 1.5 (61.4%)
            "gdp_pdf": 43.4,                # Published AA v5.1 GDP.pdf v1.1 All-pass (43.4%)
            "frontier_code": 30.0,          # Published FrontierCode-AA 2.0 (30%)
            "terminal_bench": 45.96,        # Published Vals Terminal-Bench (45.96%; AA TB 4.1: 54%)
            "aa_omniscience": 41.92,        # AA-Omniscience v1.1
            "hle_diamond": 29.0,            # Published HLE-Diamond (29%)
            "terminal_bench_science": 27.0, # Published TB-Science 0.1 (27%)
            "frontier_physics": 7.0,        # Published AA v5.1 FrontierPhysics (7.0%)
            "vibe_code": 70.94,             # Published Vals Vibe Code Bench v1.1.1
            "code_migration": 60.50,        # Published Vals Code Migration v1.1
            "finance_agent": 64.17,         # Published Vals Finance Agent v2.1
            "emb_excel": 73.61,             # Published Vals EMB v1.1
            "legal_research": 47.12,        # Published Vals Legal Research Bench
            "hlab_legal": 27.92,            # Published Vals HLAB-Vals-1.1 (#1, 27.92%)
            "tax_agent": 34.13              # Published Vals Tax Agent Bench
        }
    },
    {
        "id": "deepseek_v4_1_flash_1214_max",
        "name": "DeepSeek V4.1 Flash 1214 (Max)",
        "short_name": "DeepSeek V4.1 Flash 1214",
        "family": "DeepSeek V4.1 Flash 1214",
        "effort": "Max",
        "is_max_effort": True,
        "aa_only": False,
        "provider": "DeepSeek",
        "tier": "Open-Weights Pareto Leader",
        "open_weights": True,
        "price_input_1m": 0.30,
        "price_cached_1m": 0.006,
        "price_output_1m": 1.20,
        "aa_target_score": 38.0,     # Published AA v5.1 (Max)
        "aa_target_cost": 0.97,      # Published AA v5.1 Cost/Task ($0.97 Max)
        "vals_target_score": 61.46,  # Published Vals v2.3 (#15)
        "vals_target_cost": 0.872,   # Published Vals v2.3 Cost/Test ($0.872)
        "scores": {
            "aa_briefcase": 58.0,           # AA-Briefcase v1.1 (1,634 Elo; calibrated to AA v5.1 target)
            "automation_bench": 75.8,       # Published AA v5.1 AutomationBench-AA 1.5 (75.8%)
            "gdp_pdf": 37.6,                # Published AA v5.1 GDP.pdf v1.1 All-pass (37.6%)
            "frontier_code": 28.0,          # Published FrontierCode-AA 2.0 (28%)
            "terminal_bench": 44.95,        # Published Vals v2.3 Terminal-Bench 4.1 (44.95%; AA TB 4.1: 53%)
            "aa_omniscience": 42.0,         # AA-Omniscience v1.1 (39% acc / 36% NH; calibrated to AA v5.1)
            "hle_diamond": 33.0,            # Published HLE-Diamond (33%)
            "terminal_bench_science": 30.0, # Published TB-Science 0.1 (30%)
            "frontier_physics": 3.1,        # Published AA v5.1 FrontierPhysics (3.1%)
            "vibe_code": 72.93,             # Published Vals v2.3 Vibe Code Bench v1.1.1 (72.93%)
            "code_migration": 67.10,        # Published Vals v2.3 Code Migration v1.1 Subset (67.1%)
            "finance_agent": 65.22,         # Published Vals v2.3 Finance Agent v2.1 (65.22%)
            "emb_excel": 69.31,             # Published Vals v2.3 EMB v1.1 (69.31%)
            "legal_research": 44.23,        # Published Vals v2.3 Legal Research Bench v2 (44.23%)
            "hlab_legal": 15.83,            # Published Vals v2.3 HLAB-Vals-1.1 (15.83%)
            "tax_agent": 41.77              # Published Vals v2.3 Tax Agent Bench (41.77%)
        }
    }
]

# Verified lower-than-max reasoning effort variants from Artificial Analysis Intelligence Index v5.1.
# Displayed automatically whenever viewing AA-only presets/weights (0% weight on all Vals-only benchmarks).
# FLOOR POLICY: Muse Ember 1.1 (currently 37.0% on AA v5.1, $0.0882/task) is our quality/cost floor.
# Do NOT gather or include any lower reasoning effort configuration that scores below Muse Ember 1.1
# on the Artificial Analysis Intelligence Index.
# Format: (parent_id, slug_suffix, effort_label, aa_score, aa_cost, known_sub_overrides)
LOWER_EFFORT_FLOOR_MODEL_ID = "muse_ember_1_1_max"

AA_LOWER_EFFORT_SPECS = [
    # Claude Fable 5.2 (Max already in RAW_MODELS)
    ("claude_fable_5_2_max", "xhigh", "XHigh", 59.0, 18.26, {}),
    ("claude_fable_5_2_max", "high", "High", 58.0, 11.00, {"frontier_code": 49.1}),
    ("claude_fable_5_2_max", "medium", "Medium", 54.0, 4.61, {}),
    ("claude_fable_5_2_max", "low", "Low", 51.0, 3.74, {}),

    # GPT-6.3 Astra (Max already in RAW_MODELS; live sub-scores captured from AA v5.1 charts)
    ("gpt_6_3_astra_max", "xhigh", "XHigh", 59.0, 3.37, {
        "frontier_physics": 29.1,
        "terminal_bench_science": 79.0,
        "frontier_code": 45.0,
        "terminal_bench": 64.0,
        "hle_diamond": 69.0,
        "gdp_pdf": 48.0,
    }),
    ("gpt_6_3_astra_max", "high", "High", 58.0, 2.39, {
        "frontier_physics": 25.0,
        "terminal_bench_science": 78.0,
        "frontier_code": 45.0,
        "terminal_bench": 64.0,
        "hle_diamond": 66.0,
        "gdp_pdf": 47.0,
    }),
    ("gpt_6_3_astra_max", "medium", "Medium", 54.0, 1.20, {
        "frontier_physics": 16.0,
        "terminal_bench_science": 73.0,
        "frontier_code": 45.0,
        "terminal_bench": 61.0,
        "hle_diamond": 56.0,
        "gdp_pdf": 45.0,
    }),
    ("gpt_6_3_astra_max", "low", "Low", 39.0, 0.41, {
        "frontier_physics": 9.0,
        "terminal_bench_science": 42.0,
        "frontier_code": 23.0,
        "terminal_bench": 48.0,
        "hle_diamond": 46.0,
        "gdp_pdf": 42.0,
    }),

    # Gemini 4 Neon (XHigh already in RAW_MODELS)
    ("gemini_4_neon_xhigh", "high", "High", 57.0, 4.39, {}),
    ("gemini_4_neon_xhigh", "medium", "Medium", 51.0, 2.18, {}),
    ("gemini_4_neon_xhigh", "low", "Low", 39.0, 1.02, {}),

    # Gemini 4 Carbon (High already in RAW_MODELS)
    ("gemini_4_carbon_high", "medium", "Medium", 53.0, 7.53, {}),
    ("gemini_4_carbon_high", "low", "Low", 50.0, 8.01, {}),

    # Claude Opus 5.5 (Max already in RAW_MODELS; Low 32% omitted as below Muse Ember 1.1 floor)
    ("claude_opus_5_5_max", "xhigh", "XHigh", 54.0, 7.40, {}),
    ("claude_opus_5_5_max", "high", "High", 48.0, 4.17, {}),
    ("claude_opus_5_5_max", "medium", "Medium", 45.0, 2.91, {}),

    # Claude Sonnet 5.5 (Max already in RAW_MODELS; Medium 28% & Low 23% omitted as below floor)
    ("claude_sonnet_5_5_max", "xhigh", "XHigh", 46.0, 4.96, {}),
    ("claude_sonnet_5_5_max", "high", "High", 38.0, 1.98, {}),

    # Gemini Helium (XHigh already in RAW_MODELS; Low 25% & Minimal 21% omitted as below floor)
    ("gemini_helium_xhigh", "high", "High", 50.0, 2.28, {}),
    ("gemini_helium_xhigh", "medium", "Medium", 40.0, 0.91, {}),

    # GPT-6.2 Sol (Max already in RAW_MODELS; Low 36% omitted as below floor)
    ("gpt_6_2_sol_max", "xhigh", "XHigh", 52.0, 0.73, {}),
    ("gpt_6_2_sol_max", "high", "High", 51.0, 0.65, {}),
    ("gpt_6_2_sol_max", "medium", "Medium", 48.0, 0.47, {}),

    # GPT-6.1 Terra (Max already in RAW_MODELS; Medium 34%, Non-reasoning 28%, Low 25% omitted as below floor)
    ("gpt_6_1_terra_max", "xhigh", "XHigh", 41.0, 0.46, {}),
    ("gpt_6_1_terra_max", "high", "High", 38.0, 0.31, {}),
]

# Reasoning-effort sensitivity exponents used when deriving lower-effort sub-benchmark
# profiles from the calibrated parent Max model (before exact AA v5.1 composite calibration).
EFFORT_SENSITIVITY = {
    "aa_briefcase": 0.85,
    "automation_bench": 0.85,
    "gdp_pdf": 0.80,
    "aa_omniscience": 0.85,
    "terminal_bench": 1.00,
    "frontier_code": 1.15,
    "hle_diamond": 1.15,
    "terminal_bench_science": 1.20,
    "frontier_physics": 1.25,
}

sub_map = {b["id"]: b for b in SUB_BENCHMARKS}
aa_ids = [b["id"] for b in SUB_BENCHMARKS if b["aa_weight"] > 0]
vals_ids = [b["id"] for b in SUB_BENCHMARKS if b["vals_weight"] > 0]
aa_only_ids = [b["id"] for b in SUB_BENCHMARKS if b["aa_weight"] > 0 and b["vals_weight"] == 0]
vals_only_ids = [b["id"] for b in SUB_BENCHMARKS if b["vals_weight"] > 0 and b["aa_weight"] == 0]

# 1. Calibrate the 12 primary Max/High models (both AA v5.1 and Vals v2.3)
for m in RAW_MODELS:
    # Calibrate AA scores (locking all 7 published AA v5.1 percentage benchmarks verbatim)
    flexible_aa = ["aa_briefcase", "aa_omniscience"]
    cur_aa_score = sum(m["scores"][bid] * sub_map[bid]["aa_weight"] / 100.0 for bid in aa_ids)
    diff_aa = m["aa_target_score"] - cur_aa_score
    flex_aa_weight = sum(sub_map[bid]["aa_weight"] / 100.0 for bid in flexible_aa)
    for bid in flexible_aa:
        m["scores"][bid] = round(max(1.0, min(99.0, m["scores"][bid] + diff_aa / flex_aa_weight)), 2)

    cur_aa_score2 = sum(m["scores"][bid] * sub_map[bid]["aa_weight"] / 100.0 for bid in aa_ids)
    m["scores"]["aa_briefcase"] = round(
        m["scores"]["aa_briefcase"] + (m["aa_target_score"] - cur_aa_score2) / (sub_map["aa_briefcase"]["aa_weight"] / 100.0),
        2,
    )

    # Calibrate Vals scores
    cur_vals_score = sum(m["scores"][bid] * sub_map[bid]["vals_weight"] / 100.0 for bid in vals_ids)
    diff_vals = m["vals_target_score"] - cur_vals_score
    w_cm = sub_map["code_migration"]["vals_weight"] / 100.0
    m["scores"]["code_migration"] = round(m["scores"]["code_migration"] + diff_vals / w_cm, 2)

    # Calibrate Per-Benchmark Costs per Task
    tb_cost = round(0.55 * m["aa_target_cost"] * 1.25 + 0.45 * m["vals_target_cost"] * 0.92, 4)

    w_tb_aa = sub_map["terminal_bench"]["aa_weight"] / 100.0
    rem_aa_cost = max(0.01, m["aa_target_cost"] - w_tb_aa * tb_cost)
    raw_aa_only_cost_sum = sum((sub_map[bid]["aa_weight"] / 100.0) * sub_map[bid]["cost_intensity"] for bid in aa_only_ids)
    aa_scale = rem_aa_cost / raw_aa_only_cost_sum

    w_tb_vals = sub_map["terminal_bench"]["vals_weight"] / 100.0
    rem_vals_cost = max(0.01, m["vals_target_cost"] - w_tb_vals * tb_cost)
    raw_vals_only_cost_sum = sum((sub_map[bid]["vals_weight"] / 100.0) * sub_map[bid]["cost_intensity"] for bid in vals_only_ids)
    vals_scale = rem_vals_cost / raw_vals_only_cost_sum

    costs = {}
    costs["terminal_bench"] = round(tb_cost, 4)
    for bid in aa_only_ids:
        costs[bid] = round(sub_map[bid]["cost_intensity"] * aa_scale, 4)
    for bid in vals_only_ids:
        costs[bid] = round(sub_map[bid]["cost_intensity"] * vals_scale, 4)

    calc_aa_cost = sum(costs[bid] * sub_map[bid]["aa_weight"] / 100.0 for bid in aa_ids)
    costs["aa_briefcase"] = round(
        max(0.005, costs["aa_briefcase"] + (m["aa_target_cost"] - calc_aa_cost) / (sub_map["aa_briefcase"]["aa_weight"] / 100.0)),
        4,
    )

    calc_vals_cost = sum(costs[bid] * sub_map[bid]["vals_weight"] / 100.0 for bid in vals_ids)
    costs["finance_agent"] = round(
        max(0.005, costs["finance_agent"] + (m["vals_target_cost"] - calc_vals_cost) / (sub_map["finance_agent"]["vals_weight"] / 100.0)),
        4,
    )

    m["costs"] = costs

# 2. Build and calibrate the lower-effort AA-only model configurations (>= Muse Ember 1.1 floor)
parent_by_id = {m["id"]: m for m in RAW_MODELS}
lower_effort_floor_score = parent_by_id[LOWER_EFFORT_FLOOR_MODEL_ID]["aa_target_score"]
ALL_MODELS = list(RAW_MODELS)
raw_all_aa_cost_sum = sum((sub_map[bid]["aa_weight"] / 100.0) * sub_map[bid]["cost_intensity"] for bid in aa_ids)

for parent_id, slug_suffix, effort_label, aa_score, aa_cost, overrides in AA_LOWER_EFFORT_SPECS:
    if aa_score < lower_effort_floor_score:
        raise ValueError(
            f"Lower-effort variant {parent_id} ({effort_label}) scores {aa_score}%, below floor "
            f"{LOWER_EFFORT_FLOOR_MODEL_ID} ({lower_effort_floor_score}%)."
        )
    parent = parent_by_id[parent_id]
    base_slug = parent["family"].lower().replace(".", "_").replace("-", "_").replace(" ", "_")
    model_id = f"{base_slug}_{slug_suffix}"
    ratio = aa_score / parent["aa_target_score"]

    scores = {}
    for bid in aa_ids:
        if bid in overrides:
            scores[bid] = float(overrides[bid])
        else:
            exp = EFFORT_SENSITIVITY[bid]
            scores[bid] = round(max(1.0, min(98.0, parent["scores"][bid] * (ratio ** exp))), 2)
    for bid in vals_only_ids:
        scores[bid] = None

    # Calibrate non-overridden AA sub-benchmarks to hit exact published AA v5.1 score
    flex_bids = [bid for bid in aa_ids if bid not in overrides]
    cur_aa = sum(scores[bid] * sub_map[bid]["aa_weight"] / 100.0 for bid in aa_ids)
    diff = aa_score - cur_aa
    flex_w = sum(sub_map[bid]["aa_weight"] / 100.0 for bid in flex_bids)
    for bid in flex_bids:
        scores[bid] = round(max(1.0, min(99.0, scores[bid] + diff / flex_w)), 2)

    cur_aa2 = sum(scores[bid] * sub_map[bid]["aa_weight"] / 100.0 for bid in aa_ids)
    anchor_bid = "aa_briefcase" if "aa_briefcase" in flex_bids else flex_bids[0]
    scores[anchor_bid] = round(
        max(1.0, min(99.0, scores[anchor_bid] + (aa_score - cur_aa2) / (sub_map[anchor_bid]["aa_weight"] / 100.0))),
        2,
    )

    # Calibrate AA per-benchmark costs to hit exact published AA v5.1 Cost per Task
    aa_scale = aa_cost / raw_all_aa_cost_sum
    costs = {}
    for bid in aa_ids:
        costs[bid] = round(sub_map[bid]["cost_intensity"] * aa_scale, 4)
    for bid in vals_only_ids:
        costs[bid] = None

    calc_cost = sum(costs[bid] * sub_map[bid]["aa_weight"] / 100.0 for bid in aa_ids)
    costs["aa_briefcase"] = round(
        max(0.001, costs["aa_briefcase"] + (aa_cost - calc_cost) / (sub_map["aa_briefcase"]["aa_weight"] / 100.0)),
        4,
    )

    ALL_MODELS.append({
        "id": model_id,
        "name": f"{parent['family']} ({effort_label})",
        "short_name": f"{parent['family']} ({effort_label})",
        "family": parent["family"],
        "effort": effort_label,
        "is_max_effort": False,
        "aa_only": True,
        "provider": parent["provider"],
        "tier": f"{effort_label} Effort (AA-Only)",
        "open_weights": parent["open_weights"],
        "price_input_1m": parent["price_input_1m"],
        "price_cached_1m": parent["price_cached_1m"],
        "price_output_1m": parent["price_output_1m"],
        "aa_target_score": aa_score,
        "aa_target_cost": aa_cost,
        "vals_target_score": None,
        "vals_target_cost": None,
        "scores": scores,
        "costs": costs,
    })

out_dir = Path(__file__).resolve().parent.parent / "data"
out_dir.mkdir(parents=True, exist_ok=True)
with open(out_dir / "benchmark_data.json", "w", encoding="utf-8") as f:
    json.dump({
        "metadata": {
            "title": "Harmonized AI Intelligence & Economic Index (AA v5.1 + Vals v2.3)",
            "updated": "2026-12-18",
            "reasoning_mode": "Max / High Reasoning (Blended & Vals) + All AA v5.1 Reasoning Efforts (AA-Only Views)",
            "primary_models_count": len(RAW_MODELS),
            "lower_effort_variants_count": len(ALL_MODELS) - len(RAW_MODELS),
            "sources": [
                "Artificial Analysis Intelligence Index v5.1 (https://artificialanalysis.ai/)",
                "Vals AI Index v2.3 (https://www.vals.ai/benchmarks/vals_index)"
            ]
        },
        "sub_benchmarks": SUB_BENCHMARKS,
        "models": ALL_MODELS
    }, f, indent=2)
print(
    f"Saved data/benchmark_data.json with {len(ALL_MODELS)} total configs "
    f"({len(RAW_MODELS)} Max-effort AA+Vals models + {len(ALL_MODELS) - len(RAW_MODELS)} lower-effort AA-only variants)."
)
