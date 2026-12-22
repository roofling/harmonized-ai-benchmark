---
name: harmonized-benchmark-workspace
description: Repository layout, pinned Google Drive resources, and build/test/publish commands for the Harmonized AI Benchmark project.
---
# Harmonized AI Benchmark Project Workspace

## Environment & Resources

- **GitHub repository**: `roofling/harmonized-ai-benchmark` (cloned automatically into `/home/antigravity/roofling/harmonized-ai-benchmark` as the default working directory)
- **Google Drive folder**: `Harmonized AI Benchmark/` (Folder ID: `1mZE_AkKJkz5xSEdnDwS8PO-PPaEg0JiD`)
- **Canonical Drive deliverable**: `Harmonized AI Benchmark.html` (File ID: `1FAgP03l_AGIv_l4ibJJqE1dpV54QE13M`)
- **Runtime**: Python 3 standard library only (`python3`), plus the connected `gdrive` and `gh` CLIs.

## Repository Layout

- `UPDATING.md` — Maintenance guide and sub-benchmark calibration rules
- `index.html` — Standalone interactive Pareto Frontier & Custom Weight Explorer
- `data/benchmark_data.json` — Generated dataset (37 configs: 12 Max-effort AA+Vals models + 25 AA-only lower-effort variants)
- `data/harmonized_leaderboard.csv` — Default exported leaderboard (`harmonized_no_science`)
- `scripts/build_dataset.py` — Single source of truth for `SUB_BENCHMARKS`, `RAW_MODELS`, and `AA_LOWER_EFFORT_SPECS`
- `scripts/calculate_benchmark.py` — CLI calculator and CSV exporter
- `scripts/test_pareto_frontiers.py` — Automated Pareto frontier and score/cost calibration test suite
- `scripts/update_all.py` — One-click pipeline (rebuild JSON, sync `index.html`, export CSV, run tests)

## Common Commands

Run from the repository root:

```bash
# Full rebuild, HTML sync, CSV export, and verification tests
python3 scripts/update_all.py

# Run verification tests only
python3 scripts/test_pareto_frontiers.py

# Print a specific preset leaderboard
python3 scripts/calculate_benchmark.py --preset harmonized_no_science

# Update the canonical HTML file in Google Drive in-place (preserves ID & link)
gdrive mutate update 1FAgP03l_AGIv_l4ibJJqE1dpV54QE13M index.html --mime-type "text/html"
```

For updating model scores and costs from Artificial Analysis and Vals Index, also consult the `update-harmonized-benchmark` skill and `UPDATING.md`.
