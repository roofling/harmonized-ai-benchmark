---
name: harmonized-benchmark-workspace
description: Repository layout and build, test, and Git publish commands for the Harmonized AI Benchmark project.
---
# Harmonized AI Benchmark Project Workspace

## Environment & Resources

- **GitHub repository**: `roofling/harmonized-ai-benchmark` (cloned automatically into `/home/antigravity/roofling/harmonized-ai-benchmark` as the default working directory)
- **Live GitHub Pages URL**: `https://roofling.github.io/harmonized-ai-benchmark/` (auto-published from `index.html` on `main`)
- **Canonical HTML deliverable**: `index.html` in the repository root
- **Runtime**: Python 3 standard library only (`python3`), plus `git` and `gh` CLI.

## Repository Layout

- `CHANGELOG.md` — Versioned changelog (Keep a Changelog format) synced with GitHub Releases
- `UPDATING.md` — Maintenance guide, Vals reasoning-effort auditing rules, and GitHub PR/release workflow
- `index.html` — Standalone interactive Pareto Frontier & Custom Weight Explorer
- `data/benchmark_data.json` — Generated dataset (40 configs: 12 Vals-matched AA+Vals models + 28 additional AA-only effort variants)
- `data/harmonized_leaderboard.csv` — Default exported leaderboard (`harmonized_no_science`)
- `scripts/build_dataset.py` — Single source of truth for `SUB_BENCHMARKS`, `RAW_MODELS`, and `AA_ALT_EFFORT_SPECS`
- `scripts/calculate_benchmark.py` — CLI calculator and CSV exporter
- `scripts/test_pareto_frontiers.py` — Automated Pareto frontier, effort-alignment, and score/cost calibration test suite
- `scripts/update_all.py` — One-click pipeline (rebuild JSON, sync `index.html`, export CSV, run tests)

## Common Commands

Run from the repository root:

```bash
# Start a feature branch off main (standard GitHub workflow)
git checkout main && git pull && git checkout -b update/<short-description>

# Full rebuild, HTML sync, CSV export, and verification tests
python3 scripts/update_all.py

# Run verification tests only
python3 scripts/test_pareto_frontiers.py

# Print a specific preset leaderboard
python3 scripts/calculate_benchmark.py --preset harmonized_no_science

# Push branch, open PR, verify CI, merge, and publish GitHub Release with changelog
git add scripts/ data/ index.html README.md UPDATING.md CHANGELOG.md .agents/
git commit -m "Update benchmark: <summary>"
git push -u origin update/<short-description>
gh pr create --base main --head update/<short-description> --title "..." --body "..."
gh pr checks --watch
gh pr merge --squash --delete-branch
gh release create vX.Y.Z --target main --title "vX.Y.Z — <summary>" --notes "..."
```

For updating model scores, auditing Vals reasoning efforts, and publishing changelogs, also consult the `update-harmonized-benchmark` skill and `UPDATING.md`.
