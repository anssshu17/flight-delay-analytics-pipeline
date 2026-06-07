# ============================================================
# Author: Anshu
# Project: Flight Delay Analytics Pipeline
# Script: Exploratory Data Analysis (EDA)
# Note: Now that data is clean, let's actually find the story
#       hiding inside 1.9M flights
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# just setting a consistent style for all plots
sns.set_theme(style="darkgrid")
plt.rcParams["figure.figsize"] = (12, 6)

# loading the cleaned file — not the raw one
print("loading cleaned data...")
flights = pd.read_csv("../data/cleaned_flights.csv")
print(f"loaded — {flights.shape[0]:,} rows")

# ── QUESTION 1: WHICH AIRLINE DELAYS THE MOST? ───────────────
print("\n--- Airline Delay Analysis ---")

# average arrival delay per airline
airline_delay = (
    flights.groupby("UniqueCarrier")["ArrDelay"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)
airline_delay.columns = ["Airline", "AvgArrDelay"]
print(airline_delay)

plt.figure()
sns.barplot(data=airline_delay, x="Airline", y="AvgArrDelay", hue="Airline", legend=False, palette="Reds_r")
plt.title("Average Arrival Delay by Airline (minutes)", fontsize=14)
plt.xlabel("Airline Code")
plt.ylabel("Avg Delay (mins)")
plt.tight_layout()
plt.savefig("../data/01_airline_delay.png")
plt.show()
print("saved — 01_airline_delay.png")

# ── QUESTION 2: WHICH MONTH IS WORST FOR FLYING? ─────────────
print("\n--- Monthly Delay Trends ---")

monthly = (
    flights.groupby("Month")["ArrDelay"]
    .mean()
    .reset_index()
)
monthly.columns = ["Month", "AvgDelay"]

# mapping month numbers to names — easier to read on chart
month_names = {
    1:"Jan", 2:"Feb", 3:"Mar", 4:"Apr",
    5:"May", 6:"Jun", 7:"Jul", 8:"Aug",
    9:"Sep", 10:"Oct", 11:"Nov", 12:"Dec"
}
monthly["MonthName"] = monthly["Month"].map(month_names)
print(monthly)

plt.figure()
sns.lineplot(data=monthly, x="MonthName", y="AvgDelay", marker="o", color="tomato")
plt.title("Average Flight Delay by Month", fontsize=14)
plt.xlabel("Month")
plt.ylabel("Avg Delay (mins)")
plt.tight_layout()
plt.savefig("../data/02_monthly_delay.png")
plt.show()
print("saved — 02_monthly_delay.png")

# ── QUESTION 3: WORST AIRPORTS ────────────────────────────────
print("\n--- Worst Origin Airports ---")

# top 15 airports with highest average departure delay
airport_delay = (
    flights.groupby("Origin")["DepDelay"]
    .mean()
    .sort_values(ascending=False)
    .head(15)
    .reset_index()
)
airport_delay.columns = ["Airport", "AvgDepDelay"]
print(airport_delay)

plt.figure()
sns.barplot(data=airport_delay, x="AvgDepDelay", y="Airport", hue="Airport", legend=False, palette="Oranges_r")
plt.title("Top 15 Airports with Highest Avg Departure Delay", fontsize=14)
plt.xlabel("Avg Departure Delay (mins)")
plt.ylabel("Airport Code")
plt.tight_layout()
plt.savefig("../data/03_airport_delay.png")
plt.show()
print("saved — 03_airport_delay.png")

# ── QUESTION 4: WHAT CAUSES MOST DELAYS? ─────────────────────
print("\n--- Delay Causes Breakdown ---")

delay_causes = {
    "Carrier": flights["CarrierDelay"].sum(),
    "Weather": flights["WeatherDelay"].sum(),
    "NAS": flights["NASDelay"].sum(),
    "Security": flights["SecurityDelay"].sum(),
    "Late Aircraft": flights["LateAircraftDelay"].sum()
}

causes_df = pd.DataFrame(
    list(delay_causes.items()),
    columns=["Cause", "TotalMins"]
).sort_values("TotalMins", ascending=False)

print(causes_df)

plt.figure()
sns.barplot(data=causes_df, x="TotalMins", y="Cause", hue="Cause", legend=False, palette="Blues_r")
plt.title("Total Delay Minutes by Cause", fontsize=14)
plt.xlabel("Total Delay (mins)")
plt.ylabel("Cause")
plt.tight_layout()
plt.savefig("../data/04_delay_causes.png")
plt.show()
print("saved — 04_delay_causes.png")

# ── QUESTION 5: DELAY BY DAY OF WEEK ─────────────────────────
print("\n--- Delays by Day of Week ---")

day_names = {
    1:"Monday", 2:"Tuesday", 3:"Wednesday",
    4:"Thursday", 5:"Friday", 6:"Saturday", 7:"Sunday"
}

day_delay = (
    flights.groupby("DayOfWeek")["ArrDelay"]
    .mean()
    .reset_index()
)
day_delay["DayName"] = day_delay["DayOfWeek"].map(day_names)
print(day_delay)

plt.figure()
sns.barplot(data=day_delay, x="DayName", y="ArrDelay", hue="DayName", legend=False, palette="Purples_r")
plt.title("Average Arrival Delay by Day of Week", fontsize=14)
plt.xlabel("Day")
plt.ylabel("Avg Delay (mins)")
plt.tight_layout()
plt.savefig("../data/05_day_delay.png")
plt.show()
print("saved — 05_day_delay.png")

print("\nall done — 5 charts saved in data/ folder")