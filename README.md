# Harmonized AI Benchmark

**[Open the Live Interactive Explorer →](https://roofling.github.io/harmonized-ai-benchmark/)**

Interactive Pareto Frontier & Custom Weight Explorer combining the **Artificial Analysis Intelligence Index (v5.1.1)** and the **Vals AI Index (v2.3)** into a unified quality-and-cost benchmark. Published automatically via GitHub Pages from [`index.html`](index.html) on every push to `main`.

## Overview

- **16 Sub-Benchmarks**: 9 from Artificial Analysis v5.1.1 and 8 from Vals Index v2.3 (sharing `Terminal-Bench 4.1`), spanning *Knowledge Work*, *Coding*, *Finance, Legal & Tax*, *General & Reasoning*, and *Science*.
- **42 Model Configurations**:
  - **12 primary frontier models** strictly matched to each model's exact Vals Index reasoning effort (6 Max, 1 XHigh, 5 High) across both AA v5.1.1 and Vals v2.3.
  - **30 additional AA-only effort variants** (both higher and lower efforts, floored at `Muse Ember 1.1`) automatically included on AA-only presets and excluded on blended/Vals views.
- **Exact Calibration**: Selecting the `Official AA v5.1.1` or `Official Vals v2.3` presets reproduces published composite scores, per-task costs, and Pareto frontiers.
- **Zero External Dependencies**: Uses Python 3 standard library only and a single standalone [`index.html`](index.html) web dashboard.

## Repository Structure

| Path | Purpose |
| --- | --- |
| [`index.html`](index.html) | Standalone interactive Pareto Frontier & Custom Weight Explorer |
| [`CHANGELOG.md`](CHANGELOG.md) | Versioned history of model updates, reasoning-effort alignments, and Pareto frontier shifts |
| [`UPDATING.md`](UPDATING.md) | Maintenance guide for adding models, auditing Vals reasoning efforts, and publishing GitHub releases |
| [`scripts/build_dataset.py`](scripts/build_dataset.py) | Single source of truth for sub-benchmarks, model scores, pricing, and calibration logic |
| [`scripts/calculate_benchmark.py`](scripts/calculate_benchmark.py) | CLI leaderboard calculator and CSV exporter |
| [`scripts/test_pareto_frontiers.py`](scripts/test_pareto_frontiers.py) | Automated verification suite for calibrated scores, costs, effort alignment, and Pareto frontiers |
| [`scripts/update_all.py`](scripts/update_all.py) | One-click pipeline: rebuild JSON, sync `index.html`, export CSV, and run tests |
| [`data/benchmark_data.json`](data/benchmark_data.json) | Generated dataset consumed by the CLI and embedded into `index.html` |
| [`data/harmonized_leaderboard.csv`](data/harmonized_leaderboard.csv) | Default exported leaderboard (`harmonized_no_science`) |

## Quick Start

Requires Python 3.10+ (no `pip install` needed).

### Run the full rebuild, sync, and verification pipeline

```bash
python3 scripts/update_all.py
```

This regenerates `data/benchmark_data.json`, injects updated `SUB_BENCHMARKS` and `MODELS` data into `index.html`, exports `data/harmonized_leaderboard.csv`, and runs all verification checks.

### Run the CLI calculator

```bash
# Default Harmonized (0% Science) preset
python3 scripts/calculate_benchmark.py

# Other presets: harmonized_no_science, aa, aa_no_science, vals, equal, coding_heavy
python3 scripts/calculate_benchmark.py --preset aa --cost-mode per_success
python3 scripts/calculate_benchmark.py --preset vals --score-mode minmax
python3 scripts/calculate_benchmark.py --preset aa --vals-matched-only --export-csv out.csv
```

### Run verification tests only

```bash
python3 scripts/test_pareto_frontiers.py
```

## Updating Models & Scores

See [`UPDATING.md`](UPDATING.md) for data sources, Vals reasoning-effort auditing, the `Muse Ember 1.1` AA-only floor rule, calibration details, and our PR/CI/GitHub Release publishing workflow. See [`CHANGELOG.md`](CHANGELOG.md) and [GitHub Releases](https://github.com/roofling/harmonized-ai-benchmark/releases) for update history.
