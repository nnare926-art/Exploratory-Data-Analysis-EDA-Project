# EDA Project: Student Performance Analysis

A beginner-friendly Exploratory Data Analysis project using Python, pandas, NumPy, and Matplotlib.

## Dataset
`data/student_performance.csv` contains 1,000 simulated records. It is synthetic practice data, not real student data.

## What this project demonstrates
- Dataset inspection and missing-value handling
- Descriptive statistics (mean, standard deviation, quartiles, min/max)
- Histograms, scatter plots, box plots, and correlation heatmap
- Pearson correlation analysis
- Group comparisons and structured report

## Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python eda_analysis.py
```

Outputs are stored in `outputs/`. See `outputs/reports/eda_final_report.md` for findings and limitations.

**Important:** Correlation does not imply causation. This dataset is simulated for learning.
