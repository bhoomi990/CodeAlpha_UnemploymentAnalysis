# Unemployment Analysis in India

A Python data-analysis project exploring estimated unemployment indicators across regions and dates in the supplied India unemployment dataset.

## Project objectives

- Load and validate the unemployment dataset.
- Clean column names, parse dates, and convert the unemployment-rate field to numeric values.
- Calculate the overall mean estimated unemployment rate.
- Compare regional average rates and identify the ten highest.
- Explore changes in the average rate over time.

## Tech stack

Python · pandas · Matplotlib

## Project structure

| File / folder | Purpose |
|---|---|
| `unemployment_analysis.py` | Data loading, cleaning, analysis, and chart generation |
| `Unemployment in India.csv` | Input dataset |
| `requirements.txt` | Python dependencies |
| `outputs/top_10_regions.png` | Generated regional comparison chart |
| `outputs/unemployment_trend.png` | Generated time-series chart |
| `output.png` | Previously committed output image |

The two charts in `outputs/` are generated when the script runs.

## Run locally

```bash
git clone https://github.com/bhoomi990/CodeAlpha_UnemploymentAnalysis.git
cd CodeAlpha_UnemploymentAnalysis
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies and run:

```bash
pip install -r requirements.txt
python unemployment_analysis.py
```

Keep `Unemployment in India.csv` in the same directory as the Python script.

## Analysis produced

The script prints the cleaned dataset dimensions, date range, overall mean estimated unemployment rate, and the ten regions with the highest average estimated rate.

It also creates:

1. **Regional comparison:** horizontal bar chart of the ten highest regional averages.
2. **Time trend:** line chart of the average estimated unemployment rate by date.

## Interpretation notes

The figures describe the records in the supplied dataset and depend on its coverage, definitions, and data quality. They should not be interpreted as current official unemployment statistics or as causal findings. Check the dataset source and time period before using the results in a report.

## Author

**Bhoomi Jain** · [GitHub](https://github.com/bhoomi990)
