# Data-Visualization_Project-1
Repository for Project 1 in Data Visualization

**Topic:** Urbanization, living conditions and access to basic services in Southeast Asia, in a global context (SDG 11, Target 11.1), using World Development Indicators.

## Workflow
1. **Collect & combine (Python):** `merge_data.ipynb` merges the raw World Bank files and attaches region, income group and the Southeast Asia flag.
2. **Clean (Tableau Prep):** `Tableau_DV_Proj1.tfl`, following the steps in `TABLEAU_PREP_STEPS.md`.
3. **Visualize (Tableau Desktop):** charts and dashboard built on the Prep output.

## Contents
- `DV datasets/` — raw World Bank indicator files, each downloaded as `.xls` from https://data.worldbank.org/indicator:
  - Urbanization: urban population (% of total), urban population growth (annual %), urban population (count), population in the largest city (% of urban), urban land area (sq. km)
  - Living conditions: population living in slums (% of urban population) — SDG 11.1.1
  - Basic services (urban): access to electricity, basic drinking water, basic sanitation, clean cooking fuels; plus rural electricity for the urban–rural gap
  - Context: GDP per capita, PPP (constant 2021 international $)
- `DV datasets/UN_SDG_11.1.1_EN_LND_SLUM.json` — slum series (SDG indicator 11.1.1) from the UN SDG Global Database, the original source of the World Bank's slum indicator. Used instead of the World Bank version, which mixes values from different UN-Habitat releases. Re-downloaded automatically by the notebook if deleted.
- `DV datasets/UN_M49_country_codes.csv` — the UN's official M49 country table (https://unstats.un.org/unsd/methodology/m49/overview/), used to match UN numeric codes to World Bank 3-letter codes and to define Southeast Asia (UN sub-region "South-eastern Asia").
- `merge_data.ipynb` — combines every raw file into one wide table and adds `Region`, `Income Group`, `Entity Type` (Country / Aggregate), `Focus Group` (Southeast Asia / Other countries) and the UN slum series with its `Slum data type` (Government data / UN-Habitat estimate).
- `combined_urban_indicators.csv` — output of `merge_data.ipynb`: one row per country (or aggregate) per year, one column per indicator. Input to the Tableau Prep flow.
- `indicator_dictionary.csv` — code, definition and source of every indicator.
- `TABLEAU_PREP_STEPS.md` — the cleaning steps in the Tableau Prep flow and the reason for each.

## Setup
```
pip install -r requirements.txt
jupyter notebook merge_data.ipynb
```
Run all cells to regenerate `combined_urban_indicators.csv` and `indicator_dictionary.csv` from the raw files in `DV datasets/`.

Without the Jupyter interface, the notebook can also be run from a terminal (it saves the results inside the notebook):
```
python -m jupyter nbconvert --to notebook --execute --inplace merge_data.ipynb
``` To add an indicator, drop its World Bank `.xls` file into `DV datasets/` and re-run.

In Tableau Prep, point the input step of `Tableau_DV_Proj1.tfl` at your own copy of `combined_urban_indicators.csv` (the flow stores absolute file paths).
