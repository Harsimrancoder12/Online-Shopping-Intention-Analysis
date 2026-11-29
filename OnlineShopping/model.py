"""
Online Shopping Intention Analysis - ML Pipeline & Visualization Generator.

Trains and evaluates Logistic Regression, Decision Tree, and Random Forest
classifiers on the UCI Online Shoppers Purchasing Intention dataset,
generates Matplotlib/Seaborn EDA and evaluation charts, and persists the
trained model bundle for the Flask dashboard.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "online_shoppers_intention.csv"
CHARTS_DIR = BASE_DIR / "static" / "charts"
BUNDLE_PATH = BASE_DIR / "model_bundle.joblib"

NUMERIC_FEATURES = [
    "Administrative",
    "Administrative_Duration",
    "Informational",
    "Informational_Duration",
    "ProductRelated",
    "ProductRelated_Duration",
    "BounceRates",
    "ExitRates",
    "PageValues",
    "SpecialDay",
    "Weekend",
]

CATEGORICAL_FEATURES = [
    "Month",
    "VisitorType",
    "OperatingSystems",
    "Browser",
    "Region",
    "TrafficType",
]

ALL_INPUT_FEATURES = [
    "Administrative",
    "Administrative_Duration",
    "Informational",
    "Informational_Duration",
    "ProductRelated",
    "ProductRelated_Duration",
    "BounceRates",
    "ExitRates",
    "PageValues",
    "SpecialDay",
    "Month",
    "OperatingSystems",
    "Browser",
    "Region",
    "TrafficType",
    "VisitorType",
    "Weekend",
]

MONTH_ORDER = ["Feb", "Mar", "May", "June", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

MODEL_LABELS = {
    "logistic_regression": "Logistic Regression",
    "decision_tree": "Decision Tree",
    "random_forest": "Random Forest",
}

MODEL_COLORS = {
    "Logistic Regression": "#3b82f6",
    "Decision Tree": "#f59e0b",
    "Random Forest": "#10b981",
}


def _to_bool_int(series: pd.Series) -> pd.Series:
    """Convert boolean or string TRUE/FALSE series to integer 0/1."""
    if series.dtype == bool:
        return series.astype(int)
    return (
        series.astype(str)
        .str.strip()
        .str.upper()
        .map({"TRUE": 1, "1": 1, "YES": 1, "FALSE": 0, "0": 0, "NO": 0})
        .fillna(0)
        .astype(int)
    )


def load_dataset(csv_path: Path = DATASET_PATH) -> pd.DataFrame:
    """Load and clean the online shoppers intention CSV dataset."""
    df = pd.read_csv(csv_path)
    df = df.dropna().copy()
    df["Weekend"] = _to_bool_int(df["Weekend"])
    df["Revenue"] = _to_bool_int(df["Revenue"])
    for col in CATEGORICAL_FEATURES:
        df[col] = df[col].astype(str).str.strip()
    return df


def prepare_input_dataframe(record: dict[str, Any]) -> pd.DataFrame:
    """Normalize a single visitor session dictionary into a model-ready DataFrame."""
    cleaned: dict[str, Any] = {}
    for col in NUMERIC_FEATURES:
        if col == "Weekend":
            val = record.get(col, 0)
            if isinstance(val, bool):
                cleaned[col] = int(val)
            elif isinstance(val, str):
                cleaned[col] = 1 if val.strip().lower() in {"true", "1", "yes", "on"} else 0
            else:
                cleaned[col] = int(float(val))
        else:
            cleaned[col] = float(record.get(col, 0.0))

    for col in CATEGORICAL_FEATURES:
        cleaned[col] = str(record.get(col, "")).strip()

    return pd.DataFrame([cleaned])[NUMERIC_FEATURES + CATEGORICAL_FEATURES]


def _build_preprocessor() -> ColumnTransformer:
    """Create the scikit-learn feature preprocessing transformer."""
    return ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERIC_FEATURES),
            (
                "cat",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False),
                CATEGORICAL_FEATURES,
            ),
        ],
        remainder="drop",
    )


def _configure_plot_style() -> None:
    """Set consistent Matplotlib/Seaborn styling matching the web dashboard."""
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update(
        {
            "figure.facecolor": "#ffffff",
            "axes.facecolor": "#f8fafc",
            "axes.edgecolor": "#cbd5e1",
            "axes.labelcolor": "#1e293b",
            "text.color": "#0f172a",
            "xtick.color": "#475569",
            "ytick.color": "#475569",
            "grid.color": "#e2e8f0",
            "grid.linestyle": "--",
            "grid.alpha": 0.7,
            "font.sans-serif": ["DejaVu Sans", "Segoe UI", "Arial"],
        }
    )


def _generate_eda_charts(df: pd.DataFrame, charts_dir: Path) -> None:
    """Generate exploratory data analysis charts using Matplotlib and Seaborn."""
    _configure_plot_style()

    # 1. Multi-panel Conversion Drivers
    fig, axes = plt.subplots(2, 2, figsize=(13, 9.5), dpi=150)
    fig.suptitle(
        "Online Shoppers Behavior & Purchase Conversion Drivers",
        fontsize=15,
        fontweight="bold",
        y=0.98,
    )

    # Panel A: Revenue distribution
    rev_counts = df["Revenue"].value_counts().sort_index()
    labels = ["No Purchase (False)", "Purchase (True)"]
    colors = ["#64748b", "#10b981"]
    bars = axes[0, 0].bar(labels, rev_counts.values, color=colors, width=0.55)
    axes[0, 0].set_title("Session Outcome Distribution", fontweight="bold", pad=10)
    axes[0, 0].set_ylabel("Number of Sessions")
    for bar, count in zip(bars, rev_counts.values):
        pct = count / len(df) * 100
        axes[0, 0].text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 180,
            f"{count:,}\n({pct:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
        )
    axes[0, 0].set_ylim(0, rev_counts.max() * 1.18)

    # Panel B: Monthly conversion rate
    month_conv = (
        df.groupby("Month")["Revenue"]
        .agg(["mean", "count"])
        .reindex([m for m in MONTH_ORDER if m in df["Month"].unique()])
    )
    month_pct = month_conv["mean"] * 100
    sns.barplot(
        x=month_pct.index,
        y=month_pct.values,
        ax=axes[0, 1],
        hue=month_pct.index,
        palette="viridis",
        legend=False,
    )
    axes[0, 1].set_title("Purchase Conversion Rate by Month (%)", fontweight="bold", pad=10)
    axes[0, 1].set_xlabel("Month")
    axes[0, 1].set_ylabel("Conversion Rate (%)")
    for idx, val in enumerate(month_pct.values):
        axes[0, 1].text(idx, val + 0.5, f"{val:.1f}%", ha="center", fontsize=8.5, fontweight="bold")
    axes[0, 1].set_ylim(0, month_pct.max() * 1.18)

    # Panel C: VisitorType conversion rate
    vis_conv = (
        df.groupby("VisitorType")["Revenue"]
        .mean()
        .mul(100)
        .sort_values(ascending=False)
    )
    sns.barplot(
        x=vis_conv.index,
        y=vis_conv.values,
        ax=axes[1, 0],
        hue=vis_conv.index,
        palette=["#3b82f6", "#06b6d4", "#8b5cf6"][: len(vis_conv)],
        legend=False,
    )
    axes[1, 0].set_title("Conversion Rate by Visitor Type (%)", fontweight="bold", pad=10)
    axes[1, 0].set_xlabel("Visitor Type")
    axes[1, 0].set_ylabel("Conversion Rate (%)")
    for idx, val in enumerate(vis_conv.values):
        axes[1, 0].text(idx, val + 0.5, f"{val:.1f}%", ha="center", fontsize=9, fontweight="bold")
    axes[1, 0].set_ylim(0, vis_conv.max() * 1.18)

    # Panel D: PageValues comparison (capped at 95th percentile for readability)
    plot_df = df.copy()
    plot_df["Outcome"] = plot_df["Revenue"].map({0: "No Purchase", 1: "Purchase"})
    p95 = float(np.percentile(plot_df["PageValues"], 97))
    trimmed = plot_df[plot_df["PageValues"] <= max(p95, 1.0)]
    sns.boxplot(
        data=trimmed,
        x="Outcome",
        y="PageValues",
        hue="Outcome",
        palette={"No Purchase": "#94a3b8", "Purchase": "#10b981"},
        legend=False,
        ax=axes[1, 1],
        width=0.45,
    )
    axes[1, 1].set_title("PageValues Impact on Purchase (<=97th pct)", fontweight="bold", pad=10)
    axes[1, 1].set_xlabel("")
    axes[1, 1].set_ylabel("Page Value Score")

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(charts_dir / "eda_conversion_drivers.png", dpi=150)
    plt.close(fig)

    # 2. Correlation Heatmap
    corr_cols = [
        "Administrative",
        "Administrative_Duration",
        "Informational",
        "Informational_Duration",
        "ProductRelated",
        "ProductRelated_Duration",
        "BounceRates",
        "ExitRates",
        "PageValues",
        "SpecialDay",
        "Weekend",
        "Revenue",
    ]
    corr_matrix = df[corr_cols].corr()
    fig, ax = plt.subplots(figsize=(10.5, 8.2), dpi=150)
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
    sns.heatmap(
        corr_matrix,
        mask=mask,
        annot=True,
        fmt=".2f",
        cmap="RdBu_r",
        center=0,
        linewidths=0.5,
        cbar_kws={"shrink": 0.8},
        annot_kws={"size": 8.5},
        ax=ax,
    )
    ax.set_title(
        "Behavioral Feature Correlation Matrix with Purchase Revenue",
        fontsize=13,
        fontweight="bold",
        pad=14,
    )
    plt.xticks(rotation=35, ha="right", fontsize=9)
    plt.yticks(fontsize=9)
    plt.tight_layout()
    fig.savefig(charts_dir / "correlation_heatmap.png", dpi=150)
    plt.close(fig)


def _generate_model_charts(
    results: list[dict[str, Any]],
    roc_data: dict[str, tuple[np.ndarray, np.ndarray, float]],
    feature_importances: list[tuple[str, float]],
    charts_dir: Path,
) -> None:
    """Generate model comparison, ROC curves, confusion matrices, and feature importance charts."""
    _configure_plot_style()

    # 3. Model Comparison Grouped Bar Chart
    metrics_df = pd.DataFrame(
        [
            {
                "Model": r["display_name"],
                "Accuracy": r["accuracy"] * 100,
                "Precision": r["precision"] * 100,
                "Recall": r["recall"] * 100,
                "F1 Score": r["f1"] * 100,
                "ROC-AUC": r["roc_auc"] * 100,
            }
            for r in results
        ]
    )
    melted = metrics_df.melt(id_vars="Model", var_name="Metric", value_name="Score")
    fig, ax = plt.subplots(figsize=(11, 5.8), dpi=150)
    sns.barplot(
        data=melted,
        x="Metric",
        y="Score",
        hue="Model",
        palette=MODEL_COLORS,
        ax=ax,
    )
    ax.set_title(
        "Classifier Performance Benchmark (%)",
        fontsize=13.5,
        fontweight="bold",
        pad=28,
    )
    ax.set_ylim(0, 108)
    ax.set_ylabel("Score (%)")
    ax.set_xlabel("")
    ax.legend(
        title=None,
        frameon=True,
        loc="upper center",
        bbox_to_anchor=(0.5, 1.08),
        ncol=3,
    )
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f", fontsize=8, padding=2)
    plt.tight_layout()
    fig.savefig(charts_dir / "model_comparison.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # 4. ROC Curves
    fig, ax = plt.subplots(figsize=(7.5, 6), dpi=150)
    for display_name, (fpr, tpr, auc_score) in roc_data.items():
        ax.plot(
            fpr,
            tpr,
            lw=2.4,
            color=MODEL_COLORS.get(display_name, "#0ea5e9"),
            label=f"{display_name} (AUC = {auc_score:.3f})",
        )
    ax.plot([0, 1], [0, 1], linestyle="--", color="#94a3b8", lw=1.5, label="Random Baseline (0.500)")
    ax.set_title("ROC Curves Across Trained Classifiers", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.legend(loc="lower right", frameon=True)
    plt.tight_layout()
    fig.savefig(charts_dir / "roc_curves.png", dpi=150)
    plt.close(fig)

    # 5. Confusion Matrices
    fig, axes = plt.subplots(1, len(results), figsize=(14, 4.4), dpi=150)
    fig.suptitle("Test Set Confusion Matrices", fontsize=13.5, fontweight="bold", y=1.01)
    for ax, r in zip(axes, results):
        cm = np.array(r["confusion_matrix"])
        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Blues",
            cbar=False,
            xticklabels=["No Purchase", "Purchase"],
            yticklabels=["No Purchase", "Purchase"],
            annot_kws={"size": 11, "weight": "bold"},
            ax=ax,
        )
        ax.set_title(f"{r['display_name']}\n(Acc: {r['accuracy'] * 100:.1f}%)", fontweight="bold")
        ax.set_xlabel("Predicted")
        ax.set_ylabel("Actual")
    plt.tight_layout()
    fig.savefig(charts_dir / "confusion_matrices.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # 6. Top Feature Importances (Random Forest)
    top_feats = feature_importances[:12]
    feat_names = [f[0] for f in reversed(top_feats)]
    feat_vals = [f[1] * 100 for f in reversed(top_feats)]
    fig, ax = plt.subplots(figsize=(9.5, 5.8), dpi=150)
    bars = ax.barh(feat_names, feat_vals, color="#0ea5e9", height=0.62)
    ax.set_title(
        "Top 12 Predictive Features (Random Forest Importance)",
        fontsize=13,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel("Relative Importance (%)")
    for bar, val in zip(bars, feat_vals):
        ax.text(val + 0.4, bar.get_y() + bar.get_height() / 2, f"{val:.1f}%", va="center", fontsize=8.5)
    ax.set_xlim(0, max(feat_vals) * 1.16)
    plt.tight_layout()
    fig.savefig(charts_dir / "feature_importance.png", dpi=150)
    plt.close(fig)


def _compute_eda_summary(df: pd.DataFrame) -> dict[str, Any]:
    """Compute summary statistics and chart-ready series from the dataset."""
    buyers = df[df["Revenue"] == 1]
    non_buyers = df[df["Revenue"] == 0]

    month_stats = []
    for m in MONTH_ORDER:
        sub = df[df["Month"] == m]
        if len(sub) > 0:
            month_stats.append(
                {
                    "month": m,
                    "sessions": int(len(sub)),
                    "purchases": int(sub["Revenue"].sum()),
                    "conversion_rate": round(float(sub["Revenue"].mean() * 100), 2),
                }
            )

    visitor_stats = []
    for vt, sub in df.groupby("VisitorType"):
        visitor_stats.append(
            {
                "visitor_type": str(vt),
                "sessions": int(len(sub)),
                "share_pct": round(float(len(sub) / len(df) * 100), 1),
                "conversion_rate": round(float(sub["Revenue"].mean() * 100), 2),
            }
        )
    visitor_stats.sort(key=lambda x: x["conversion_rate"], reverse=True)

    weekend_stats = {
        "weekday_conv": round(float(df[df["Weekend"] == 0]["Revenue"].mean() * 100), 2),
        "weekend_conv": round(float(df[df["Weekend"] == 1]["Revenue"].mean() * 100), 2),
    }

    return {
        "total_sessions": int(len(df)),
        "total_features": len(ALL_INPUT_FEATURES),
        "purchase_count": int(len(buyers)),
        "non_purchase_count": int(len(non_buyers)),
        "conversion_rate": round(float(df["Revenue"].mean() * 100), 2),
        "avg_page_value_buyer": round(float(buyers["PageValues"].mean()), 2),
        "avg_page_value_non_buyer": round(float(non_buyers["PageValues"].mean()), 2),
        "avg_product_pages_buyer": round(float(buyers["ProductRelated"].mean()), 1),
        "avg_product_pages_non_buyer": round(float(non_buyers["ProductRelated"].mean()), 1),
        "avg_product_duration_buyer": round(float(buyers["ProductRelated_Duration"].mean()), 1),
        "avg_product_duration_non_buyer": round(float(non_buyers["ProductRelated_Duration"].mean()), 1),
        "avg_bounce_rate_buyer": round(float(buyers["BounceRates"].mean()), 4),
        "avg_bounce_rate_non_buyer": round(float(non_buyers["BounceRates"].mean()), 4),
        "avg_exit_rate_buyer": round(float(buyers["ExitRates"].mean()), 4),
        "avg_exit_rate_non_buyer": round(float(non_buyers["ExitRates"].mean()), 4),
        "month_stats": month_stats,
        "visitor_stats": visitor_stats,
        "weekend_stats": weekend_stats,
        "categories": {
            "Month": [m for m in MONTH_ORDER if m in df["Month"].unique()],
            "VisitorType": sorted(df["VisitorType"].unique().tolist()),
            "OperatingSystems": sorted(df["OperatingSystems"].unique().tolist(), key=lambda x: int(x)),
            "Browser": sorted(df["Browser"].unique().tolist(), key=lambda x: int(x)),
            "Region": sorted(df["Region"].unique().tolist(), key=lambda x: int(x)),
            "TrafficType": sorted(df["TrafficType"].unique().tolist(), key=lambda x: int(x)),
        },
    }


def _clean_feature_name(raw_name: str) -> str:
    """Format sklearn ColumnTransformer feature names for display."""
    if raw_name.startswith("num__"):
        return raw_name.replace("num__", "", 1)
    if raw_name.startswith("cat__"):
        return raw_name.replace("cat__", "", 1).replace("_", " = ", 1)
    return raw_name


def train_and_save(force: bool = True) -> dict[str, Any]:
    """Train all 3 classifiers, generate charts, and save the model bundle."""
    if BUNDLE_PATH.exists() and not force:
        return joblib.load(BUNDLE_PATH)

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    df = load_dataset(DATASET_PATH)

    X = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = df["Revenue"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    model_specs = {
        "logistic_regression": LogisticRegression(
            max_iter=1000, C=1.0, random_state=42
        ),
        "decision_tree": DecisionTreeClassifier(
            max_depth=8, min_samples_split=15, min_samples_leaf=8, random_state=42
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=250,
            max_depth=14,
            min_samples_leaf=3,
            random_state=42,
            n_jobs=-1,
        ),
    }

    trained_pipelines: dict[str, Pipeline] = {}
    metrics_list: list[dict[str, Any]] = []
    roc_data: dict[str, tuple[np.ndarray, np.ndarray, float]] = {}

    for key, estimator in model_specs.items():
        pipeline = Pipeline(
            steps=[
                ("preprocessor", _build_preprocessor()),
                ("classifier", estimator),
            ]
        )
        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)
        y_prob = pipeline.predict_proba(X_test)[:, 1]

        acc = float(accuracy_score(y_test, y_pred))
        prec = float(precision_score(y_test, y_pred, zero_division=0))
        rec = float(recall_score(y_test, y_pred, zero_division=0))
        f1 = float(f1_score(y_test, y_pred, zero_division=0))
        auc = float(roc_auc_score(y_test, y_prob))
        cm = confusion_matrix(y_test, y_pred).tolist()
        fpr, tpr, _ = roc_curve(y_test, y_prob)

        display_name = MODEL_LABELS[key]
        trained_pipelines[key] = pipeline
        roc_data[display_name] = (fpr, tpr, auc)
        metrics_list.append(
            {
                "key": key,
                "display_name": display_name,
                "accuracy": round(acc, 4),
                "precision": round(prec, 4),
                "recall": round(rec, 4),
                "f1": round(f1, 4),
                "roc_auc": round(auc, 4),
                "confusion_matrix": cm,
            }
        )

    # Identify best model by ROC-AUC then F1
    best_model_entry = max(metrics_list, key=lambda m: (m["roc_auc"], m["f1"]))
    best_model_key = best_model_entry["key"]

    # Extract Random Forest feature importances
    rf_pipeline = trained_pipelines["random_forest"]
    feature_names = rf_pipeline.named_steps["preprocessor"].get_feature_names_out()
    importances = rf_pipeline.named_steps["classifier"].feature_importances_
    feature_importances = sorted(
        [(_clean_feature_name(name), float(val)) for name, val in zip(feature_names, importances)],
        key=lambda item: item[1],
        reverse=True,
    )

    _generate_eda_charts(df, CHARTS_DIR)
    _generate_model_charts(metrics_list, roc_data, feature_importances, CHARTS_DIR)

    eda_summary = _compute_eda_summary(df)

    bundle = {
        "models": trained_pipelines,
        "metrics": metrics_list,
        "best_model_key": best_model_key,
        "feature_importances": [
            {"feature": name, "importance_pct": round(val * 100, 2)}
            for name, val in feature_importances[:15]
        ],
        "eda": eda_summary,
        "train_size": int(len(X_train)),
        "test_size": int(len(X_test)),
    }

    joblib.dump(bundle, BUNDLE_PATH)
    return bundle


def load_or_train_bundle() -> dict[str, Any]:
    """Load the persisted model bundle if available, otherwise train and save it."""
    if BUNDLE_PATH.exists():
        return joblib.load(BUNDLE_PATH)
    return train_and_save(force=True)


if __name__ == "__main__":
    bundle_result = train_and_save(force=True)
    print(f"Dataset split: train={bundle_result['train_size']}, test={bundle_result['test_size']}")
    print("Model Evaluation Summary:")
    for item in bundle_result["metrics"]:
        print(
            f"  - {item['display_name']}: "
            f"Acc={item['accuracy']*100:.2f}%, "
            f"Prec={item['precision']*100:.2f}%, "
            f"Rec={item['recall']*100:.2f}%, "
            f"F1={item['f1']*100:.2f}%, "
            f"AUC={item['roc_auc']:.4f}"
        )
    print(f"Best model selected: {MODEL_LABELS[bundle_result['best_model_key']]}")
