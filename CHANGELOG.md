# Changelog

All notable updates to the **Harmonized AI Benchmark** (model roster changes, source benchmark score/cost refreshes, reasoning-effort methodology updates, and Pareto frontier shifts) are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases use [Semantic Versioning](https://semver.org/).

## [1.2.0] - 2026-12-23

### Added
- **Two newly eligible AA-only effort variants** (`>= Muse Ember 1.1` 37.0% floor; **42 total configs** = 12 Vals-matched + 30 additional AA-only efforts):
  - **GPT-6.3 Astra (Persistent)**: `61.0%` @ `$30.53`/task on AA v5.1.1 (now has published `FrontierPhysics` score `34.5%` and composite Intelligence Index score).
  - **DeepSeek V4.1 Flash 1214 (High)**: `37.0%` @ `$1.14`/task on AA v5.1.1 (now meets the `Muse Ember 1.1` 37.0% floor).
- **Collapsible controls on every dashboard section** across all 3 tabs (`Pareto Chart & Weights`, `Sub-Benchmark Matrix`, and `Cost Harmonization Methodology`) with accessible `aria-expanded` / `aria-controls` chevron buttons and click-anywhere headers that keep nested controls from triggering collapse.
- **Model deselection support**: No model is pre-selected on initial load. Clicking the currently selected model again (on the Pareto chart node/label, frontier card, or leaderboard row), clicking empty chart canvas, or clicking the Inspector's `Deselect` button clears selection and removes the dashed outline.

### Changed
- **Artificial Analysis Intelligence Index v5.1 → v5.1.1 Grading Update**:
  - `Terminal-Bench 4.1` and `Terminal-Bench-Science 0.1` moved to `mini-swe-agent 3.1.0` with context compaction.
  - `FrontierPhysics` grading now includes runs that reach the 20-hour time limit during a tool call.
  - Updated live AA v5.1.1 scores and costs across all primary and alternate-effort configs (Vals Index v2.3 scores and costs verified unchanged on 2026-12-23). Notable changes:
    - **DeepSeek V4.1 Flash 1214 (Max)**: `38.0% @ $0.97` → `40.0% @ $1.17` (`TB-Science 0.1`: `30.0% → 41.4%`, `AA TB 4.1`: `55.6%`).
    - **GPT-6.3 Astra (Max)**: Cost `$8.06` → `$8.71`/task (`61.0%` unchanged).
    - **Muse Ember 1.1 (Max)**: Cost `$0.0882` → `$0.0932`/task (`37.0%` floor unchanged; `TB-Science 0.1`: `27.0% → 29.0%`).
    - **Muse Wonder Full (Max)**: Proxy cost `$7.83` → `$8.32`/task (from `Muse Wonder Max`); `FrontierCode 2.0`: `35.0% → 37.8%`, `TB 4.1`: `55.0% → 55.6%`.
    - **Gemini 4 Carbon (High/Medium/Low)**: Updated `High` (`$8.80 → $8.75`, `TB 4.1: 66.0% → 66.7%`, `TB-Science: 65.0% → 65.7%`, `FrontierCode: 41.8% → 40.6%`) and replaced estimated `Medium`/`Low` profiles with exact live AA v5.1.1 sub-benchmark scores.
    - **Claude Opus 5.6 (Max)** (`TB 4.1: 73.2% → 73.7%`, `TB-Science: 77.6% → 80.0%`, `$11.56 → $11.54`), **Claude Sonnet 5.6 (Max)** (`FrontierPhysics: 26.0% → 27.0%`, `TB-Science: 70.5% → 71.0%`, `$7.89 → $7.96`), **Claude Fable 5.2 (Max)** (`TB 4.1: 61.6% → 62.1%`, `TB-Science: 73.3% → 74.8%`, `$32.63 → $32.67`), **Gemini 4 Neon (XHigh)** (`TB-Science: 70.0% → 71.9%`, `$7.52 → $7.54`), **Gemini Helium (High/XHigh)** (`High TB-Science: 50.0% → 51.4%`, `$2.28 → $2.25`; `XHigh TB 4.1: 61.6% → 62.1%`, `TB-Science: 59.0% → 62.4%`), and **GPT-6.1 Terra (Max)** (`TB-Science: 57.6% → 58.1%`).
  - **Pareto Frontier Impact**:
    - **AA v5.1.1 (Vals-Matched, 12 models)**: Now a **4-step** frontier (`Muse Ember 1.1` → `GPT-6.1 Terra` → `GPT-6.2 Sol` → `Claude Opus 5.6 (High)`), as `DeepSeek V4.1 Flash 1214 (Max)` moved to `$1.17` on AA and is dominated by `GPT-6.1 Terra (Max)` (`$1.08`) and `GPT-6.2 Sol (Max)` (`$1.14`).
    - **AA v5.1.1 (All 42 Efforts)** (12-step), **Vals v2.3** (8-step), and **Harmonized Default 0% Science** (7-step) frontier memberships are unchanged.
- **Full-Width Dashboard Layout**: Expanded the Pareto frontier chart to full page width (`1280×500` viewBox) and moved Sub-Benchmark Weighting Controls directly below the chart in a responsive multi-column grid.
- Updated `index.html`, `README.md`, `UPDATING.md`, `scripts/calculate_benchmark.py`, `scripts/test_pareto_frontiers.py`, and `.agents/skills/` references to AA v5.1.1 and 42 total configurations.

---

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
