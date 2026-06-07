# ============================================================
# Author: Anshu
# Project: Flight Delay Analytics Pipeline
# Script: Load Cleaned Data into PostgreSQL
# Note: pushing 1.9M rows into postgres — will take a few
#       minutes, totally normal, just let it run
# ============================================================

import pandas as pd
from sqlalchemy import create_engine, text

# connecting to the flight_delays database we created in pgAdmin
# format is: postgresql://username:password@host:port/database
# change 'anshu123' to your actual postgres password

DB_URL = "postgresql://postgres:anshu123@localhost:5432/flight_delays"

print("connecting to PostgreSQL...")

engine = create_engine(DB_URL)

# just testing the connection before we push anything
try:
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    print("connected successfully!")
except Exception as e:
    print(f"connection failed — check your password: {e}")
    exit()

# loading our cleaned file
print("\nloading cleaned data...")
flights = pd.read_csv("../data/cleaned_flights.csv")
print(f"got {flights.shape[0]:,} rows ready to push")

# pushing to postgres — chunksize sends 10k rows at a time
# safer than sending 1.9M rows all at once
print("\npushing to PostgreSQL now...")
print("this will take 3-5 minutes — don't close anything...")

flights.to_sql(
    name="flights",        # this becomes the table name in postgres
    con=engine,
    if_exists="replace",   # starts fresh if table already exists
    index=False,           # don't need the pandas row numbers
    chunksize=10000        # 10k rows at a time
)

print("\ndone!")
print(f"{flights.shape[0]:,} rows are now sitting in PostgreSQL")
print("go check pgAdmin — expand flights_delay → Schemas → Tables")
print("you should see a 'flights' table there")