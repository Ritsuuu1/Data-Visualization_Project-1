# Tableau Prep flow: cleaning steps

Input: `combined_urban_indicators.csv` (output of `merge_data.ipynb`): one row per country per year, one column per indicator.
Output: `urban_indicators_clean.hyper` (or `.csv`) saved **inside this repo folder** so every teammate can open it.

Each step lists *why* it is done, so this table can be reused in the report's Data Preparation section.

## Clean step 1 – Scope and tidy

| # | Step in Tableau Prep | Why |
|---|---|---|
| 1 | **Filter** `Year` → range 2000 – 2024 | Slum, water, sanitation and clean-cooking data only start in 2000; 2025 has almost no service data yet. |
| 1b | **Exclude** the `null` value in `Entity Type` | It is a single World Bank placeholder, "Not classified" (`INX`), with no data in any indicator. |
| 2 | **Remove field** `Urban land area (sq. km)` | Only exists for 1990, 2000 and 2015 (a 2013 model estimate), and small islands show 0 instead of missing. It can't be shown as a trend. |
| 3 | **Remove field** `Population in the largest city (% of urban population)` *(optional, skip this step if you will chart urban primacy)* | Based on UN projections made in 2018 (values after 2018 are forecasts); missing for Brunei, Timor-Leste and 62 other small countries. |
| 4 | **Rename** the indicator fields (table below) | Full names are too long for chart axes; the short names keep the unit visible. |
| 5 | `Country Code` → **Geographic Role: Country/Region** | Tableau recognises ISO 3-letter codes directly, so maps work without renaming countries like "Turkiye" or "Gambia, The". (Kosovo `XKX` and Channel Islands `CHI` won't map; they are tiny and outside the focus.) |
| 6 | Keep `Year` as **Number (whole)** | No need to convert to string and back. |
| 7 | **Do not** filter out nulls on indicator fields | In a wide table one row holds every indicator. Removing rows where one indicator is null would delete the other indicators' real values for that country-year. Leave nulls as nulls (never replace with 0). |

### Renames (step 4)

| Original name | New name |
|---|---|
| Urban population (% of total population) | Urban Population (% of Total) |
| Urban population growth (annual %) | Urban Population Growth (annual %) |
| Urban population | Urban Population |
| Population living in slums, UN SDG database (% of urban population) | Slum Population (% of Urban) |
| Slum data type (UN SDG database) | Slum Data Type |
| Population living in slums (% of urban population) | Slum Population, WB File (% of Urban) |
| Access to electricity, urban (% of urban population) | Electricity Access, Urban (%) |
| Access to electricity, rural (% of rural population) | Electricity Access, Rural (%) |
| People using at least basic drinking water services, urban (% of urban population) | Basic Water Access, Urban (%) |
| People using at least basic sanitation services, urban (% of urban population) | Basic Sanitation Access, Urban (%) |
| Access to clean fuels and technologies for cooking, urban (% of urban population) | Clean Cooking Access, Urban (%) |
| GDP per capita, PPP (constant 2021 international $) | GDP per Capita (PPP, 2021 $) |
| Population in the largest city (% of urban population) | Largest City Share (% of Urban) |

> Careful: the old flow renamed "Urban population (% of total population)" to **"Urban Pop (% Annual)"**. That indicator is the *share* of people living in cities, not an annual rate.

### Which slum column to use

* **`Slum Population (% of Urban)`** (UN SDG database) is the main one. It has one consistent series per country for 2000–2024, unlike the World Bank file, which mixes UN-Habitat releases (e.g. Viet Nam 5.8% in 2020 → 32.5% in 2022; 15 of 157 countries jump by more than 10 points).
* **`Slum Data Type`** says where each value comes from: *UN-Habitat estimate* (one global method) or *Government data* (the country's own national definition, e.g. the Philippines reports only informal settlers).
* **`Slum Population, WB File (% of Urban)`** is kept only for the Philippines "who's counting" comparison (UN-Habitat estimate 36.6% vs. government figure 3.2% in 2020). Don't use it for trends.

## Clean step 1 (continued) – Derived fields

Create these with **Create Calculated Field**:

| Field | Formula | Why |
|---|---|---|
| `Slum Population, UN-Habitat Estimate (% of Urban)` | `IF [Slum Data Type] = "UN-Habitat estimate" THEN [Slum Population (% of Urban)] END` | Compares like with like: government figures use national definitions, so leave them out of cross-country maps, scatter plots and the correlation matrix. |
| `Slum Population (people)` | `[Slum Population (% of Urban)] / 100 * [Urban Population]` | Turns the share into a head count, which shows the scale (and lets you compute weighted averages for Southeast Asia). |
| `Urban Residents Without Basic Sanitation` | `(1 - [Basic Sanitation Access, Urban (%)] / 100) * [Urban Population]` | Shows whether services keep up with urban growth. A percentage can improve while the number of people left out still grows (Philippines: 8.3M → 9.1M, 2000 → 2022). |
| `Urban Residents Without Basic Water` | `(1 - [Basic Water Access, Urban (%)] / 100) * [Urban Population]` | Same idea for drinking water. |
| `Urban Residents Without Clean Cooking` | `(1 - [Clean Cooking Access, Urban (%)] / 100) * [Urban Population]` | Same idea for clean cooking fuel. |
| `Electricity Gap, Urban − Rural (pts)` | `[Electricity Access, Urban (%)] - [Electricity Access, Rural (%)]` | Urban electricity is already ~100% in most of Southeast Asia, so the remaining inequality is between cities and the countryside. |
| `GDP per Capita (log)` | `LN([GDP per Capita (PPP, 2021 $)])` | Income is very skewed (a few very rich countries). The log makes the relationship with the other indicators close to a straight line, which correlation and scatter plots assume. |

Do **not** recreate the old electricity "cap at 100" calculation: no value in the data is above 100, so it only duplicated the column.

## Output

Add an **Output** step → file type Hyper (or CSV) → save as `urban_indicators_clean` in this repo folder.

## Branch for the correlation matrix (heatmap)

Tableau has no ready-made correlation matrix, and the wide table can't feed one directly. This branch reshapes the data into **indicator pairs** so Desktop can compute `CORR()` for every pair. It starts from Clean step 1 (after the renames and derived fields).

| # | Step in Tableau Prep | Why |
|---|---|---|
| 1 | **Clean step "Correlation 2022"**: filter `Entity Type` = Country and `Year` = 2022 | One cross-section, so each country counts once. 2022 is the latest year in which every indicator is widely available (clean cooking stops at 2023). |
| 2 | Keep only `Country Code` and these 9 fields: Urban Population (% of Total), Urban Population Growth (annual %), Slum Population, UN-Habitat Estimate (% of Urban), Electricity Access Urban / Rural (%), Basic Water Access Urban (%), Basic Sanitation Access Urban (%), Clean Cooking Access Urban (%), GDP per Capita (log) | Rates only, and only the slum values measured with one method. Head counts and derived duplicates (Electricity Gap) would distort the matrix. |
| 3 | **Pivot** (Columns to Rows): drag the 9 fields into the pivot → rename `Pivot1 Names` to `Indicator`, `Pivot1 Values` to `Value` | One row per country per indicator. |
| 4 | **Clean step**: filter out null `Value` | Safe here (unlike in the wide table), because each row now holds only one indicator. |
| 5 | Add two **Clean steps** after it, **X** and **Y**. In X rename `Indicator`→`Indicator X`, `Value`→`Value X`; in Y rename them to `Indicator Y`, `Value Y` | Two copies of the same data, one for each axis of the matrix. |
| 6 | **Join** X and Y on `Country Code` = `Country Code` (inner); remove the duplicate `Country Code-1` | Pairs every indicator with every other one for the same country. Countries missing either value drop out of that pair only. |
| 7 | **Output** → `indicator_pairs_2022` | Second data source in Desktop (≈ 14,000 rows). |

In Desktop: `Indicator X` on Columns, `Indicator Y` on Rows, mark type **Square**. Create `Correlation = CORR([Value X], [Value Y])` and put it on **Color** and **Label** (format 0.00). Add `Countries = COUNTD([Country Code])` to Tooltip so viewers can see how many countries are behind each number. Use a diverging palette (Edit Colors → Red-Blue Diverging, Advanced: start −1, end 1, center 0). Give both axes the same manual sort order.

To check your result, these are the values the 2022 country data should give (Pearson; 173 countries have a UN-Habitat slum estimate):

| Pair | r |
|---|---|
| Slum % vs GDP per Capita (log) | −0.74 |
| Slum % vs Urban Population (% of Total) | −0.51 |
| Slum % vs Urban Population Growth | +0.50 |
| Urban Population (% of Total) vs GDP per Capita (log) | +0.68 |
| Electricity Access Rural vs Basic Sanitation Urban | +0.88 |

## In Tableau Desktop (after connecting to the output)

* **Filter `Entity Type`** on every sheet: `Country` for maps, scatter plots and country comparisons; `Aggregate` only when you want a benchmark line such as *World* or *East Asia & Pacific*. Mixing them double counts.
* Change the **default aggregation** of every % field to **Average** (right-click field → Default Properties → Aggregation). Summing percentages is meaningless.
* For a **Southeast Asia average** weighted by urban population (so Brunei doesn't count as much as Indonesia), use:
  `SUM([Slum Population, UN-Habitat Estimate (% of Urban)] / 100 * [Urban Population]) / SUM(IF NOT ISNULL([Slum Population, UN-Habitat Estimate (% of Urban)]) THEN [Urban Population] END) * 100`
  It covers the 7 Southeast Asian countries with UN-Habitat estimates; the Philippines, Malaysia, Thailand and Singapore only have government figures, so say so in the chart caption.
* Use **`Focus Group`** on Color to highlight Southeast Asia against all other countries in grey.
* Put **`Slum Data Type`** on Shape so government figures (filled) and UN-Habitat estimates (hollow) look different.
