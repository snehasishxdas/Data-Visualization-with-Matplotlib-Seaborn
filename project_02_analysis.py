from itertools import combinations
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "tips.csv"
DAY_ORDER = ["Thur", "Fri", "Sat", "Sun"]
DAY_PALETTE = dict(zip(DAY_ORDER, sns.color_palette("colorblind", n_colors=4)))
TIME_PALETTE = dict(zip(["Lunch", "Dinner"], sns.color_palette("colorblind", n_colors=2)))
INK = "#263238"
ACCENT = "#2878B5"


def load_data():
    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Dataset not found at {DATA_PATH}. Keep tips.csv beside this script."
        )

    data = pd.read_csv(DATA_PATH)
    required_columns = {
        "total_bill",
        "tip",
        "day",
        "time",
        "size",
    }
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")
    if data.empty:
        raise ValueError("The Tips dataset contains no rows.")
    return data


def analyze(data):
    numeric = data.select_dtypes(include="number")
    correlations = numeric.corr()
    pairs = [
        (abs(correlations.loc[first, second]), first, second, correlations.loc[first, second])
        for first, second in combinations(correlations.columns, 2)
    ]
    strongest = max(pairs, key=lambda pair: pair[0])

    median_tip_by_day = data.groupby("day")["tip"].median().reindex(DAY_ORDER).dropna()
    mean_bill_by_day = data.groupby("day")["total_bill"].mean().reindex(DAY_ORDER).dropna()
    count_by_day = data.groupby("day")["total_bill"].size().reindex(DAY_ORDER).dropna()
    under_25_pct = data["total_bill"].lt(25).mean() * 100

    return {
        "numeric": numeric,
        "correlations": correlations,
        "strongest": strongest,
        "median_tip_by_day": median_tip_by_day,
        "mean_bill_by_day": mean_bill_by_day,
        "count_by_day": count_by_day,
        "under_25_pct": under_25_pct,
        "bill_tip_correlation": correlations.loc["total_bill", "tip"],
    }


def plot_bill_histogram(ax, data, findings):
    sns.histplot(
        data=data,
        x="total_bill",
        bins=18,
        color=ACCENT,
        edgecolor="white",
        linewidth=0.7,
        ax=ax,
    )
    ax.axvline(25, color=INK, linestyle="--", linewidth=1.2, label="$25 reference")
    ax.set(
        title=f"{findings['under_25_pct']:.0f}% of bills are under $25",
        xlabel="Total bill (USD)",
        ylabel="Number of meals",
    )
    ax.legend(frameon=False)


def plot_tips_boxplot(ax, data, findings):
    sns.boxplot(
        data=data,
        x="day",
        y="tip",
        order=DAY_ORDER,
        hue="day",
        palette=DAY_PALETTE,
        legend=False,
        fliersize=2.5,
        linewidth=1,
        ax=ax,
    )
    medians = findings["median_tip_by_day"]
    ax.set(
        title=(
            f"Median tip ranges from USD {medians.min():.2f} to "
            f"USD {medians.max():.2f} by day"
        ),
        xlabel="Day of week",
        ylabel="Tip (USD)",
    )


def plot_bill_tip_scatter(ax, data, findings):
    sns.scatterplot(
        data=data,
        x="total_bill",
        y="tip",
        hue="time",
        hue_order=["Lunch", "Dinner"],
        palette=TIME_PALETTE,
        alpha=0.78,
        s=52,
        edgecolor="white",
        linewidth=0.35,
        ax=ax,
    )
    ax.set(
        title=(
            "Higher bills tend to come with larger tips "
            f"(r = {findings['bill_tip_correlation']:.2f})"
        ),
        xlabel="Total bill (USD)",
        ylabel="Tip (USD)",
    )
    ax.legend(title="Meal time", frameon=False)


def plot_correlation_heatmap(ax, findings):
    first, second = findings["strongest"][1:3]
    coefficient = findings["strongest"][3]
    sns.heatmap(
        findings["correlations"],
        annot=True,
        fmt=".2f",
        cmap="vlag",
        center=0,
        vmin=-1,
        vmax=1,
        square=True,
        linewidths=0.6,
        cbar_kws={"label": "Pearson correlation"},
        ax=ax,
    )
    ax.set_title(
        f"Strongest numeric pair: {first} and {second} (r = {coefficient:.2f})"
    )
    ax.set_xlabel("")
    ax.set_ylabel("")


def plot_average_bill_bar(ax, findings):
    sns.barplot(
        x=findings["mean_bill_by_day"].index,
        y=findings["mean_bill_by_day"].values,
        order=DAY_ORDER,
        color=ACCENT,
        errorbar=("ci", 95),
        n_boot=1000,
        seed=42,
        capsize=0.12,
        ax=ax,
    )
    top_day = findings["mean_bill_by_day"].idxmax()
    top_mean = findings["mean_bill_by_day"].max()
    ax.bar_label(ax.containers[0], fmt="$%.2f", padding=3, fontsize=9)
    ax.set(
        title=f"Average bill is highest on {top_day} (${top_mean:.2f})",
        xlabel="Day of week",
        ylabel="Mean total bill (USD; 95% bootstrap CI)",
        ylim=(0, None),
    )


