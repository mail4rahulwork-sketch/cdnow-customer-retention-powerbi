"""Build the dashboard tables from the real CDNOW transaction log.

Source: CDNOW_master.txt as shipped in the `lifetimes` Python package
(pip install lifetimes). 69,659 purchases by 23,570 customers who made their
first purchase at the online music retailer CDNOW in Q1 1997, tracked to June 1998.
Original data: Fader & Hardie, used widely in customer-retention research.
"""
import os, pandas as pd, lifetimes

src = os.path.join(os.path.dirname(lifetimes.__file__), "datasets", "CDNOW_master.txt")
d = pd.read_csv(src, sep=r"\s+", skiprows=1, header=None, names=["Customer", "Date", "CDs", "Amount"])
d["Date"] = pd.to_datetime(d.Date.astype(str), format="%Y%m%d")
# one row per customer per day (several lines on one day = one order)
o = d.groupby(["Customer", "Date"], as_index=False)[["CDs", "Amount"]].sum().sort_values(["Customer", "Date"])
first = o.groupby("Customer").Date.min().rename("First")
o = o.join(first, on="Customer")
o["Cohort"] = o.First.dt.strftime("%Y-%m")
o["Month"] = o.Date.dt.strftime("%Y-%m")

fo = o[o.Date == o.First].set_index("Customer").Amount
bands = pd.cut(fo, [-1, 15, 30, 50, 1e9], labels=["1. Under $15", "2. $15-30", "3. $30-50", "4. $50+"])
o["FirstOrder"] = o.Customer.map(bands).astype(str)

out = os.path.join(os.path.dirname(__file__), "..", "data")
# 1) monthly activity by cohort and first-order band
m = o.groupby(["Cohort", "FirstOrder", "Month"]).agg(ActiveCustomers=("Customer", "nunique"), Orders=("Date", "size"), Revenue=("Amount", "sum")).reset_index()
m["Revenue"] = m.Revenue.round(2)
m.to_csv(f"{out}/monthly.csv", index=False)

# 2) customers by time to second order, with 18-month value
sec = o[o.Date > o.First].groupby("Customer").Date.min()
gap = (sec - first.reindex(sec.index)).dt.days
bucket = pd.cut(gap, [0, 30, 90, 180, 999], labels=["1. Within 30 days", "2. 31-90 days", "3. 91-180 days", "4. After 180 days"]).astype(str)
cust = o.groupby("Customer").agg(Cohort=("Cohort", "first"), FirstOrder=("FirstOrder", "first"), Orders=("Date", "size"), Revenue=("Amount", "sum"))
cust["SecondOrder"] = bucket.reindex(cust.index).fillna("5. Never came back")
s = cust.groupby(["Cohort", "FirstOrder", "SecondOrder"]).agg(Customers=("Orders", "size"), Orders=("Orders", "sum"), Revenue=("Revenue", "sum")).reset_index()
s["Revenue"] = s.Revenue.round(2)
s.to_csv(f"{out}/second_order.csv", index=False)

# 3) revenue concentration by customer decile (10 = top spenders)
cust["Decile"] = pd.qcut(cust.Revenue.rank(method="first"), 10, labels=range(1, 11)).astype(int)
p = cust.groupby("Decile").agg(Customers=("Orders", "size"), Revenue=("Revenue", "sum")).reset_index()
p["Revenue"] = p.Revenue.round(2)
p.to_csv(f"{out}/deciles.csv", index=False)
print(len(o), "orders,", len(cust), "customers")
