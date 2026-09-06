# Data-Visualization_Project-1
Repository for Project 1 in Data Visualization

## Contents
- `DV datasets/` — raw World Bank indicator files (urban land area, electricity access, slum population, largest-city population, urban population growth, urban population share), each downloaded as `.xls`.
- `merge_data.ipynb` — combines the six raw files into one long-format table.
- `combined_urban_indicators.csv` — output of `merge_data.ipynb`: one row per country per year, one column per indicator.

## Setup
```
pip install -r requirements.txt
jupyter notebook merge_data.ipynb
```
Run all cells to regenerate `combined_urban_indicators.csv` from the raw files in `DV datasets/`.
