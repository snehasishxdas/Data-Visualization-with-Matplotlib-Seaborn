# Project 02: Data Visualization with Matplotlib & Seaborn

## Dataset and method

This analysis uses the 244-row Seaborn Tips dataset, stored locally as `tips.csv` so the notebook can run without downloading data.
Source: [seaborn-data/tips.csv](https://github.com/mwaskom/seaborn-data/blob/master/tips.csv). Correlation describes association, not causation.

## Data-quality checks

- Missing values: 0.
- Exact duplicate rows: 1. Repeated records are retained because the dataset has no unique transaction ID to identify accidental duplication.

## Chart takeaways

- **Bill distribution:** 77.0% of meals had a total bill below $25.
- **Tips by day:** The median tip was lowest on Thur ($2.30) and highest on Sun ($3.15).
- **Bill and tip:** Total bill and tip had a positive Pearson correlation of 0.68; this is an association, not evidence that one causes the other.
- **Numeric correlations:** The strongest off-diagonal numeric correlation was between total_bill and tip (r = 0.68).
- **Average bill by day:** Sun had the highest average total bill ($21.41); the bars start at zero and show 95% bootstrap confidence intervals.

## Files

- `project_02_visualization.ipynb`: project narrative and runnable analysis
- `project_02_analysis.py`: reusable analysis and chart-generation code
- `tips_overview.png`: four-chart dashboard saved at 150 dpi
- `bill_histogram.png`, `tips_by_day_boxplot.png`, `bill_vs_tip_scatter.png`,
  `numeric_correlation_heatmap.png`, `average_bill_by_day.png`: individual charts

Run the notebook or execute `python project_02_analysis.py` from this folder.
