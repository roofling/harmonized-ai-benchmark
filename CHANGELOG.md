# Changelog

All notable updates to the **Harmonized AI Benchmark** (model roster changes, source benchmark score/cost refreshes, reasoning-effort methodology updates, and Pareto frontier shifts) are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases use [Semantic Versioning](https://semver.org/).

## [1.1.0] - 2026-12-22

### Added
- **Claude Opus 5.6** (replacing Claude Opus 5.5):
  - Vals-matched primary entry at **High** effort: **61.0%** (`$2.20`/task) on Artificial Analysis v5.1, **70.03%** (`$10.98`/test, #3) on Vals Index v2.3.
  - All 4 additional AA v5.1 effort variants included for AA-only views: **Max** (65.0%, `$11.56`), **XHigh** (62.0%, `$3.48`), **Medium** (59.0%, `$1.62`), and **Low** (59.0%, `$1.44`).
- **Claude Sonnet 5.6** (replacing Claude Sonnet 5.5):
  - Vals-matched primary entry at **High** effort: **54.0%** (`$1.42`/task) on Artificial Analysis v5.1, **68.28%** (`$6.10`/test, #8) on Vals Index v2.3.
  - All 4 additional AA v5.1 effort variants included for AA-only views: **Max** (59.0%, `$7.89`), **XHigh** (57.0%, `$2.83`), **Medium** (49.0%, `$0.74`), and **Low** (46.0%, `$0.56`).
- `--vals-matched-only` CLI flag in `scripts/calculate_benchmark.py` (keeping `--max-only` as a backwards-compatible alias) and `is_vals_matched` field in `data/benchmark_data.json`.
- Verification assertions in `scripts/test_pareto_frontiers.py` enforcing exact Vals reasoning-effort alignment across all 12 primary models and confirming higher AA-only variants (`Max`/`XHigh`) are retained for AA-only views.

### Changed
- **Vals Index Reasoning-Effort Audit & Apples-to-Apples Alignment** across all 12 primary harmonized models (**6 Max, 1 XHigh, 5 High**):
  - **Claude Fable 5.2**: Realigned primary harmonized entry from `Max` to **High** (`58.0%` @ `$11.00`/task on AA v5.1; `70.35%` @ `$17.93`/test on Vals v2.3) to match Vals Index's published `High` evaluation setting. Moved `Max` (`62.0%`, `$32.63`) and `XHigh` (`59.0%`, `$18.26`) to AA-only variants alongside `Medium` and `Low`. Updated Fable 5.2 Vals v2.3 sub-benchmark scores (`Vibe Code Bench v1.1.1: 83.52%`, `Terminal-Bench 4.1: 66.16%`, `Legal Research v2: 50.48%`, `HLAB-Vals-1.1: 5.00%`).
  - **Gemini Helium**: Realigned primary harmonized entry from `XHigh` to **High** (`50.0%` @ `$2.28`/task on AA v5.1; `63.55%` @ `$1.662`/test on Vals v2.3) to match Vals Index's published default `High` reasoning setting. Moved `XHigh` (`55.0%`, `$3.80`) to AA-only variants alongside `Medium` (`40.0%`, `$0.91`).
  - **Verified unchanged reasoning settings on Vals Index**: `GPT-6.3 Astra` (Max), `Gemini 4 Neon` (XHigh), `Gemini 4 Carbon` (High), `GPT-6.2 Sol` (Max), `Muse Wonder Full` (Max), `GPT-6.1 Terra` (Max), `Muse Ember 1.1` (Max), and `DeepSeek V4.1 Flash 1214` (Max).
- **Expanded AA-Only Multi-Effort Coverage**: Dataset now contains **40 total configurations** (12 Vals-matched AA+Vals models + 28 additional AA-only reasoning effort variants, including both higher and lower efforts scoring ≥ `Muse Ember 1.1`'s 37.0% floor), enriched with exact live AA v5.1 sub-benchmark scores.
- **Updated Pareto Frontiers**:
  - **Harmonized Default (0% Science, 12 Vals-matched)**: **Claude Opus 5.6 (High)** takes **#1 overall** (`65.89%` @ `$6.31`/task), leading a 7-step frontier: `Muse Ember 1.1 (Max)` → `DeepSeek V4.1 Flash 1214 (Max)` → `GPT-6.1 Terra (Max)` → `Gemini Helium (High)` → `GPT-6.2 Sol (Max)` → `Claude Sonnet 5.6 (High)` → `Claude Opus 5.6 (High)`.
  - **Official AA v5.1 (All 40 Efforts)**: 12-step frontier topped by `Claude Opus 5.6` (`Low` → `High` → `XHigh` → `Max` at `65.0%` @ `$11.56`/task).
  - **Official Vals v2.3 (12 Vals-matched)**: 8-step frontier matching Vals AI's published frontier (`Muse Ember 1.1` → `Gemini Helium` → `GPT-6.2 Sol` → `Claude Sonnet 5.6` → `Gemini 4 Neon` → `Claude Opus 5.6` → `Claude Fable 5.2` → `GPT-6.3 Astra`).
- Updated `index.html` UI copy, toggle labels, inspector badges, and Methodology tab to reflect Vals-matched reasoning standardization and 40 AA effort configurations.

### Removed
- **Claude Opus 5.5** (`Max`, `XHigh`, `High`, `Medium`) — superseded by Claude Opus 5.6.
- **Claude Sonnet 5.5** (`Max`, `XHigh`, `High`) — superseded by Claude Sonnet 5.6.

---

## [1.0.0] - 2026-12-18

### Added
- Initial GitHub repository release of the **Harmonized AI Benchmark & Pareto Frontier Explorer** combining Artificial Analysis Intelligence Index v5.1 and Vals Index v2.3.
- 16 sub-benchmarks across 5 capability pillars, 12 primary models, and 25 lower-effort AA-only variants (37 total configs) floored at `Muse Ember 1.1` (37.0%).
- Automated verification pipeline (`scripts/update_all.py`, `scripts/test_pareto_frontiers.py`), GitHub Actions CI (`.github/workflows/verify.yml`), and GitHub Pages auto-deployment (`index.html`).
