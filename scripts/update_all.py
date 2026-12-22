"""
One-click build, HTML sync, CSV export, and Pareto verification pipeline.

Usage:
    python scripts/update_all.py
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_JSON = ROOT / "data" / "benchmark_data.json"
INDEX_HTML = ROOT / "index.html"


def sync_json_into_html(html_path: Path, data: dict) -> None:
    """Injects SUB_BENCHMARKS and MODELS from benchmark_data.json into the target HTML file."""
    if not html_path.exists():
        return
    html_text = html_path.read_text(encoding="utf-8")

    sub_js = "    const SUB_BENCHMARKS = " + json.dumps(data["sub_benchmarks"], indent=6) + ";"
    models_js = "    const MODELS = " + json.dumps(data["models"], indent=6) + ";"

    # Replace SUB_BENCHMARKS block
    html_text, n_sub = re.subn(
        r"    const SUB_BENCHMARKS = \[.*?\r?\n\s*\];",
        lambda _: sub_js,
        html_text,
        count=1,
        flags=re.DOTALL,
    )
    # Replace MODELS block
    html_text, n_mod = re.subn(
        r"    const MODELS = \[.*?\r?\n\s*\];",
        lambda _: models_js,
        html_text,
        count=1,
        flags=re.DOTALL,
    )

    if n_sub == 1 and n_mod == 1:
        html_path.write_text(html_text, encoding="utf-8")
        print(f"[OK] Synced SUB_BENCHMARKS and MODELS into {html_path}")
    else:
        print(f"[WARN] Could not match SUB_BENCHMARKS ({n_sub}) or MODELS ({n_mod}) in {html_path}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")

    print("1. Rebuilding dataset (scripts/build_dataset.py)...")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_dataset.py")], check=True)

    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))

    print("2. Syncing standalone web application (index.html)...")
    sync_json_into_html(INDEX_HTML, data)

    print("3. Exporting default Harmonized Leaderboard CSV (data/harmonized_leaderboard.csv)...")
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "calculate_benchmark.py"),
            "--preset",
            "harmonized_no_science",
            "--export-csv",
            str(ROOT / "data" / "harmonized_leaderboard.csv"),
        ],
        check=True,
    )

    print("4. Running Pareto frontier verification tests (scripts/test_pareto_frontiers.py)...")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "test_pareto_frontiers.py")], check=True)

    print("\nAll benchmark data, HTML views, CSV exports, and Pareto frontier tests are up to date!")


if __name__ == "__main__":
    main()