def chart_takeaways(findings):
    medians = findings["median_tip_by_day"]
    lowest_day = medians.idxmin()
    highest_day = medians.idxmax()
    strongest = findings["strongest"]
    top_bill_day = findings["mean_bill_by_day"].idxmax()

    return [
        (
            "Bill distribution",
            f"{findings['under_25_pct']:.1f}% of meals had a total bill below $25.",
        ),
        (
            "Tips by day",
            (
                f"The median tip was lowest on {lowest_day} "
                f"(${medians[lowest_day]:.2f}) and highest on {highest_day} "
                f"(${medians[highest_day]:.2f})."
            ),
        ),
        (
            "Bill and tip",
            (
                f"Total bill and tip had a positive Pearson correlation of "
                f"{findings['bill_tip_correlation']:.2f}; this is an association, "
                "not evidence that one causes the other."
            ),
        ),
        (
            "Numeric correlations",
            (
                f"The strongest off-diagonal numeric correlation was between "
                f"{strongest[1]} and {strongest[2]} (r = {strongest[3]:.2f})."
            ),
        ),
        (
            "Average bill by day",
            (
                f"{top_bill_day} had the highest average total bill "
                f"(${findings['mean_bill_by_day'][top_bill_day]:.2f}); "
                "the bars start at zero and show 95% bootstrap confidence intervals."
            ),
        ),
    ]


def save_figures(data, findings, takeaways):
    chart_functions = [
        ("bill_histogram.png", plot_bill_histogram),
        ("tips_by_day_boxplot.png", plot_tips_boxplot),
        ("bill_vs_tip_scatter.png", plot_bill_tip_scatter),
        ("numeric_correlation_heatmap.png", plot_correlation_heatmap),
        ("average_bill_by_day.png", plot_average_bill_bar),
    ]

    for filename, plot_function in chart_functions:
        fig, ax = plt.subplots(figsize=(7.5, 5.2))
        if plot_function is plot_correlation_heatmap:
            plot_function(ax, findings)
        elif plot_function is plot_average_bill_bar:
            plot_function(ax, findings)
        else:
            plot_function(ax, data, findings)
        fig.tight_layout()
        fig.savefig(PROJECT_DIR / filename, dpi=150, bbox_inches="tight")
        plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    plot_bill_histogram(axes[0, 0], data, findings)
    plot_tips_boxplot(axes[0, 1], data, findings)
    plot_bill_tip_scatter(axes[1, 0], data, findings)
    plot_correlation_heatmap(axes[1, 1], findings)
    fig.suptitle("Restaurant bills and tips: four views of the Tips dataset", y=1.02)
    fig.tight_layout(pad=2.0)
    dashboard_path = PROJECT_DIR / "tips_overview.png"
    fig.savefig(dashboard_path, dpi=150, bbox_inches="tight")
    plt.close(fig)

    lines = [
        "# Project 02: Data Visualization with Matplotlib & Seaborn",
        "",
        "## Dataset and method",
        "",
        (
            f"This analysis uses the {len(data)}-row Seaborn Tips dataset, stored locally "
            "as `tips.csv` so the notebook can run without downloading data."
        ),
        (
            "Source: [seaborn-data/tips.csv]"
            "(https://github.com/mwaskom/seaborn-data/blob/master/tips.csv). "
            "Correlation describes association, not causation."
        ),
        "",
        "## Data-quality checks",
        "",
        f"- Missing values: {int(data.isna().sum().sum())}.",
        (
            f"- Exact duplicate rows: {int(data.duplicated().sum())}. "
            "Repeated records are retained because the dataset has no unique "
            "transaction ID to identify accidental duplication."
        ),
        "",
        "## Chart takeaways",
        "",
    ]
    lines.extend(f"- **{title}:** {text}" for title, text in takeaways)
    lines.extend(
        [
            "",
            "## Files",
            "",
            "- `project_02_visualization.ipynb`: project narrative and runnable analysis",
            "- `project_02_analysis.py`: reusable analysis and chart-generation code",
            "- `tips_overview.png`: four-chart dashboard saved at 150 dpi",
            "- `bill_histogram.png`, `tips_by_day_boxplot.png`, `bill_vs_tip_scatter.png`,",
            "  `numeric_correlation_heatmap.png`, `average_bill_by_day.png`: individual charts",
            "",
            "Run the notebook or execute `python project_02_analysis.py` from this folder.",
        ]
    )
    (PROJECT_DIR / "project_takeaways.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
    return dashboard_path


def main():
    sns.set_theme(style="whitegrid", context="notebook", font_scale=1.0)
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "#FAFCFE",
            "axes.edgecolor": "#D6DEE5",
            "axes.labelcolor": INK,
            "text.color": INK,
            "xtick.color": INK,
            "ytick.color": INK,
            "axes.titleweight": "bold",
            "axes.titlepad": 12,
        }
    )

    data = load_data()
    findings = analyze(data)
    takeaways = chart_takeaways(findings)

    print(f"Dataset: {len(data)} meals; {len(data.columns)} columns")
    print(f"Missing values: {int(data.isna().sum().sum())}")
    print(f"Duplicate rows: {int(data.duplicated().sum())}")
    print("\nNumeric summary:")
    print(findings["numeric"].describe().round(2).to_string())
    print("\nTakeaways:")
    for title, text in takeaways:
        print(f"- {title}: {text}")

    dashboard_path = save_figures(data, findings, takeaways)
    print(f"\nSaved dashboard: {dashboard_path.name}")
    print("Saved individual chart images and project_takeaways.md.")


if __name__ == "__main__":
    main()
