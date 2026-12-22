#!/usr/bin/env python3
"""
Automated verification tests for the Harmonized AI Benchmark & Pareto Frontier Calculator.
Ensures that:
1. Official AA v5.1 preset evaluates all 37 configs (12 Max + 25 lower efforts >= Muse Ember 1.1 floor)
   and reproduces exact AA v5.1 scores, costs, and the 12-step multi-effort AA Pareto frontier.
2. AA (No-Sci) preset evaluates all 37 configs (0% Science, 0% Vals) with a valid Pareto frontier.
3. Official Vals v2.3 preset evaluates ONLY the 12 Max-effort models and reproduces exact scores,
   costs, and Pareto frontier.
4. Harmonized (0% Science) preset evaluates ONLY the 12 Max-effort models and matches the
   expected Harmonized Pareto frontier.
"""

import sys
from calculate_benchmark import load_benchmark_data, evaluate_models, get_preset_weights


def run_tests():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    data = load_benchmark_data()

    # 1. Test Official AA v5.1 Preset (Multi-Effort, floored at Muse Ember 1.1)
    aa_weights = get_preset_weights(data, "aa")
    aa_results = evaluate_models(data, aa_weights)
    assert len(aa_results) == 37, f"Expected 37 AA configs (12 Max + 25 lower >= Ember floor), got {len(aa_results)}"
    ember_score = next(r["aa_official_score"] for r in aa_results if r["id"] == "muse_ember_1_1_max")
    for r in aa_results:
        assert abs(r["score"] - r["aa_official_score"]) <= 0.02, (
            f"AA score mismatch for {r['name']}: got {r['score']}, expected {r['aa_official_score']}"
        )
        assert abs(r["cost_per_task"] - r["aa_official_cost"]) <= 0.02, (
            f"AA cost mismatch for {r['name']}: got {r['cost_per_task']}, expected {r['aa_official_cost']}"
        )
        if r["aa_only"]:
            assert r["aa_official_score"] >= ember_score, (
                f"Lower-effort config {r['name']} ({r['aa_official_score']}%) is below Muse Ember 1.1 floor ({ember_score}%)"
            )

    aa_pareto = [r["id"] for r in sorted(aa_results, key=lambda x: x["cost_per_task"]) if r["is_pareto"]]
    expected_aa_pareto = [
        "muse_ember_1_1_max",
        "gpt_6_1_terra_high",
        "gpt_6_3_astra_low",
        "gpt_6_1_terra_xhigh",
        "gpt_6_2_sol_medium",
        "gpt_6_2_sol_high",
        "gpt_6_2_sol_xhigh",
        "gpt_6_2_sol_max",
        "gpt_6_3_astra_high",
        "gpt_6_3_astra_xhigh",
        "gpt_6_3_astra_max",
        "claude_fable_5_2_max",
    ]
    assert aa_pareto == expected_aa_pareto, f"AA Multi-Effort Pareto frontier mismatch: {aa_pareto} != {expected_aa_pareto}"
    print("[PASS] Official AA v5.1 Preset (37 configs): Exact scores, costs, Ember floor, and 12-step multi-effort Pareto frontier verified:")
    print("       " + " -> ".join(aa_pareto))

    # 1b. Test Official AA v5.1 Preset with Max-only toggle
    aa_max_results = evaluate_models(data, aa_weights, include_lower_efforts=False)
    assert len(aa_max_results) == 12, f"Expected 12 Max-only AA configs, got {len(aa_max_results)}"
    aa_max_pareto = [r["id"] for r in sorted(aa_max_results, key=lambda x: x["cost_per_task"]) if r["is_pareto"]]
    expected_aa_max_pareto = [
        "muse_ember_1_1_max",
        "deepseek_v4_1_flash_1214_max",
        "gpt_6_1_terra_max",
        "gpt_6_2_sol_max",
        "gemini_helium_xhigh",
        "gemini_4_neon_xhigh",
        "gpt_6_3_astra_max",
        "claude_fable_5_2_max",
    ]
    assert aa_max_pareto == expected_aa_max_pareto, f"AA Max-only Pareto mismatch: {aa_max_pareto} != {expected_aa_max_pareto}"
    print("[PASS] Official AA v5.1 Max-Only toggle (12 models): 8-step Pareto frontier verified.")

    # 1c. Verify cost_per_success is invariant between raw and minmax score modes
    aa_minmax_results = evaluate_models(data, aa_weights, score_mode="minmax", cost_mode="per_success")
    raw_cps = {r["id"]: r["cost_per_success"] for r in aa_results}
    minmax_cps = {r["id"]: r["cost_per_success"] for r in aa_minmax_results}
    assert raw_cps == minmax_cps, f"cost_per_success mismatch between raw and minmax modes: {raw_cps} != {minmax_cps}"
    print("[PASS] cost_per_success is identical across raw and minmax score modes.")

    # 2. Test AA (No-Sci) Preset (Multi-Effort, 0% Science, 0% Vals)
    aa_nosci_weights = get_preset_weights(data, "aa_no_science")
    for b in data["sub_benchmarks"]:
        if b["category"] == "Science" or b["source"] == "Vals Index":
            assert aa_nosci_weights[b["id"]] == 0.0, f"Expected 0 weight for {b['id']} in aa_no_science"
    aa_nosci_results = evaluate_models(data, aa_nosci_weights)
    assert len(aa_nosci_results) == 37, f"Expected 37 configs in aa_no_science, got {len(aa_nosci_results)}"
    aa_nosci_pareto_rows = [r for r in sorted(aa_nosci_results, key=lambda x: x["cost_per_task"]) if r["is_pareto"]]
    assert len(aa_nosci_pareto_rows) >= 5, f"Unexpectedly few Pareto models in aa_no_science: {len(aa_nosci_pareto_rows)}"
    for i in range(1, len(aa_nosci_pareto_rows)):
        assert aa_nosci_pareto_rows[i]["score"] > aa_nosci_pareto_rows[i - 1]["score"]
        assert aa_nosci_pareto_rows[i]["cost_per_task"] >= aa_nosci_pareto_rows[i - 1]["cost_per_task"]
    aa_nosci_pareto = [r["id"] for r in aa_nosci_pareto_rows]
    print(f"[PASS] AA (No-Sci) Preset (37 configs): {len(aa_nosci_pareto)}-step multi-effort Pareto frontier verified:")
    print("       " + " -> ".join(aa_nosci_pareto))

    # 3. Test Official Vals v2.3 Preset (Max-only)
    vals_weights = get_preset_weights(data, "vals")
    vals_results = evaluate_models(data, vals_weights)
    assert len(vals_results) == 12, f"Expected 12 Max-effort models for Vals preset, got {len(vals_results)}"
    assert all(not r["aa_only"] for r in vals_results), "Vals preset must exclude aa_only models"
    for r in vals_results:
        assert abs(r["score"] - r["vals_official_score"]) <= 0.02, (
            f"Vals score mismatch for {r['name']}: got {r['score']}, expected {r['vals_official_score']}"
        )
        assert abs(r["cost_per_task"] - r["vals_official_cost"]) <= 0.02, (
            f"Vals cost mismatch for {r['name']}: got {r['cost_per_task']}, expected {r['vals_official_cost']}"
        )

    vals_pareto = [r["id"] for r in sorted(vals_results, key=lambda x: x["cost_per_task"]) if r["is_pareto"]]
    expected_vals_pareto = [
        "muse_ember_1_1_max",
        "gemini_helium_xhigh",
        "gpt_6_2_sol_max",
        "gemini_4_neon_xhigh",
        "claude_fable_5_2_max",
        "gpt_6_3_astra_max",
    ]
    assert vals_pareto == expected_vals_pareto, f"Vals Pareto frontier mismatch: {vals_pareto} != {expected_vals_pareto}"
    print("[PASS] Official Vals v2.3 Preset (12 Max models): Exact scores, costs, and Pareto frontier verified:")
    print("       " + " -> ".join(vals_pareto))

    # 4. Test Harmonized (0% Science) Preset (Max-only)
    harm_weights = get_preset_weights(data, "harmonized_no_science")
    harm_results = evaluate_models(data, harm_weights)
    assert len(harm_results) == 12, f"Expected 12 Max-effort models for Harmonized preset, got {len(harm_results)}"
    assert all(not r["aa_only"] for r in harm_results), "Harmonized preset must exclude aa_only models"
    harm_pareto = [r["id"] for r in sorted(harm_results, key=lambda x: x["cost_per_task"]) if r["is_pareto"]]
    expected_harm_pareto = [
        "muse_ember_1_1_max",
        "deepseek_v4_1_flash_1214_max",
        "gpt_6_1_terra_max",
        "gpt_6_2_sol_max",
        "gemini_helium_xhigh",
        "gemini_4_neon_xhigh",
        "gpt_6_3_astra_max",
    ]
    assert harm_pareto == expected_harm_pareto, f"Harmonized Pareto frontier mismatch: {harm_pareto} != {expected_harm_pareto}"
    print("[PASS] Harmonized (0% Science) Preset (12 Max models): Pareto frontier verified:")
    print("       " + " -> ".join(harm_pareto))


if __name__ == "__main__":
    run_tests()
