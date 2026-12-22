# Updating & Maintaining the Harmonized AI Benchmark

This document explains how to keep the **Harmonized AI Intelligence & Economic Index** (`AA Intelligence Index + Vals Index`) up to date when new frontier models launch or when either source benchmark updates its methodology.

---

## 1. Architecture Overview

All data and calibration logic flow from a single source of truth:

1. **[`scripts/build_dataset.py`](scripts/build_dataset.py)** — Single source of truth defining:
   - `SUB_BENCHMARKS`: The 16 sub-benchmarks across Artificial Analysis v5.1 (9 sub-benchmarks) and Vals Index v2.3 (8 sub-benchmarks, sharing `Terminal-Bench 4.1`), including their official weights, task counts, and per-task token intensity profiles (`cost_intensity`).
   - `RAW_MODELS` & `AA_LOWER_EFFORT_SPECS`: The 12 primary evaluated models (standardized at **Max / High reasoning effort** across both AA v5.1 and Vals v2.3) plus 25 lower-than-max reasoning effort variants from Artificial Analysis v5.1 (automatically displayed whenever viewing AA-only presets such as `Official AA v5.1` or `AA (No-Sci)`, and excluded on blended/Vals views where only Max effort is available). **Floor Policy:** `Muse Ember 1.1` (37.0% on AA v5.1, $0.0882/task) is our current quality/cost floor—do not collect or record lower reasoning effort configs that score below Muse Ember 1.1.
   - Automatic calibration logic that ensures setting weights to `Official AA v5.1` or `Official Vals v2.3` reproduces the exact published composite scores and per-task costs.
2. **[`data/benchmark_data.json`](data/benchmark_data.json)** — Generated JSON artifact consumed by the CLI and synced into the HTML dashboard.
3. **[`index.html`](index.html)** — Standalone interactive Pareto Frontier & Custom Weight Explorer web app.
4. **[`scripts/calculate_benchmark.py`](scripts/calculate_benchmark.py)** — CLI calculator and CSV exporter.
5. **[`scripts/test_pareto_frontiers.py`](scripts/test_pareto_frontiers.py)** — Automated regression test suite verifying that official presets match source scores, costs, and Pareto frontiers.
6. **[`scripts/update_all.py`](scripts/update_all.py)** — One-click pipeline that runs `build_dataset.py`, injects the updated JSON arrays into `index.html`, exports `data/harmonized_leaderboard.csv`, and executes `test_pareto_frontiers.py`.

---

## 2. Where to Gather Updated Data

When checking for new models or updated scores, always collect **Max / High Reasoning Effort** numbers from both sources so the comparison remains apples-to-apples:

### Source A: Artificial Analysis Intelligence Index
- **Primary URLs**:
  - Overview & Pareto Chart (`Intelligence vs. Cost to Run`): `https://artificialanalysis.ai/`
  - Intelligence Index Evaluation Page: `https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index`
  - Model Leaderboard: `https://artificialanalysis.ai/leaderboards/models`
- **What to record for each model (at Max / High Reasoning)**:
  1. **Intelligence Index Score** (`aa_target_score`, 0–100 scale).
  2. **Cost per Task** (`aa_target_cost` in USD): Look at the *"Intelligence vs. Cost to Run"* chart or *"Cost per Intelligence Index Task"* metric on Artificial Analysis (`v5.1`).
  3. **API Pricing per 1M Tokens**: Input (`price_input_1m`), Cached Input (`price_cached_1m`), and Output (`price_output_1m`).
  4. **Published Sub-Benchmark Scores** (when available): `FrontierCode-AA 2.0`, `Terminal-Bench 4.1`, `HLE-Diamond`, `Terminal-Bench-Science 0.1`, `FrontierPhysics`, `AA-Briefcase v1.1`, `AutomationBench-AA 1.5`, `GDP.pdf v1.1`, `AA-Omniscience v1.1`.
  5. **Lower Reasoning Effort Variants (`AA_LOWER_EFFORT_SPECS`)**: Also record lower reasoning effort levels (`XHigh`, `High`, `Medium`, `Low`, etc.) from AA that have both a published AA Intelligence Index score and a published Cost per Task — **only if their AA score is greater than or equal to our floor model, `Muse Ember 1.1` (currently 37.0%)**. Skip any reasoning level scoring below Muse Ember 1.1 since Ember is already cheap enough that lower-scoring variants are never worth selecting.

### Source B: Vals Index
- **Primary URLs**:
  - Vals Index Leaderboard & Pareto Chart: `https://www.vals.ai/benchmarks/vals_index`
  - Component Benchmarks (`Finance Agent`, `EMB Excel`, `Terminal-Bench`, `Vibe Code`, `Code Migration`, `Legal Research`, `HLAB`, `Tax Agent`): `https://www.vals.ai/benchmarks`
