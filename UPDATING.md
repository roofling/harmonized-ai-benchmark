# Updating & Maintaining the Harmonized AI Benchmark

This document explains how to keep the **Harmonized AI Intelligence & Economic Index** (`AA Intelligence Index + Vals Index`) up to date when new frontier models launch or when either source benchmark updates its methodology.

---

## 1. Architecture Overview

All data and calibration logic flow from a single source of truth:

1. **[`scripts/build_dataset.py`](scripts/build_dataset.py)** — Single source of truth defining:
   - `SUB_BENCHMARKS`: The 16 sub-benchmarks across Artificial Analysis v5.1.1 (9 sub-benchmarks) and Vals Index v2.3 (8 sub-benchmarks, sharing `Terminal-Bench 4.1`), including their official weights, task counts, and per-task token intensity profiles (`cost_intensity`).
   - `RAW_MODELS` & `AA_ALT_EFFORT_SPECS`: The 12 primary evaluated models (strictly matched to the **exact reasoning effort evaluated by Vals Index** for each model — currently 6 Max, 1 XHigh, 5 High — so AA+Vals comparisons are apples-to-apples) plus 30 additional reasoning effort variants from Artificial Analysis v5.1.1 (both higher efforts like `Max`/`XHigh` for models evaluated at `High` on Vals, and lower efforts). These additional AA-only efforts are automatically displayed whenever viewing AA-only presets such as `Official AA v5.1.1` or `AA (No-Sci)`, and excluded on blended/Vals views where only the Vals-matched setting is available. **Floor Policy:** `Muse Ember 1.1` (37.0% on AA v5.1.1, $0.0932/task) is our current quality/cost floor—do not collect or record alternate reasoning effort configs that score below Muse Ember 1.1.
   - Automatic calibration logic that ensures setting weights to `Official AA v5.1.1` or `Official Vals v2.3` reproduces the exact published composite scores and per-task costs.
2. **[`data/benchmark_data.json`](data/benchmark_data.json)** — Generated JSON artifact consumed by the CLI and synced into the HTML dashboard.
3. **[`index.html`](index.html)** — Standalone interactive Pareto Frontier & Custom Weight Explorer web app.
4. **[`scripts/calculate_benchmark.py`](scripts/calculate_benchmark.py)** — CLI calculator and CSV exporter.
5. **[`scripts/test_pareto_frontiers.py`](scripts/test_pareto_frontiers.py)** — Automated regression test suite verifying that official presets match source scores, costs, Vals effort alignment, and Pareto frontiers.
6. **[`scripts/update_all.py`](scripts/update_all.py)** — One-click pipeline that runs `build_dataset.py`, injects the updated JSON arrays into `index.html`, exports `data/harmonized_leaderboard.csv`, and executes `test_pareto_frontiers.py`.

---

## 2. Where to Gather Updated Data

When checking for new models or updated scores, **always audit the exact reasoning effort setting used by Vals Index FIRST** so that every harmonized entry pairs Vals and Artificial Analysis at the exact same reasoning setting:

### Source A: Vals Index (Audit Reasoning Effort First)
- **Primary URLs**:
  - Vals Index Leaderboard & Pareto Chart: `https://www.vals.ai/benchmarks/vals_index`
  - Individual Model Pages: `https://www.vals.ai/models/<provider>_<model-slug>`
  - Component Benchmarks (`Finance Agent`, `EMB Excel`, `Terminal-Bench`, `Vibe Code`, `Code Migration`, `Legal Research`, `HLAB`, `Tax Agent`): `https://www.vals.ai/benchmarks`
