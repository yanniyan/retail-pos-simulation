import pandas as pd
import numpy as np

# --------------------
# CONFIG
# --------------------
N_TRANSACTIONS = 18000

PRODUCT_CSV = "Product_Master.csv"
STORE_CSV = "Store_Master.csv"
CALENDAR_CSV = "Calendar_2025_2026.csv"
OUTPUT_CSV = "Sales_Transactions.csv"

# --------------------
# LOAD DIMENSIONS
# --------------------
products = pd.read_csv(PRODUCT_CSV)
stores = pd.read_csv(STORE_CSV)
calendar = pd.read_csv(CALENDAR_CSV)

# Ensure Date is datetime if not already
calendar["Date"] = pd.to_datetime(calendar["Date"])

# --------------------
# WEIGHT LOGIC
# --------------------

# Weekday weights (Mon–Sun)
weekday_weights = {
    "Monday": 0.8,
    "Tuesday": 0.9,
    "Wednesday": 1.0,
    "Thursday": 1.1,
    "Friday": 1.3,
    "Saturday": 1.5,
    "Sunday": 1.4
}

# Store performance tiers
store_weights = {
    1: 1.4,
    2: 1.0,
    3: 0.7
}

# SKU popularity (simple Pareto-like)
# Extract numeric part of SKU_ID (e.g., SHO-001 → 1)
products["SKU_Num"] = products["SKU_ID"].str.extract(r'(\d+)$').astype(int)

# Every 10th product is more popular
products["PopularityWeight"] = np.where(
    products["SKU_Num"] % 10 == 0, 3.0, 1.0
)

# Calendar weekday weights
calendar["DayOfWeek"] = calendar["Date"].dt.day_name()
calendar["DayWeight"] = calendar["DayOfWeek"].map(weekday_weights)

# Store weights from Tier
stores["Weight"] = stores["Tier"].map(store_weights)

# --------------------
# DRAW SAMPLES
# --------------------

# Dates (weighted by weekday)
date_probs = calendar["DayWeight"] / calendar["DayWeight"].sum()
dates = np.random.choice(
    calendar["Date"],
    size=N_TRANSACTIONS,
    p=date_probs
)

# Stores (weighted by Tier)
store_probs = stores["Weight"] / stores["Weight"].sum()
store_ids = np.random.choice(
    stores["Store_ID"],
    size=N_TRANSACTIONS,
    p=store_probs
)

# Products (weighted by popularity)
prod_probs = products["PopularityWeight"] / products["PopularityWeight"].sum()
SKU_IDs = np.random.choice(
    products["SKU_ID"],
    size=N_TRANSACTIONS,
    p=prod_probs
)

# Quantities (mostly 1, sometimes 2, rarely 3)
quantities = np.random.choice(
    [1, 2, 3],
    size=N_TRANSACTIONS,
    p=[0.75, 0.20, 0.05]
)

# --------------------
# BUILD FACT TABLE
# --------------------
sales = pd.DataFrame({
    "Transaction_ID": np.arange(1, N_TRANSACTIONS + 1),
    "Date": dates,
    "Store_ID": store_ids,
    "SKU_ID": SKU_IDs,
    "Quantity": quantities
})

# Optional: sort by Date then Transaction_ID for nicer feel
sales = sales.sort_values(["Date", "Transaction_ID"]).reset_index(drop=True)

# --------------------
# SAVE
# --------------------
sales.to_csv(OUTPUT_CSV, index=False)
print(f"Generated {len(sales)} rows into {OUTPUT_CSV}")
