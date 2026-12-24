#!/usr/bin/env python3
"""
Automated verification tests for the Harmonized AI Benchmark & Pareto Frontier Calculator.
Ensures that:
1. Official AA v5.1.1 preset evaluates all 42 configs (12 Vals-matched + 30 additional AA-only efforts >= Muse Ember 1.1 floor)
   and reproduces exact AA v5.1.1 scores, costs, and the 12-step multi-effort AA Pareto frontier.
2. AA (No-Sci) preset evaluates all 42 configs (0% Science, 0% Vals) with a valid Pareto frontier.
3. Official Vals v2.3 preset evaluates ONLY the 12 Vals-matched models (6 Max, 1 XHigh, 5 High)
   and reproduces exact scores, costs, and the 8-step Vals Pareto frontier.
4. Harmonized (0% Science) preset evaluates ONLY the 12 Vals-matched models and matches the
   expected 7-step Harmonized Pareto frontier.
"""

import sys
from calculate_benchmark import load_benchmark_data, evaluate_models, get_preset_weights


def run_tests():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    data = load_benchmark_data()

    # 1. Test Official AA v5.1.1 Preset (Multi-Effort, floored at Muse Ember 1.1)
    aa_weights = get_preset_weights(data, "aa")
    aa_results = evaluate_models(data, aa_weights)
    assert len(aa_results) == 42, f"Expected 42 AA configs (12 Vals-matched + 30 additional >= Ember floor), got {len(aa_results)}"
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
                f"AA-only config {r['name']} ({r['aa_official_score']}%) is below Muse Ember 1.1 floor ({ember_score}%)"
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
        "claude_opus_5_6_low",
        "claude_opus_5_6_high",
        "claude_opus_5_6_xhigh",
        "claude_opus_5_6_max",
    ]
    assert aa_pareto == expected_aa_pareto, f"AA Multi-Effort Pareto frontier mismatch: {aa_pareto} != {expected_aa_pareto}"
    print("[PASS] Official AA v5.1.1 Preset (42 configs): Exact scores, costs, Ember floor, and 12-step multi-effort Pareto frontier verified:")
    print("       " + " -> ".join(aa_pareto))

    # 1b. Test Official AA v5.1.1 Preset with Vals-matched-only toggle
    aa_matched_results = evaluate_models(data, aa_weights, include_lower_efforts=False)
    assert len(aa_matched_results) == 12, f"Expected 12 Vals-matched AA configs, got {len(aa_matched_results)}"
    aa_matched_pareto = [r["id"] for r in sorted(aa_matched_results, key=lambda x: x["cost_per_task"]) if r["is_pareto"]]
    expected_aa_matched_pareto = [
        "muse_ember_1_1_max",
        "gpt_6_1_terra_max",
        "gpt_6_2_sol_max",
        "claude_opus_5_6_high",
    ]
    assert aa_matched_pareto == expected_aa_matched_pareto, f"AA Vals-matched Pareto mismatch: {aa_matched_pareto} != {expected_aa_matched_pareto}"
    print("[PASS] Official AA v5.1.1 Vals-Matched toggle (12 models): 4-step Pareto frontier verified.")

    # 1c. Verify cost_per_success is invariant between raw and minmax score modes
    aa_minmax_results = evaluate_models(data, aa_weights, score_mode="minmax", cost_mode="per_success")
    raw_cps = {r["id"]: r["cost_per_success"] for r in aa_results}
    minmax_cps = {r["id"]: r["cost_per_success"] for r in aa_minmax_results}
    assert raw_cps == minmax_cps, f"cost_per_success mismatch between raw and minmax modes: {raw_cps} != {minmax_cps}"
    print("[PASS] cost_per_success is identical across raw and minmax score modes.")

    # 1d. Verify Vals-matched reasoning effort alignment for models evaluated at High on Vals
    vals_matched_efforts = {r["id"]: r["effort"] for r in aa_matched_results}
    expected_efforts = {
        "claude_opus_5_6_high": "High",
        "claude_sonnet_5_6_high": "High",
        "claude_fable_5_2_high": "High",
        "gemini_helium_high": "High",
        "gemini_4_carbon_high": "High",
        "gemini_4_neon_xhigh": "XHigh",
        "gpt_6_3_astra_max": "Max",
        "gpt_6_2_sol_max": "Max",
        "gpt_6_1_terra_max": "Max",
        "muse_wonder_full": "Max",
        "muse_ember_1_1_max": "Max",
        "deepseek_v4_1_flash_1214_max": "Max",
    }
    assert vals_matched_efforts == expected_efforts, f"Vals-matched effort mapping mismatch: {vals_matched_efforts} != {expected_efforts}"
    aa_only_ids = {r["id"] for r in aa_results if r["aa_only"]}
    for required_variant in (
        "claude_opus_5_6_max",
        "claude_sonnet_5_6_max",
        "claude_fable_5_2_max",
        "gemini_helium_xhigh",
        "gpt_6_3_astra_persistent",
        "deepseek_v4_1_flash_1214_high",
    ):
        assert required_variant in aa_only_ids, f"Expected AA-only variant {required_variant} to be present"
    print("[PASS] All 12 primary models match their verified Vals Index reasoning efforts; additional AA-only variants verified.")

    # 2. Test AA (No-Sci) Preset (Multi-Effort, 0% Science, 0% Vals)
    aa_nosci_weights = get_preset_weights(data, "aa_no_science")
    for b in data["sub_benchmarks"]:
        if b["category"] == "Science" or b["source"] == "Vals Index":
            assert aa_nosci_weights[b["id"]] == 0.0, f"Expected 0 weight for {b['id']} in aa_no_science"
    aa_nosci_results = evaluate_models(data, aa_nosci_weights)
    assert len(aa_nosci_results) == 42, f"Expected 42 configs in aa_no_science, got {len(aa_nosci_results)}"
    aa_nosci_pareto_rows = [r for r in sorted(aa_nosci_results, key=lambda x: x["cost_per_task"]) if r["is_pareto"]]
    assert len(aa_nosci_pareto_rows) >= 5, f"Unexpectedly few Pareto models in aa_no_science: {len(aa_nosci_pareto_rows)}"
    for i in range(1, len(aa_nosci_pareto_rows)):
        assert aa_nosci_pareto_rows[i]["score"] > aa_nosci_pareto_rows[i - 1]["score"]
        assert aa_nosci_pareto_rows[i]["cost_per_task"] >= aa_nosci_pareto_rows[i - 1]["cost_per_task"]
    aa_nosci_pareto = [r["id"] for r in aa_nosci_pareto_rows]
    print(f"[PASS] AA (No-Sci) Preset (42 configs): {len(aa_nosci_pareto)}-step multi-effort Pareto frontier verified:")
    print("       " + " -> ".join(aa_nosci_pareto))

    # 3. Test Official Vals v2.3 Preset (Vals-matched only)
    vals_weights = get_preset_weights(data, "vals")
    vals_results = evaluate_models(data, vals_weights)
    assert len(vals_results) == 12, f"Expected 12 Vals-matched models for Vals preset, got {len(vals_results)}"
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
        "gemini_helium_high",
        "gpt_6_2_sol_max",
        "claude_sonnet_5_6_high",
        "gemini_4_neon_xhigh",
        "claude_opus_5_6_high",
        "claude_fable_5_2_high",
        "gpt_6_3_astra_max",
    ]
    assert vals_pareto == expected_vals_pareto, f"Vals Pareto frontier mismatch: {vals_pareto} != {expected_vals_pareto}"
    print("[PASS] Official Vals v2.3 Preset (12 Vals-matched models): Exact scores, costs, and 8-step Pareto frontier verified:")
    print("       " + " -> ".join(vals_pareto))

    # 4. Test Harmonized (0% Science) Preset (Vals-matched only)
    harm_weights = get_preset_weights(data, "harmonized_no_science")
    harm_results = evaluate_models(data, harm_weights)
    assert len(harm_results) == 12, f"Expected 12 Vals-matched models for Harmonized preset, got {len(harm_results)}"
    assert all(not r["aa_only"] for r in harm_results), "Harmonized preset must exclude aa_only models"
    harm_pareto = [r["id"] for r in sorted(harm_results, key=lambda x: x["cost_per_task"]) if r["is_pareto"]]
    expected_harm_pareto = [
        "muse_ember_1_1_max",
        "deepseek_v4_1_flash_1214_max",
        "gpt_6_1_terra_max",
        "gemini_helium_high",
        "gpt_6_2_sol_max",
        "claude_sonnet_5_6_high",
        "claude_opus_5_6_high",
    ]
    assert harm_pareto == expected_harm_pareto, f"Harmonized Pareto frontier mismatch: {harm_pareto} != {expected_harm_pareto}"
    print("[PASS] Harmonized (0% Science) Preset (12 Vals-matched models): 7-step Pareto frontier verified:")
    print("       " + " -> ".join(harm_pareto))


if __name__ == "__main__":
    run_tests()
