"""Summary statistics table for the EDA section of the report.

Reads combined_urban_indicators.csv (output of merge_data.ipynb) and writes
summary_statistics_2022.csv: one row per indicator with count, missing count,
mean, median, minimum and maximum across countries in 2022.

Run:  py -3.14 summary_statistics.py
"""

import numpy as np
import pandas as pd

INPUT_FILE = "combined_urban_indicators.csv"
OUTPUT_FILE = "summary_statistics_2022.csv"
YEAR = 2022  # latest year in which every indicator is widely available

# Only real countries: aggregates such as "World" or "High income" would double count.
data = pd.read_csv(INPUT_FILE)
countries = data[(data["Entity Type"] == "Country") & (data["Year"] == YEAR)].copy()

# Slum share: UN-Habitat estimates only, so every country is measured the same way
# (government-reported figures use national definitions and are not comparable).
countries["Slum share"] = np.where(
    countries["Slum data type (UN SDG database)"] == "UN-Habitat estimate",
    countries["Population living in slums, UN SDG database (% of urban population)"],
    np.nan,
)

# GDP per capita is heavily skewed, so it is summarised on a log scale.
countries["GDP per capita (log)"] = np.log(
    countries["GDP per capita, PPP (constant 2021 international $)"]
)

# Readable name in the output -> column in the data
INDICATORS = {
    "Urban population (% of total)": "Urban population (% of total population)",
    "Urban population growth (annual %)": "Urban population growth (annual %)",
    "Slum population (% of urban, UN-Habitat estimate)": "Slum share",
    "Electricity access, urban (%)": "Access to electricity, urban (% of urban population)",
    "Electricity access, rural (%)": "Access to electricity, rural (% of rural population)",
    "Basic water access, urban (%)": "People using at least basic drinking water services, urban (% of urban population)",
    "Basic sanitation access, urban (%)": "People using at least basic sanitation services, urban (% of urban population)",
    "Clean cooking access, urban (%)": "Access to clean fuels and technologies for cooking, urban (% of urban population)",
    "GDP per capita, PPP (log)": "GDP per capita (log)",
}

total = len(countries)
rows = []
for name, column in INDICATORS.items():
    values = countries[column]
    rows.append({
        "Indicator": name,
        "Count": int(values.count()),
        "Missing": int(total - values.count()),
        "Mean": round(values.mean(), 1),
        "Median": round(values.median(), 1),
        "Min": round(values.min(), 1),
        "Max": round(values.max(), 1),
    })

table = pd.DataFrame(rows)
table.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")  # utf-8-sig opens cleanly in Excel

print(f"{total} countries, year {YEAR}")
print(table.to_string(index=False))
print(f"\nSaved to {OUTPUT_FILE}")
