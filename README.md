# Data-Visualization_Project-1
Final course project for CS ELEC 3C – Data Visualization (Group 6).

**Topic:** Urbanization and access to basic services and housing in the Philippines, compared with Southeast Asia and the world (SDG 11, Target 11.1), using World Development Indicators.

**Research question:** How has access to basic services and housing in the Philippines changed as its cities grew from 2000 to 2024, how does it compare with the rest of the world, and is it on track for SDG Target 11.1 by 2030?

**Published dashboard (Tableau Public):** https://public.tableau.com/app/profile/gerick.michael.santa.maria/viz/Group-6_Final-Course-Project/DBCITYPLANNER
- **DB CITY PLANNER**: for local government urban planners (persona: Rosario Del Mundo)
- **DB CITY RESIDENTS**: for residents of informal settlements (persona: Mateo Villanueva)

## Workflow
1. **Collect & combine (Python):** `merge_data.ipynb` merges the raw World Bank files, adds the UN slum series and attaches region, income group and the Southeast Asia flag.
2. **Clean (Tableau Prep):** `Tableau_DV_Proj2.tfl`, following the steps in `TABLEAU_PREP_STEPS.md`. Outputs `urban_indicators_clean.hyper` and `indicator_pairs_2022.hyper`.
3. **Visualize (Tableau Desktop):** `Group-6_Final-Course-Project.twbx` (all charts and both dashboards) built on the Prep outputs.

## Contents
- `DV datasets/`: raw World Bank indicator files, each downloaded as `.xls` from https://data.worldbank.org/indicator:
  - Urbanization: urban population (% of total), urban population growth (annual %), urban population (count), population in the largest city (% of urban), urban land area (sq. km)
  - Living conditions: population living in slums (% of urban population), SDG 11.1.1
  - Basic services (urban): access to electricity, basic drinking water, basic sanitation, clean cooking fuels; plus rural electricity for the urban–rural gap
  - Context: GDP per capita, PPP (constant 2021 international $)
- `DV datasets/UN_SDG_11.1.1_EN_LND_SLUM.json`: slum series (SDG indicator 11.1.1) from the UN SDG Global Database, the original source of the World Bank's slum indicator. Used instead of the World Bank version, which mixes values from different UN-Habitat releases. Re-downloaded automatically by the notebook if deleted.
- `DV datasets/UN_M49_country_codes.csv`: the UN's official M49 country table (https://unstats.un.org/unsd/methodology/m49/overview/), used to match UN numeric codes to World Bank 3-letter codes and to define Southeast Asia (UN sub-region "South-eastern Asia").
- `merge_data.ipynb`: combines every raw file into one wide table and adds `Region`, `Income Group`, `Entity Type` (Country / Aggregate), `Focus Group` (Southeast Asia / Other countries) and the UN slum series with its `Slum data type` (Government data / UN-Habitat estimate).
- `combined_urban_indicators.csv`: output of `merge_data.ipynb`, with one row per country (or aggregate) per year and one column per indicator. Input to the Tableau Prep flow.
- `indicator_dictionary.csv`: code, definition and source of every indicator.
- `summary_statistics.py`: computes the summary statistics table for the EDA section (count, missing, mean, median, min, max per indicator; countries only, 2022)
- `summary_statistics_2022.csv`: output of `summary_statistics.py`
- `TABLEAU_PREP_STEPS.md`: the cleaning steps in the Tableau Prep flow and the reason for each.
- `urban_indicators_clean.hyper`: cleaned data (2000–2024), output of the Prep flow
- `indicator_pairs_2022.hyper`: indicator pairs for the correlation matrix, output of the Prep flow
- `charts_group6.twb`: Tableau workbook with the EDA charts (P1–P4), the polished charts (Q1–Q6) and both dashboards

## Setup
```
pip install -r requirements.txt
jupyter notebook merge_data.ipynb
```
Run all cells to regenerate `combined_urban_indicators.csv` and `indicator_dictionary.csv` from the raw files in `DV datasets/`.

Without the Jupyter interface, the notebook can also be run from a terminal (it saves the results inside the notebook):
```
python -m jupyter nbconvert --to notebook --execute --inplace merge_data.ipynb
```
To add an indicator, drop its World Bank `.xls` file into `DV datasets/` and re-run.

In Tableau Prep, point the input step of `Tableau_DV_Proj2.tfl` at your own copy of `combined_urban_indicators.csv` (the flow stores absolute file paths). The same applies to the `.hyper` data sources in `charts_group6.twb`.

To regenerate the summary statistics table:
```
py -3.14 summary_statistics.py
```