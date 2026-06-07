# ============================================================
# Author: Anshu
# Project: Flight Delay Analytics Pipeline
# Script: Data Cleaning
# Note: Starting with raw data — 1.9M rows, let's see what
#       we're actually dealing with before anything else
# ============================================================

import pandas as pd
import numpy as np

# loading the data first — this might take a second given the size
print("Reading the dataset, hold on...")
flights = pd.read_csv("../data/DelayedFlights.csv")

print(f"okay we're in — {flights.shape[0]:,} rows and {flights.shape[1]} columns")

# just a quick look before touching anything
print("\nFirst few rows:")
print(flights.head())

print("\nColumn names we're working with:")
print(flights.columns.tolist())

# checking what's missing — always do this before anything else
print("\nMissing values (in %):")
missing = (flights.isnull().sum() / len(flights)) * 100
print(missing[missing > 0].sort_values(ascending=False))

# that first unnamed column is just the old index — don't need it
flights.drop(columns=["Unnamed: 0"], inplace=True)
print("\ndropped the unnecessary index column")

# ── HANDLING MISSING VALUES ───────────────────────────────────
# for delay reason columns, missing probably just means no delay
# so filling with 0 makes sense here
delay_cols = [
    "CarrierDelay", 
    "WeatherDelay",
    "NASDelay", 
    "SecurityDelay", 
    "LateAircraftDelay"
]
flights[delay_cols] = flights[delay_cols].fillna(0)

# can't do much with a row if we don't know if it was delayed or not
flights.dropna(subset=["ArrDelay", "DepDelay"], inplace=True)

# flights that weren't cancelled won't have a code — filling that in
flights["CancellationCode"] = flights["CancellationCode"].fillna("Not Cancelled")

print("missing values sorted out")

# ── FIX DATA TYPES ────────────────────────────────────────────
# these came in as floats for some reason, converting to int
flights["Month"] = flights["Month"].astype(int)
flights["DayofMonth"] = flights["DayofMonth"].astype(int)
flights["DayOfWeek"] = flights["DayOfWeek"].astype(int)

print("fixed the data types — month/day columns were floats for some reason")

# ── DUPLICATES ────────────────────────────────────────────────
before = len(flights)
flights.drop_duplicates(inplace=True)
after = len(flights)
print(f"removed {before - after:,} duplicate rows")

# ── ADDING USEFUL COLUMNS ─────────────────────────────────────
# FAA counts a flight as delayed if it arrives 15+ mins late
flights["IsDelayed"] = (flights["ArrDelay"] > 15).astype(int)

# adding season — want to see if summer/winter affects delays
def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    else:
        return "Fall"

flights["Season"] = flights["Month"].apply(get_season)

print("added IsDelayed and Season columns — will be useful later")

# ── SAVE CLEANED FILE ─────────────────────────────────────────
# saving as a new file — never overwrite raw data
flights.to_csv("../data/cleaned_flights.csv", index=False)

print(f"\nall done — cleaned file saved")
print(f"final shape: {flights.shape[0]:,} rows × {flights.shape[1]} columns")