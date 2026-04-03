"""
Cricket Data Analysis - Exploratory Data Analysis (EDA)
Author: Prasanna Kumar Malapati
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_processed(filepath: str) -> pd.DataFrame:
    return pd.read_csv(filepath)

def summary_stats(df: pd.DataFrame):
    """Print summary statistics."""
    print("=== Dataset Shape ===")
    print(df.shape)
    print("\n=== Data Types ===")
    print(df.dtypes)
    print("\n=== Descriptive Statistics ===")
    print(df.describe())
    print("\n=== Missing Values ===")
    print(df.isnull().sum())

def plot_top_batsmen(df: pd.DataFrame, top_n: int = 10):
    """Bar chart of top run scorers."""
    if "player" not in df.columns or "runs" not in df.columns:
        print("Columns 'player' and 'runs' not found. Skipping plot.")
        return

    top = df.groupby("player")["runs"].sum().nlargest(top_n).reset_index()

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(top["player"], top["runs"], color="#1a73e8")
    ax.set_xlabel("Total Runs")
    ax.set_title(f"Top {top_n} Run Scorers")
    ax.invert_yaxis()
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/top_batsmen.png", dpi=150)
    plt.close()
    print("Saved: top_batsmen.png")

def plot_strike_rate_distribution(df: pd.DataFrame):
    """Histogram of strike rates."""
    if "strike_rate" not in df.columns:
        print("Column 'strike_rate' not found. Skipping plot.")
        return

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["strike_rate"].dropna(), bins=30, color="#34a853", edgecolor="white")
    ax.set_xlabel("Strike Rate")
    ax.set_ylabel("Frequency")
    ax.set_title("Distribution of Batting Strike Rates")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/strike_rate_distribution.png", dpi=150)
    plt.close()
    print("Saved: strike_rate_distribution.png")

def plot_wickets_vs_economy(df: pd.DataFrame):
    """Scatter: wickets vs economy rate."""
    if "wickets" not in df.columns or "economy_rate" not in df.columns:
        print("Bowling columns not found. Skipping plot.")
        return

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(df["economy_rate"], df["wickets"], alpha=0.6, color="#ea4335")
    ax.set_xlabel("Economy Rate")
    ax.set_ylabel("Wickets")
    ax.set_title("Wickets vs Economy Rate")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/wickets_vs_economy.png", dpi=150)
    plt.close()
    print("Saved: wickets_vs_economy.png")

def correlation_heatmap(df: pd.DataFrame):
    """Heatmap of numeric correlations."""
    numeric_df = df.select_dtypes(include=[np.number])
    corr = numeric_df.corr()

    fig, ax = plt.subplots(figsize=(10, 8))
    im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right", fontsize=9)
    ax.set_yticklabels(corr.columns, fontsize=9)
    plt.colorbar(im, ax=ax)
    ax.set_title("Correlation Heatmap - Cricket Metrics")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/correlation_heatmap.png", dpi=150)
    plt.close()
    print("Saved: correlation_heatmap.png")

if __name__ == "__main__":
    df = load_processed("data/processed/cricket_data_cleaned.csv")
    summary_stats(df)
    plot_top_batsmen(df)
    plot_strike_rate_distribution(df)
    plot_wickets_vs_economy(df)
    correlation_heatmap(df)
