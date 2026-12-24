#!/usr/bin/env python3
"""
Harmonized AI Benchmark Calculator & Pareto Frontier Analyzer
Combines Artificial Analysis Intelligence Index v5.1.1 (9 sub-benchmarks)
and Vals Index v2.3 (8 sub-benchmarks, sharing Terminal-Bench 4.1)
with customizable sub-benchmark weights, per-task cost harmonization,
and multi-effort reasoning support for AA-only views.
"""

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Dict, List, Any

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "benchmark_data.json"


def load_benchmark_data(path: Path = DATA_PATH) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def is_aa_only_weighting(sub_benchmarks: List[Dict[str, Any]], weights: Dict[str, float]) -> bool:
    """Return True when no Vals-only sub-benchmark has positive weight."""
    return not any(
        max(0.0, weights.get(b["id"], 0.0)) > 0.0
        for b in sub_benchmarks
        if b["source"] == "Vals Index"
    )


def compute_sub_benchmark_stats(
    models: List[Dict[str, Any]],
    sub_benchmarks: List[Dict[str, Any]],
) -> Dict[str, Dict[str, float]]:
    """Compute min, max, mean, and std for each sub-benchmark across active models (ignoring None)."""
    stats = {}
    for b in sub_benchmarks:
        bid = b["id"]
        vals = [m["scores"][bid] for m in models if m["scores"].get(bid) is not None]
        if not vals:
            stats[bid] = {"min": 0.0, "max": 0.0, "mean": 0.0, "std": 1.0}
            continue
        mean = sum(vals) / len(vals)
        variance = sum((v - mean) ** 2 for v in vals) / len(vals)
        std = variance ** 0.5 if variance > 0 else 1.0
        stats[bid] = {
            "min": min(vals),
            "max": max(vals),
            "mean": mean,
            "std": std,
        }
    return stats


def evaluate_models(
    data: Dict[str, Any],
    weights: Dict[str, float],
    score_mode: str = "raw",  # "raw" (official linear 0-100%) or "minmax" (0-100 rescaled per benchmark)
    cost_mode: str = "per_task",  # "per_task" (weighted avg $/task) or "per_success" (cost / (score/100))
    include_lower_efforts: bool = True,
) -> List[Dict[str, Any]]:
    sub_benchmarks = data["sub_benchmarks"]
    all_models = data["models"]
    total_w = sum(max(0.0, weights.get(b["id"], 0.0)) for b in sub_benchmarks)
    if total_w <= 0:
        raise ValueError("Total weight across sub-benchmarks must be greater than 0.")

    aa_only_mode = is_aa_only_weighting(sub_benchmarks, weights)
    use_lower = aa_only_mode and include_lower_efforts
    models = [m for m in all_models if use_lower or not m.get("aa_only", False)]

    norm_weights = {b["id"]: max(0.0, weights.get(b["id"], 0.0)) / total_w for b in sub_benchmarks}
    stats = compute_sub_benchmark_stats(models, sub_benchmarks)

    results = []
    for m in models:
        comp_score = 0.0
        comp_raw_score = 0.0
        comp_cost = 0.0
        category_contributions = {}

        for b in sub_benchmarks:
            bid = b["id"]
            w = norm_weights[bid]
            if w <= 0:
                continue
            raw_s = m["scores"].get(bid)
            c_val = m["costs"].get(bid)
            if raw_s is None or c_val is None:
                raise ValueError(f"Model {m['id']} is missing score/cost for weighted benchmark {bid}.")

            if score_mode == "minmax":
                s_min, s_max = stats[bid]["min"], stats[bid]["max"]
                s_val = ((raw_s - s_min) / (s_max - s_min) * 100.0) if s_max > s_min else 50.0
            else:
                s_val = raw_s

            comp_score += w * s_val
            comp_raw_score += w * raw_s
            comp_cost += w * c_val

            cat = b["category"]
            if cat not in category_contributions:
                category_contributions[cat] = {"score_contrib": 0.0, "cost_contrib": 0.0, "weight": 0.0}
            category_contributions[cat]["score_contrib"] += w * s_val
            category_contributions[cat]["cost_contrib"] += w * c_val
            category_contributions[cat]["weight"] += w * 100.0

        cost_per_success = comp_cost / max(comp_raw_score / 100.0, 0.01)
        effective_cost = cost_per_success if cost_mode == "per_success" else comp_cost

        results.append({
            "id": m["id"],
            "name": m["name"],
            "family": m.get("family", m["short_name"]),
            "effort": m.get("effort", "Max"),
            "is_max_effort": m.get("is_max_effort", True),
            "is_vals_matched": m.get("is_vals_matched", not m.get("aa_only", False)),
            "aa_only": m.get("aa_only", False),
            "provider": m["provider"],
            "tier": m["tier"],
            "open_weights": m["open_weights"],
            "score": round(comp_score, 2),
            "cost_per_task": round(comp_cost, 4),
            "cost_per_success": round(cost_per_success, 3),
            "effective_cost": round(effective_cost, 4),
            "aa_official_score": m["aa_target_score"],
            "aa_official_cost": m["aa_target_cost"],
            "vals_official_score": m.get("vals_target_score"),
            "vals_official_cost": m.get("vals_target_cost"),
            "category_contributions": category_contributions,
            "is_pareto": False,
        })

    # Compute Pareto Frontier:
    # A model is Pareto-optimal if no other model has BOTH (score >= its score AND effective_cost <= its effective_cost)
    # with at least one strict inequality.
    sorted_by_cost = sorted(results, key=lambda x: (x["effective_cost"], -x["score"]))
    max_score_so_far = -1.0
    for r in sorted_by_cost:
        if r["score"] > max_score_so_far:
            r["is_pareto"] = True
            max_score_so_far = r["score"]

    # Sort overall leaderboard by score descending
    results.sort(key=lambda x: (-x["score"], x["effective_cost"]))
    for idx, r in enumerate(results, 1):
        r["rank"] = idx

    return results