- **What to record for each model**:
  1. **Exact Vals Index Reasoning Effort**: Check **both** the *Hyperparameter Settings* panel **and** the model's *Updates* evaluation notes! Some models (such as `Claude Opus 5.6` and `Claude Sonnet 5.6`) show `Compute Effort: max` in global hyperparameter defaults while their Updates note explicitly states *"We evaluated it at High effort on the Vals Index and its components"*. Always use the Vals Index-specific effort setting.
  2. **Vals Index Overall Accuracy (%)** (`vals_target_score`, e.g. `70.03`).
  3. **Vals Index Average Cost per Test ($)** (`vals_target_cost`, e.g. `10.98`).
  4. **Component Benchmark Scores (%)**: Record individual component scores shown on the Vals model page (`vibe_code`, `code_migration`, `finance_agent`, `emb_excel`, `legal_research`, `hlab_legal`, `tax_agent`, and `terminal_bench`).

### Source B: Artificial Analysis Intelligence Index
- **Primary URLs**:
  - Overview & Pareto Chart (`Intelligence vs. Cost to Run`): `https://artificialanalysis.ai/`
  - Intelligence Index Evaluation Page: `https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index`
  - Model Release Comparison Tables (shows all effort levels and all 9 sub-benchmarks side-by-side): `https://artificialanalysis.ai/models/comparisons/<model-a>-vs-<model-b>`
  - Model Leaderboard: `https://artificialanalysis.ai/leaderboards/models`
- **What to record for each model**:
  1. **Vals-Matched Effort Entry (`RAW_MODELS`)**: Record the AA Intelligence Index score (`aa_target_score`), Cost per Task (`aa_target_cost`), API pricing (`price_input_1m`, `price_cached_1m`, `price_output_1m`), and all 9 published sub-benchmark scores **at the exact same reasoning effort used by Vals Index**.
  2. **All Other Reasoning Effort Variants (`AA_ALT_EFFORT_SPECS`)**: Record **every other** published AA reasoning effort level (`Max`, `XHigh`, `High`, `Medium`, `Low`, etc. — including **higher** efforts when Vals evaluated at `High`, as well as lower efforts) that has both a published AA score and Cost per Task — **subject to the Muse Ember 1.1 floor rule** (`aa_score >= 37.0%`). Skip any reasoning level scoring below Muse Ember 1.1 since Ember is already cheap enough that lower-scoring variants are never worth selecting.

> **Handling Models Tested on Only One Suite:**
> Occasionally a newly released model appears on Vals Index before Artificial Analysis (or vice versa), or uses estimated API pricing (e.g., `Muse Wonder Full`). In `build_dataset.py`, provide the known suite's exact target score/cost and estimate the missing target using the shared `Terminal-Bench 4.1` anchor and peer ratio until the second benchmark publishes official numbers.

---

## 3. Step-by-Step: Adding or Updating a Model (Standard GitHub Workflow)

### Step 1: Create a Feature Branch
Never commit benchmark updates directly to `main`. Create a descriptive branch off `main`:

```bash
git checkout main && git pull
git checkout -b update/<short-description>
```

### Step 2: Edit `scripts/build_dataset.py`
Open [`scripts/build_dataset.py`](scripts/build_dataset.py) and add or update the Vals-matched dictionary inside `RAW_MODELS` (matching the exact effort Vals evaluated), and add all other eligible AA reasoning efforts (`aa_score >= Muse Ember 1.1`) to `AA_ALT_EFFORT_SPECS`:

```python
    {
        "id": "model_slug_high",
        "name": "Model Name (High)",
        "short_name": "Model Name",
        "family": "Model Name",
        "effort": "High",
        "is_max_effort": False,
        "is_vals_matched": True,
        "aa_only": False,
        "provider": "Provider Name",
        "tier": "Frontier Pareto Leader",
        "open_weights": False,
        "price_input_1m": 4.00,
        "price_cached_1m": 0.20,
        "price_output_1m": 20.00,
        "aa_target_score": 61.0,
        "aa_target_cost": 2.20,
        "vals_target_score": 70.03,
        "vals_target_cost": 10.98,
        "scores": { ... },
    }
```

