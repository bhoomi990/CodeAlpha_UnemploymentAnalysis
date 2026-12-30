# Unemployment Analysis in India

A Python data-analysis project that explores unemployment data in India using pandas. The current script summarizes the dataset and calculates regional average unemployment rates to identify regions with higher recorded averages.

## Project objectives

- Load and inspect the unemployment dataset.
- Calculate the overall average estimated unemployment rate.
- Group records by region and compare average unemployment rates.
- Identify the ten regions with the highest average rate in the available dataset.

## Tech stack

- Python
- pandas

## Repository contents

| File | Description |
|---|---|
| `unemployment_analysis.py` | Script for loading, inspecting, and summarizing the data |
| `Unemployment in India.csv` | Input dataset |
| `output.png` | Saved output image |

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

Install pandas and run the script:

```bash
pip install pandas
python unemployment_analysis.py
```

Keep the CSV file in the same directory as the script, or update the file path in the code.

## Current analysis

The script currently reports:

- Dataset dimensions and column names
- Mean estimated unemployment rate
- Ten regions with the highest average estimated unemployment rate

The README's previously recorded overall average is **11.79%**. Re-run the script against the committed CSV to reproduce and verify this figure.

## Opportunities to extend the project

- Clean and standardize column names and missing values.
- Add time-based trend analysis.
- Compare rural and urban observations where those fields are available.
- Create labelled charts with Matplotlib or Seaborn.
- Explain the dataset's time period, source, and limitations.
- Add a reproducible requirements file and notebook for deeper exploration.

## Author

**Bhoomi Jain**  
GitHub: [@bhoomi990](https://github.com/bhoomi990)
