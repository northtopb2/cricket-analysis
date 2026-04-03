"""
Cricket Data Analysis - Predictive ML Model
Predicts player performance category (High / Medium / Low)
Author: Prasanna Kumar Malapati
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import os

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data(filepath: str) -> pd.DataFrame:
    return pd.read_csv(filepath)


def label_performance(df: pd.DataFrame, target_col: str = "runs") -> pd.DataFrame:
    """
    Create a target label based on run percentiles.
    High  = top 33%, Medium = mid 33%, Low = bottom 33%
    """
    df = df.copy()
    bins = df[target_col].quantile([0, 0.33, 0.66, 1.0]).values
    df["performance_label"] = pd.cut(
        df[target_col],
        bins=bins,
        labels=["Low", "Medium", "High"],
        include_lowest=True,
    )
    return df


def prepare_features(df: pd.DataFrame, feature_cols: list, target: str):
    """Select features and encode target."""
    df = df.dropna(subset=feature_cols + [target])
    X = df[feature_cols]
    le = LabelEncoder()
    y = le.fit_transform(df[target])
    return X, y, le


def train_models(X_train, y_train):
    """Train Random Forest and Logistic Regression."""
    models = {
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "Logistic Regression": LogisticRegression(max_iter=500, random_state=42),
    }
    trained = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        trained[name] = model
        print(f"Trained: {name}")
    return trained


def evaluate_models(models: dict, X_test, y_test, label_encoder):
    """Print classification reports and confusion matrices."""
    for name, model in models.items():
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        print(f"\n=== {name} ===")
        print(f"Accuracy: {acc:.4f}")
        print(classification_report(y_test, y_pred, target_names=label_encoder.classes_))

        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        fig, ax = plt.subplots(figsize=(6, 5))
        im = ax.imshow(cm, cmap="Blues")
        ax.set_xticks(range(len(label_encoder.classes_)))
        ax.set_yticks(range(len(label_encoder.classes_)))
        ax.set_xticklabels(label_encoder.classes_)
        ax.set_yticklabels(label_encoder.classes_)
        ax.set_xlabel("Predicted")
        ax.set_ylabel("Actual")
        ax.set_title(f"Confusion Matrix - {name}")
        plt.colorbar(im, ax=ax)
        plt.tight_layout()
        safe_name = name.replace(" ", "_").lower()
        plt.savefig(f"{OUTPUT_DIR}/confusion_matrix_{safe_name}.png", dpi=150)
        plt.close()
        print(f"Saved confusion matrix for {name}")


def plot_feature_importance(rf_model, feature_cols: list):
    """Bar chart of feature importances from Random Forest."""
    importances = pd.Series(rf_model.feature_importances_, index=feature_cols)
    importances = importances.sort_values(ascending=True)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(importances.index, importances.values, color="#1a73e8")
    ax.set_title("Feature Importances - Random Forest")
    ax.set_xlabel("Importance Score")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/feature_importance.png", dpi=150)
    plt.close()
    print("Saved: feature_importance.png")


if __name__ == "__main__":
    df = load_data("data/processed/cricket_data_cleaned.csv")

    # Define feature columns — adjust to match your dataset
    FEATURE_COLS = ["strike_rate", "batting_average", "economy_rate", "bowling_average", "wickets"]
    FEATURE_COLS = [c for c in FEATURE_COLS if c in df.columns]

    if not FEATURE_COLS:
        print("No matching feature columns found. Please check your dataset column names.")
    else:
        df = label_performance(df, target_col="runs")
        X, y, le = prepare_features(df, FEATURE_COLS, "performance_label")

        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42, stratify=y
        )

        models = train_models(X_train, y_train)
        evaluate_models(models, X_test, y_test, le)
        plot_feature_importance(models["Random Forest"], FEATURE_COLS)
