---
name: update-harmonized-benchmark
description: Workflow to audit Vals Index reasoning settings per model, fetch matching Artificial Analysis Intelligence Index v5.1.1 and Vals Index v2.3 scores/costs (plus all additional AA effort variants >= Muse Ember 1.1 floor), update scripts/build_dataset.py, sync index.html, run verification tests, and publish updates via standard GitHub PR, CI, CHANGELOG.md, and GitHub Release workflow.
---
# Updating the Harmonized AI Benchmark (AA + Vals Index)

Activate this skill whenever the user asks to:
- Update the harmonized benchmark with newly released AI models, model replacements, or updated scores/costs
- Check Artificial Analysis (`https://artificialanalysis.ai/`) or Vals Index (`https://www.vals.ai/benchmarks/vals_index`) for changes to the leaderboard, reasoning settings, or Pareto frontier
- Add a new model or update sub-benchmark weights in the Harmonized AI Benchmark

## Workflow Steps

1. **Read the Maintenance Guide & Start a Feature Branch**:
   - Read `UPDATING.md`, `CHANGELOG.md`, and `scripts/build_dataset.py` in `roofling/harmonized-ai-benchmark`.
   - Follow standard GitHub practices: always create a descriptive feature branch off `main` (e.g., `git checkout -b update/<short-description>`) rather than committing directly to `main`.

2. **Audit Vals Index Reasoning Settings First**:
   - **Vals Index** (`https://www.vals.ai/benchmarks/vals_index` and each model's page `https://www.vals.ai/models/<provider>_<model-slug>`):
     - **CRITICAL**: Vals Index does **not** evaluate every model at Max reasoning effort. For every new or modified model (and periodically across the full roster), check **both** the *Hyperparameter Settings* panel **and** the *Updates* evaluation notes on the model's Vals page. Some models (e.g., `Claude Opus 5.6` and `Claude Sonnet 5.6`) show `Compute Effort: max` in global hyperparameters while their Updates text explicitly states *"We evaluated it at High effort on the Vals Index and its components"*.
     - Record the exact Vals Index reasoning effort, overall accuracy (%), Average Cost per Test ($), and component sub-benchmark scores (`Finance Agent v2.1`, `EMB v1.1`, `Terminal-Bench 4.1`, `Vibe Code Bench v1.1.1`, `Code Migration v1.1`, `Legal Research Bench v2`, `HLAB-Vals-1.1`, `Tax Agent Bench`).

3. **Fetch Matching & Multi-Effort Artificial Analysis Data**:
   - **Artificial Analysis** (`https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index`, `https://artificialanalysis.ai/leaderboards/models`, and release comparison pages `https://artificialanalysis.ai/models/comparisons/<model-a>-vs-<model-b>`):
     - For `RAW_MODELS` (used by Harmonized & Vals views), collect AA Intelligence Index score, Cost per Task, API pricing, and published sub-benchmark percentages at the **exact same reasoning effort** evaluated by Vals Index so AA+Vals comparisons are strictly apples-to-apples.
     - For `AA_ALT_EFFORT_SPECS` (unlocked automatically on AA-only views), collect **all other** published AA reasoning efforts for each model — including **higher** efforts (`Max`, `XHigh`) when Vals evaluated at `High`, as well as lower efforts (`Medium`, `Low`) — **subject to the Muse Ember 1.1 floor rule**: `Muse Ember 1.1` (37.0% on AA v5.1.1, `$0.0932/task`) is our floor; do **not** record any alternate effort config that scores lower than Muse Ember 1.1 on AA.

4. **Update Code, Tests, Docs, and Changelog**:
   - Update `RAW_MODELS` (Vals-matched entries with `"is_vals_matched": True`) and `AA_ALT_EFFORT_SPECS` in `scripts/build_dataset.py`.
   - Update `scripts/test_pareto_frontiers.py` with updated config counts, Vals-matched effort assertions, and expected Pareto frontiers across AA (multi-effort & Vals-matched), AA (No-Sci), Vals, and Harmonized (0% Science).
   - Update any counts, narrative summaries, or UI labels in `index.html` and `README.md`.
   - Add a new semantic version entry to `CHANGELOG.md` (Keep a Changelog format) summarizing model additions/replacements, reasoning-effort changes, and Pareto frontier shifts.

5. **Run the One-Click Sync & Verification Pipeline**:
   - From the `roofling/harmonized-ai-benchmark` repository root, execute `python3 scripts/update_all.py`.
   - Confirm that `data/benchmark_data.json`, `index.html`, and `data/harmonized_leaderboard.csv` are regenerated and `scripts/test_pareto_frontiers.py` exits with code 0 (`[PASS]`).
   - Run `python3 scripts/update_all.py` a second time (or verify `git diff data/ index.html` is clean afterward) so GitHub Actions' generated-artifact sync check passes cleanly.

6. **Publish via Standard GitHub PR, CI Verification, and Release**:
   - Commit the verified source changes, generated artifacts, and `CHANGELOG.md` to the feature branch with clear commit messages and push: `git push -u origin update/<short-description>`.
   - Open a Pull Request targeting `main` via `gh pr create` summarizing the model updates, Vals effort audit, and Pareto frontier impact.
   - Wait for GitHub Actions CI (`Verify Benchmark Pipeline`, checked via `gh pr checks`) to pass.
   - Merge the PR into `main` (`gh pr merge --squash --delete-branch`), which automatically republishes the live interactive explorer at `https://roofling.github.io/harmonized-ai-benchmark/`.
   - Publish a versioned GitHub Release matching the new `CHANGELOG.md` entry via `gh release create vX.Y.Z --target main --title "vX.Y.Z — <Summary>" --notes "..."` so every benchmark update has a public changelog on GitHub.
   - Report the PR URL, Release URL, and live GitHub Pages URL back to the user.
