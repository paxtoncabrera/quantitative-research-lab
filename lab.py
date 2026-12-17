"""Offline time-series analysis. Run from the repository root."""
import argparse
import json
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure
from models.time_series import clean, summarize


def run(source, root=Path(".")):
    df = clean(pd.read_csv(source, skip_blank_lines=False))
    stats = summarize(df)
    stats["source"] = source.name
    stem = source.stem
    processed = root / "data" / "processed"
    reports = root / "reports"
    output = processed / (stem + ".csv")
    if output.resolve() == source.resolve():
        raise ValueError("Choose a source outside data/processed")
    processed.mkdir(parents=True, exist_ok=True)
    reports.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False)
    fig = Figure(figsize=(9, 4), layout="constrained")
    ax = fig.subplots()
    ax.plot(df.date, df.value, color="#174571", label="Observed")
    ax.plot(df.date, df.mean_3, color="#c45e22", label="Trailing mean (3 observations)")
    ax.set_title("Synthetic example" if stem == "sample" else stem)
    ax.set_ylabel("Value")
    ax.tick_params(axis="x", labelrotation=25)
    ax.legend()
    fig.savefig(reports / (stem + ".png"), dpi=150)
    summary = json.dumps(stats, indent=2, allow_nan=False)
    (reports / (stem + ".json")).write_text(summary + "\n", encoding="utf8")
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?", default=Path("experiments/sample.csv"))
    print(json.dumps(run(parser.parse_args().source), indent=2))
