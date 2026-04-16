
#for Google sheets project including range (2 quarters September 2025 to current)

import pandas as pd

calendar = pd.date_range(start="2025-09-01", end="2026-03-31")

df = pd.DataFrame({
    "Date": calendar,
    "Year": calendar.year,
    "Month": calendar.month,
    "MonthName": calendar.strftime("%B"),
    "Day": calendar.day,
    "DayOfWeek": calendar.day_name(),
    "Week": calendar.isocalendar().week
})

df.to_csv("Calendar_2025_2026.csv", index=False)



'''
THIS IS FOR ONE YEAR 
import pandas as pd

df = pd.date_range(start="2026-01-01", end="2026-12-31").to_frame(index=False, name="Date")
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month_name()
df["Week"] = df["Date"].dt.isocalendar().week
df["DayOfWeek"] = df["Date"].dt.day_name()

df.to_csv("Calendar_2026.csv", index=False)

'''

'''
Create for other years 

Year range:
df = pd.date_range(start="2025-01-01", end="2025-12-31")

GENERATE MULTIPLE
for y in [2025, 2026, 2027]:
    df = pd.date_range(start=f"{y}-01-01", end=f"{y}-12-31").to_frame(index=False, name="Date")
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month_name()
    df["Week"] = df["Date"].dt.isocalendar().week
    df["DayOfWeek"] = df["Date"].dt.day_name()
    df.to_csv(f"Calendar_{y}.csv", index=False)

'''