- **What to record for each model**:
  1. **Vals Index Overall Accuracy (%)** (`vals_target_score`, e.g. `70.36`).
  2. **Vals Index Average Cost per Test ($)** (`vals_target_cost`, e.g. `10.51`).
  3. **Component Benchmark Scores (%)**: Record any individual component scores shown on the Vals model breakdown page (`vibe_code`, `code_migration`, `finance_agent`, `emb_excel`, `legal_research`, `hlab_legal`, `tax_agent`).

> **Handling Models Tested on Only One Suite:**
> Occasionally a newly released model appears on Vals Index before Artificial Analysis (or vice versa), or uses estimated API pricing (e.g., `Muse Wonder Full`). In `build_dataset.py`, provide the known suite's exact target score/cost and estimate the missing target using the shared `Terminal-Bench 4.1` anchor and peer ratio until the second benchmark publishes official numbers.

---

## 3. Step-by-Step: Adding or Updating a Model

### Step 1: Edit `scripts/build_dataset.py`
Open [`scripts/build_dataset.py`](scripts/build_dataset.py) and add or update the dictionary inside `RAW_MODELS`:

```python
    {
        "id": "model_slug_max",
        "name": "Model Name (Max)",
        "short_name": "Model Short Name",
        "provider": "Provider Name",
        "tier": "Frontier Flagship",
        "open_weights": False,  # True for open-weights models
        "price_input_1m": 2.00,
        "price_cached_1m": 0.20,
        "price_output_1m": 10.00,
        "aa_target_score": 56.5,
        "aa_target_cost": 4.20,
        "vals_target_score": 68.40,
        "vals_target_cost": 9.80,
        "raw_scores": {
            "aa_briefcase": 62.0,
            "automation_bench": 67.0,
            "gdp_pdf": 68.5,
            "frontier_code": 41.0,
            "terminal_bench": 68.0,
            "aa_omniscience": 56.0,
            "hle_diamond": 58.0,
            "terminal_bench_science": 50.0,
            "frontier_physics": 20.0,
            "vibe_code": 87.5,
            "code_migration": 71.0,
            "finance_agent": 65.5,
            "emb_excel": 73.0,
            "legal_research": 50.0,
            "hlab_legal": 16.5,
            "tax_agent": 43.0,
        },
    }
```

*Note on Automatic Calibration*: You do **not** need `raw_scores` to sum to `aa_target_score` or `vals_target_score` manually. When `build_dataset.py` runs, it locks all 7 published AA v5.1 percentage benchmarks (`automation_bench`, `gdp_pdf`, `frontier_code`, `terminal_bench`, `hle_diamond`, `terminal_bench_science`, `frontier_physics`) and automatically calibrates `aa_briefcase` and `aa_omniscience` so the weighted averages match `aa_target_score` and `vals_target_score` to 2 decimal places, while calibrating per-task sub-benchmark costs to match `aa_target_cost` and `vals_target_cost`!

### Step 2: Update Expected Pareto Frontiers in `scripts/test_pareto_frontiers.py` (If Frontier Changed)
If the new model sits on the Pareto frontier for Artificial Analysis, Vals Index, or the Harmonized preset, update `expected_aa_pareto`, `expected_vals_pareto`, or `expected_harm_pareto` in [`scripts/test_pareto_frontiers.py`](scripts/test_pareto_frontiers.py).

### Step 3: Run the One-Click Update Pipeline
From the workspace root, run:

```powershell
python scripts/update_all.py
```

This single command:
1. Executes `scripts/build_dataset.py` to regenerate `data/benchmark_data.json`.
2. Injects the updated `SUB_BENCHMARKS` and `MODELS` arrays directly into `index.html`.
3. Exports the updated leaderboard to `data/harmonized_leaderboard.csv`.
4. Runs `scripts/test_pareto_frontiers.py` to verify all scores, costs, and Pareto frontiers.

---

## 4. Handling Major Benchmark Version Bumps (e.g., AA v5.1 or Vals v2.3)

If Artificial Analysis or Vals.ai adds, removes, or re-weights sub-benchmarks:
1. Update the `SUB_BENCHMARKS` list in [`scripts/build_dataset.py`](scripts/build_dataset.py):
   - Adjust `aa_weight` (must sum to `100.0`), `vals_weight` (must sum to `100.0`), and `default_harmonized_weight` (must sum to `100.0`).
   - If a new sub-benchmark is added, assign its `category` (`Knowledge Work`, `Coding`, `Finance, Legal & Tax`, `General & Reasoning`, or `Science`) and estimate its `cost_intensity` (typically `1.0–1.6` for multi-turn agentic tool-use benchmarks, or `0.06–0.30` for single-turn QA benchmarks).
2. Add the new sub-benchmark key to each model's `raw_scores` in `RAW_MODELS`.
3. Run `python scripts/update_all.py` to propagate the new schema into `data/benchmark_data.json` and `index.html`.
