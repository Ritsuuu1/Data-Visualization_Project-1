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
3. **Visualize (Tableau Desktop):** `charts_group6.twb` (all charts and both dashboards) built on the Prep outputs.

## Contents
(... the existing dataset bullets stay as they are ...)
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