"""
Cricket Data Analysis - Data Cleaning & Transformation
Author: Prasanna Kumar Malapati
"""

import pandas as pd
import numpy as np

def load_data(filepath: str) -> pd.DataFrame:
    """Load raw cricket dataset."""
    df = pd.read_csv(filepath)
    print(f"Loaded {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardise cricket performance data."""
    df = df.copy()

    # Drop full duplicates
    df.drop_duplicates(inplace=True)

    # Standardise column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Fill common nulls
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)

    categorical_cols = df.select_dtypes(include=["object"]).columns
    df[categorical_cols] = df[categorical_cols].fillna("Unknown")

    print("Data cleaned successfully.")
    return df

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create derived KPI columns for cricket performance."""
    df = df.copy()

    # Batting
    if "runs" in df.columns and "balls_faced" in df.columns:
        df["strike_rate"] = (df["runs"] / df["balls_faced"].replace(0, np.nan)) * 100
        df["strike_rate"] = df["strike_rate"].round(2)

    if "runs" in df.columns and "innings" in df.columns:
        df["batting_average"] = (df["runs"] / df["innings"].replace(0, np.nan)).round(2)

    # Bowling
    if "wickets" in df.columns and "runs_conceded" in df.columns:
        df["bowling_average"] = (df["runs_conceded"] / df["wickets"].replace(0, np.nan)).round(2)

    if "wickets" in df.columns and "overs_bowled" in df.columns:
        df["economy_rate"] = (df["runs_conceded"] / df["overs_bowled"].replace(0, np.nan)).round(2)

    print("Feature engineering complete.")
    return df

def save_processed(df: pd.DataFrame, output_path: str):
    """Save cleaned data to CSV."""
    df.to_csv(output_path, index=False)
    print(f"Saved processed data to: {output_path}")

if __name__ == "__main__":
    raw_path = "data/raw/cricket_data.csv"
    processed_path = "data/processed/cricket_data_cleaned.csv"

    df = load_data(raw_path)
    df = clean_data(df)
    df = engineer_features(df)
    save_processed(df, processed_path)
