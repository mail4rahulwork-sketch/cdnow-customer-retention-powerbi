# Revenue fell 64% in a month. Is the business dying? (CDNOW customer retention)

**Live dashboard:** https://mail4rahulwork-sketch.github.io/cdnow-customer-retention-powerbi/

![Dashboard](dashboard.png)

## The business question
Monthly revenue dropped from $393k in March 1997 to $143k in April, a 64% fall, and stayed low. A leadership team seeing that chart would ask: are customers leaving, and what should we fix first?

## Data
Real transaction log of the online music retailer CDNOW: **67,591 orders from 23,570 customers** who made their first purchase between January and March 1997, followed to June 1998. Published by Peter Fader and Bruce Hardie and shipped with the open-source `lifetimes` Python package. Several purchase lines by one customer on one day are treated as one order.

## What the data shows
1. **The drop is an acquisition gap, not churn.** The dataset only follows customers acquired in Q1 1997, so first orders stop after March. From April every dollar is from returning customers, and that revenue held at $80k to $145k a month through 1997. Splitting "new" and "returning" revenue would have answered the leadership question in one chart.
2. **Half of customers never come back.** 51% placed a single order. They are 15% of revenue.
3. **The first 30 days decide customer value.** 17.5% placed a 2nd order within 30 days. They brought **42% of all revenue**, about **$255 each over 18 months vs $30** for one-time buyers. Value falls steadily the longer the 2nd order takes (median gap: 57 days).
4. **Value is concentrated.** The top 10% of customers drove 51% of revenue. Repeat buyers drove 85%.
5. **Bigger first baskets return more often.** 58% of customers whose first order was $50+ came back, vs 43% for first orders under $15.

## Recommendation
- Report **new vs returning revenue separately**, so an acquisition pause is never read as churn.
- Make **30-day repeat rate** the leading retention KPI and track it weekly by acquisition month.
- Put the retention budget into a **second-order journey in days 7 to 30** (recommendations based on the first purchase, a time-limited offer), and test it against a holdout.
- Protect the top decile with service and early access instead of blanket discounts.

## Repo contents
| Path | What it is |
|---|---|
| `index.html` | Live web version (Chart.js), slicers for first purchase month and first order value |
| `data/` | Aggregated tables used by the dashboard and Power BI |
| `analysis/build_data.py` | Rebuilds `data/` from the raw CDNOW file (`pip install lifetimes pandas`) |
| `powerbi/` | Power Query (M) files, TMDL model with DAX measures, build notes |
| `dashboard.png` | Screenshot |

Built by Rahul, Business Analyst.
