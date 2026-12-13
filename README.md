# Data-Visualization-with-Matplotlib-Seaborn

An end-to-end data visualization project exploring restaurant bills and tips with Python, pandas, Matplotlib, and Seaborn.

## Dataset

This project uses the Seaborn Tips dataset, stored locally in `tips.csv` so the analysis can run without downloading data:

- Source: [seaborn-data/tips.csv](https://github.com/mwaskom/seaborn-data/blob/master/tips.csv)
- 244 meal records and 7 columns
- No missing values; one exact repeated row is retained because there is no transaction ID to determine whether it is an accidental duplicate.

## Charts

The notebook creates a 2-by-2 dashboard and individual images:

- Histogram of total bills
- Box plot of tips by day
- Scatter plot of total bill and tip, colored by meal time
- Annotated correlation heatmap
- Bar chart of average bill by day with 95% bootstrap confidence intervals

Colors use a colorblind-friendly palette. Bar charts start at zero, and correlation is interpreted as association rather than causation.

## Findings

- 77% of meals had a bill below $25.
- Median tips ranged from $2.30 on Thursday to $3.15 on Sunday.
- Total bill and tip had a positive Pearson correlation of 0.68.
- Sunday had the highest average total bill, at $21.41.

See [`project_takeaways.md`](project_takeaways.md) for all chart-by-chart takeaways.

## Run

Use Python 3.10 or later. From this folder, install the dependencies and run the analysis:

```powershell
python -m pip install pandas numpy matplotlib seaborn
python project_02_analysis.py
```

Or open and run [`project_02_visualization.ipynb`](project_02_visualization.ipynb) in Jupyter or Google Colab. The notebook expects the CSV and analysis script to remain beside it.

## Project files

- `project_02_visualization.ipynb` — project narrative and runnable notebook
- `project_02_analysis.py` — reusable data checks, analysis, takeaways, and chart generation
- `tips.csv` — local dataset copy
- `tips_overview.png` — four-chart dashboard (150 dpi)
- `bill_histogram.png`, `tips_by_day_boxplot.png`, `bill_vs_tip_scatter.png`, `numeric_correlation_heatmap.png`, `average_bill_by_day.png` — individual charts
- `project_takeaways.md` — written findings and submission checklist