*Note on Automatic Calibration*: You do **not** need `scores` to sum to `aa_target_score` or `vals_target_score` manually. When `build_dataset.py` runs, it locks all 7 published AA v5.1 percentage benchmarks (`automation_bench`, `gdp_pdf`, `frontier_code`, `terminal_bench`, `hle_diamond`, `terminal_bench_science`, `frontier_physics`) and automatically calibrates `aa_briefcase` and `aa_omniscience` so the weighted averages match `aa_target_score` and `vals_target_score` to 2 decimal places, while calibrating per-task sub-benchmark costs to match `aa_target_cost` and `vals_target_cost`.

### Step 3: Update Expected Pareto Frontiers & Effort Assertions in `scripts/test_pareto_frontiers.py`
If models, config counts, effort mappings, or Pareto frontiers changed, update [`scripts/test_pareto_frontiers.py`](scripts/test_pareto_frontiers.py) and any narrative/counts in [`index.html`](index.html) and [`README.md`](README.md).

### Step 4: Run the One-Click Update Pipeline
From the repository root, run:

```bash
python3 scripts/update_all.py
```

This single command:
1. Executes `scripts/build_dataset.py` to regenerate `data/benchmark_data.json`.
2. Injects the updated `SUB_BENCHMARKS` and `MODELS` arrays directly into `index.html`.
3. Exports the updated leaderboard to `data/harmonized_leaderboard.csv`.
4. Runs `scripts/test_pareto_frontiers.py` to verify all scores, costs, Vals effort mappings, and Pareto frontiers.

### Step 5: Update `CHANGELOG.md`, Open a Pull Request, Verify CI, and Publish a GitHub Release
1. Document all added/replaced/updated models, reasoning-effort changes, and Pareto frontier shifts in [`CHANGELOG.md`](CHANGELOG.md) under a new semantic version heading (e.g., `## [1.1.0] - YYYY-MM-DD`).
2. Commit all source and generated artifacts cleanly and push your feature branch:
   ```bash
   git add scripts/ data/ index.html README.md UPDATING.md CHANGELOG.md .agents/
   git commit -m "Update benchmark: <concise summary>"
   git push -u origin update/<short-description>
   ```
3. Open a Pull Request targeting `main` with a summary of score/effort/frontier changes:
   ```bash
   gh pr create --base main --head update/<short-description> --title "..." --body "..."
   ```
4. Wait for the `Verify Benchmark Pipeline` GitHub Actions workflow (`gh pr checks`) to pass.
5. Merge the PR into `main` (`gh pr merge --squash --delete-branch`), which automatically republishes the live GitHub Pages site (`https://roofling.github.io/harmonized-ai-benchmark/`).
6. Tag and publish a GitHub Release with the changelog notes so updates have a public, versioned changelog on GitHub:
   ```bash
   gh release create v1.1.0 --target main --title "v1.1.0 — <Release Summary>" --notes "..."
   ```

---

## 4. Handling Major Benchmark Version Bumps (e.g., AA v5.1 or Vals v2.3)

If Artificial Analysis or Vals.ai adds, removes, or re-weights sub-benchmarks:
1. Update the `SUB_BENCHMARKS` list in [`scripts/build_dataset.py`](scripts/build_dataset.py):
   - Adjust `aa_weight` (must sum to `100.0`), `vals_weight` (must sum to `100.0`), and `default_harmonized_weight` (must sum to `100.0`).
   - If a new sub-benchmark is added, assign its `category` (`Knowledge Work`, `Coding`, `Finance, Legal & Tax`, `General & Reasoning`, or `Science`) and estimate its `cost_intensity` (typically `1.0–1.6` for multi-turn agentic tool-use benchmarks, or `0.06–0.30` for single-turn QA benchmarks).
2. Add the new sub-benchmark key to each model's `scores` in `RAW_MODELS`.
3. Run `python3 scripts/update_all.py` to propagate the new schema into `data/benchmark_data.json` and `index.html`, then follow Step 5 above (PR, CI, `CHANGELOG.md`, and GitHub Release).
