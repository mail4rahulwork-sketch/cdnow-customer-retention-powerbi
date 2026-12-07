# Power BI model

Three import tables, loaded straight from the CSVs in `../data` (raw GitHub URLs, so the refresh works without a local copy).

| File | Table | Grain |
|---|---|---|
| Monthly.pq | Monthly | cohort x first order band x month |
| SecondOrder.pq | SecondOrder | cohort x first order band x time to 2nd order |
| Deciles.pq | Deciles | customer spend decile |

`model.tmdl` has the columns and the DAX measures (display folder **KPIs**): Repeat Rate %, 30-Day Repeat %, Revenue from Repeat Buyers %, Revenue per Customer, Returning Revenue, Revenue MoM %, Revenue Share %.

## Build it in Power BI Desktop
1. Get data > Blank query > Advanced editor. Paste each `.pq` file and name the query after the file.
2. Add the measures from `model.tmdl` (or open the model in Tabular Editor / a PBIP project and paste the TMDL).
3. Slicers: `Cohort` and `FirstOrder` from both fact tables (or a small shared dimension for each).
4. Visuals used in the live version: KPI cards, combo chart (Revenue bars + Active Customers line by MonthDate), combo chart (share of customers + revenue per customer by SecondOrder), clustered column for Deciles.

The web version (`index.html`, GitHub Pages) mirrors the same layout and filters.
