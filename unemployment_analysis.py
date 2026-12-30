"""Explore unemployment indicators in the India dataset.

Run:
    pip install -r requirements.txt
    python unemployment_analysis.py

The script expects "Unemployment in India.csv" beside this file.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


DATA_FILE = Path(__file__).with_name("Unemployment in India.csv")
OUTPUT_DIR = Path(__file__).with_name("outputs")
RATE_COLUMN = "Estimated Unemployment Rate (%)"


def load_data() -> pd.DataFrame:
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE.name}. "
            "Place the CSV beside unemployment_analysis.py."
        )

    df = pd.read_csv(DATA_FILE)
    df.columns = df.columns.str.strip()

    required = {"Region", "Date", RATE_COLUMN}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
    df[RATE_COLUMN] = pd.to_numeric(df[RATE_COLUMN], errors="coerce")
    df = df.dropna(subset=["Region", "Date", RATE_COLUMN]).copy()
    return df


def main() -> None:
    df = load_data()
    OUTPUT_DIR.mkdir(exist_ok=True)

    print(f"Dataset shape after cleaning: {df.shape}")
    print(f"Date range: {df['Date'].min():%d %b %Y} to {df['Date'].max():%d %b %Y}")
    print(f"Overall mean estimated unemployment rate: {df[RATE_COLUMN].mean():.2f}%")

    regional = (
        df.groupby("Region")[RATE_COLUMN]
        .mean()
        .sort_values(ascending=False)
    )
    print("\n10 regions with the highest average estimated unemployment rate:")
    print(regional.head(10).round(2).to_string())

    fig, ax = plt.subplots(figsize=(10, 6))
    regional.head(10).sort_values().plot(kind="barh", ax=ax, color="#3977a8")
    ax.set_title("Regions with Highest Average Estimated Unemployment Rate")
    ax.set_xlabel("Average estimated unemployment rate (%)")
    ax.set_ylabel("Region")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "top_10_regions.png", dpi=160)
    plt.close(fig)

    monthly = df.groupby("Date")[RATE_COLUMN].mean().sort_index()
    fig, ax = plt.subplots(figsize=(10, 5))
    monthly.plot(ax=ax, marker="o", linewidth=2, color="#3977a8")
    ax.set_title("Average Estimated Unemployment Rate Over Time")
    ax.set_xlabel("Date")
    ax.set_ylabel("Estimated unemployment rate (%)")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "unemployment_trend.png", dpi=160)
    plt.close(fig)

    print(f"\nCharts saved in: {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
