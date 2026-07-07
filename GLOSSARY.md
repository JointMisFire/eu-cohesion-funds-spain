# Glossary

Definitions for the metrics and dimensions used across this project, based on
direct inspection of the two source datasets in `notebooks/01_exploration.ipynb`.
Column names shown as they appear in the raw CSVs (2014-2020 uses
`Capitalized Case`, 2021-2027 uses `snake_case` — this is a source
inconsistency, not a typo).

## Funds

| Fund | Full name | Family |
|---|---|---|
| ERDF | European Regional Development Fund | Cohesion |
| ESF / ESF+ | European Social Fund (+) | Cohesion |
| CF | Cohesion Fund | Cohesion |
| EAFRD | European Agricultural Fund for Rural Development | Cohesion (2014-2020 only) |
| YEI | Youth Employment Initiative | Cohesion (2014-2020 only) |
| JTF | Just Transition Fund | Cohesion (2021-2027 only) |
| EMFF / EMFAF | European Maritime and Fisheries Fund (+ Aquaculture) | Own family |
| AMIF | Asylum, Migration and Integration Fund | Home affairs — not a cohesion fund |
| BMVI | Border Management and Visa Instrument | Home affairs — not a cohesion fund |
| ISF | Internal Security Fund | Home affairs — not a cohesion fund |

AMIF/BMVI/ISF are included in the 2021-2027 finance dataset because it's the
Commission's general shared-management finance feed, not because they are
cohesion funds. Decide in `02_cleaning` whether to exclude them from the
dashboard scope (FEDER/FSE+ per the project brief).

## Financial metrics

Both datasets report **total cost** (EU + national contribution) as the
primary reported figure, at three stages:

| Stage | 2014-2020 column | 2021-2027 column | Meaning |
|---|---|---|---|
| Planned | `Total_Amount_planned` | `Total Planned` | Total programmed budget |
| Decided | `total_eligible_cost_decided_(selected)` | `Total decided` | Cost of selected/approved projects (project pipeline) |
| Spent | `total_eligible_spending` | `Total spending` | Expenditure certified by selected projects |

The **EU-only amount is a derived figure in both periods**, not
independently reported: `EU amount = Total amount x cofinancing rate`.
Verified exactly (0 mismatches) against the raw data in `01_exploration.ipynb`.
The cofinancing rate's unit differs between periods:

- 2014-2020: `EU_co_financing`, a **percentage** (0-100; a handful of rows
  exceed 100, a source data quirk — noted, not corrected).
- 2021-2027: `cofinancing_rate`, a **fraction** (0-1).

2014-2020 only reports the EU/national split for *planned* amounts
(`EU_amount_planned`, `National_Amount_planned`); *decided* and *spent* are
total-cost only. To get an EU-only decided/spent figure for 2014-2020,
apply `EU_co_financing / 100` to `total_eligible_cost_decided_(selected)`
and `total_eligible_spending` — this is an assumption (same rate applies
across the reporting lifetime of the programme), not something verified
directly in the source, since no independently-reported EU-only
decided/spent exists to check it against.

## Region identity

**Neither dataset has an explicit NUTS/region code column.** Region is
embedded as free text inside the programme title (`Programme Title` /
`programme_short_title`), inconsistently accented across and even within
periods (e.g. "Castilla y León" vs "Castilla y Léon", "Extremadura" vs
"Extermadura"). `Category_of_region` / `category_region_name` is a
**development category** (More developed / Transition / Less developed /
Outermost...), not a region identifier — in 2021-2027 this column is
further overloaded with fund names (AMIF, ISF, JTF...) for non-regional
programmes.

Region identity is resolved via `config/regions.csv`, keyed by **CCI**
(the programme code, immune to text/accent variance) — never by string
matching, since raw programme titles are not reliable identifiers. Each
CCI maps to one of:

- `region_type = regional`: `canonical_region_name` + `nuts2_code` (NUTS2, Spain 2021 nomenclature).
- `region_type = national`: multi-regional/national programme, no single NUTS2 (e.g. "Plurirregional", "Multi-regional Spain", EAFRD/EMFAF national programmes, JTF — reported as one national line in this dataset with no regional breakdown).
- `region_type = thematic`: national thematic programme not tied to a region or single fund identity in the usual sense (Youth Employment, Technical Assistance, SME Initiative, Home affairs funds).

**Map convention**: the choropleth map filters to `region_type == 'regional'`
only. KPIs and fund/theme breakdowns use the full table (all region types),
so national totals reconcile with official figures. This mirrors how
cohesiondata.ec.europa.eu's own dashboards handle it.

## Thematic categories across periods

2014-2020 uses `TO` (Thematic Objective, 11 numbered categories + `TA` /
`MULTI` / `DM` / `VOID`). 2021-2027 uses `pol_obj_code` / `pol_obj_short_name`
(Policy Objective — 5 cohesion POs + JTF specific objective). **These are
not 1:1 mappable** — the Commission deliberately consolidated from 11 to ~6
categories between periods. Comparison across periods is only valid as an
aggregate many-to-one crosswalk (to be defined in `02_cleaning`), never as
a row-level join.

Caveat: in 2021-2027, `pol_obj_code == "1"` is reused for both "Smarter
Europe" (real cohesion PO1) and unrelated Home affairs themes (Security,
Borders and visa, Asylum and migration) — always disambiguate with
`pol_obj_short_name`, or filter out non-cohesion funds first.

## Known data quality notes

- **Exact duplicate rows** in 2021-2027 (1,168 for Spain) are all
  `category_code == '999'` ("Flat rate technical assistance"), a
  Commission-injected placeholder that doesn't feed into `decided`/`spent`.
  Safe to `drop_duplicates()` before summing `Total Planned`.
- `Priority` / `Priority Name` are null for some EAFRD/EMFF rows (2014-2020)
  — these funds structure their axes differently (measure/focus area
  instead of priority in some cases).
- One row in 2014-2020 has `total_eligible_spending = -0.01` — a negligible
  rounding correction, not a real anomaly.
- `territorial_tool` and `sustainable_urban_development` (2021-2027) are
  100% null for Spain.