def get_preset_weights(data: Dict[str, Any], preset: str) -> Dict[str, float]:
    sub_benchmarks = data["sub_benchmarks"]
    if preset == "aa":
        return {b["id"]: b["aa_weight"] for b in sub_benchmarks}
    elif preset == "aa_no_science":
        return {
            b["id"]: (0.0 if b["category"] == "Science" else b["aa_weight"] / 75.0 * 100.0)
            for b in sub_benchmarks
        }
    elif preset == "vals":
        return {b["id"]: b["vals_weight"] for b in sub_benchmarks}
    elif preset == "equal":
        return {b["id"]: 100.0 / len(sub_benchmarks) for b in sub_benchmarks}
    elif preset == "coding_heavy":
        w = {}
        for b in sub_benchmarks:
            if b["category"] == "Coding":
                w[b["id"]] = 15.0
            elif b["category"] == "Knowledge Work":
                w[b["id"]] = 8.0
            elif b["category"] == "General & Reasoning":
                w[b["id"]] = 8.0
            else:
                w[b["id"]] = 0.0
        return w
    else:  # "harmonized_no_science" (default)
        return {b["id"]: b["default_harmonized_weight"] for b in sub_benchmarks}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Harmonized AI Benchmark & Pareto Frontier Calculator")
    parser.add_argument(
        "--preset",
        choices=["harmonized_no_science", "aa", "aa_no_science", "vals", "equal", "coding_heavy"],
        default="harmonized_no_science",
        help="Weighting preset to use (default: harmonized_no_science with 0%% Science weight)"
    )
    parser.add_argument("--score-mode", choices=["raw", "minmax"], default="raw")
    parser.add_argument("--cost-mode", choices=["per_task", "per_success"], default="per_task")
    parser.add_argument(
        "--vals-matched-only",
        "--max-only",
        dest="vals_matched_only",
        action="store_true",
        help="Exclude additional AA-only effort variants even in AA-only presets (restrict to the 12 Vals-matched configs)"
    )
    parser.add_argument("--export-csv", type=str, help="Optional path to export results as CSV")
    args = parser.parse_args()

    data = load_benchmark_data()
    weights = get_preset_weights(data, args.preset)
    results = evaluate_models(
        data,
        weights,
        score_mode=args.score_mode,
        cost_mode=args.cost_mode,
        include_lower_efforts=not args.vals_matched_only,
    )

    print(
        f"\n=== Harmonized AI Benchmark Leaderboard "
        f"(Preset: {args.preset}, Score: {args.score_mode}, Cost: {args.cost_mode}, Models: {len(results)}) ==="
    )
    print(f"{'Rank':<5} {'Model':<35} {'Provider':<16} {'Score':>7} {'Cost/Task':>10} {'Cost/Succ':>10} {'Pareto':>8}")
    print("-" * 96)
    for r in results:
        pareto_str = "★ YES" if r["is_pareto"] else "no"
        print(
            f"{r['rank']:<5} {r['name']:<35} {r['provider']:<16} "
            f"{r['score']:>6.2f}% {'$' + format(r['cost_per_task'], '.2f'):>10} "
            f"{'$' + format(r['cost_per_success'], '.2f'):>10} {pareto_str:>8}"
        )

    if args.export_csv:
        with open(args.export_csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["rank", "name", "provider", "tier", "open_weights", "score", "cost_per_task", "cost_per_success", "is_pareto"]
            )
            writer.writeheader()
            for r in results:
                writer.writerow({k: r[k] for k in writer.fieldnames})
        print(f"\nExported CSV to {args.export_csv}")


if __name__ == "__main__":
    main()
