# ✈️ US Flight Delay Analysis 2008

I built this project to understand what's actually causing flight delays in the US —
not just surface level charts, but a full pipeline from raw messy data all the way 
to an interactive dashboard. The dataset has 1.9 million real flight records from 2008.

---

## Why I Built This

Flight delays are something everyone experiences but nobody really understands deeply.
I wanted to answer questions like — is weather really the main cause? Which airlines 
are genuinely bad? Is Friday actually the worst day to fly? The answers surprised me.

---

## Tools & Why I Used Each One

| Tool | What I used it for |
|---|---|
| Python (pandas) | Cleaning 1.9M rows — handling missing values, fixing data types, engineering new features |
| PostgreSQL | Storing the cleaned data in a structured database instead of just keeping a CSV |
| SQL | Writing queries to pull insights — including window functions to rank airlines |
| Tableau | Building the final interactive dashboard that tells the full story visually |

---

## The Pipeline

---

## What I Found — The Actual Insights

**Which airlines delay the most?**
YV (Mesa Air) and B6 (JetBlue) average 55 minutes of delay per flight.
But the more interesting finding — Southwest (WN) carried 376,000 flights
and still managed only 30 minutes average delay. That's impressive for their volume.

**What's actually causing delays?**
Everyone assumes weather. It's not weather.
Late Aircraft accounts for 31.5 million minutes of lost time — more than weather
and security combined. One delayed plane creates a chain reaction across the entire day.

**When should you fly?**
Worst month — December (49 mins avg). Holiday rush plus winter storms is a disaster.
Best month — October (31 mins avg). Quiet season, no holidays, good weather.
Worst day — Sunday, not Friday. Weekend delay buildup peaks on Sunday evening.
Best day — Saturday by a clear margin.

**Which airports are worst?**
Not JFK or LAX like most people expect.
The worst airports are small regional ones — CMX (116 mins), PLN (93 mins), SPI (84 mins).
Small airports have fewer runways and less staff — one bad flight ruins the whole day.

**Seasons breakdown:**
Winter is worst (45.8 mins), Summer is close behind (44.8 mins).
Fall is the sweet spot (34.7 mins) — fly in September or October if you can.

---

## SQL Highlights

Wrote 10 queries against 1.9M rows in PostgreSQL including:
- Aggregations to find average delay per airline, airport and month
- Window functions using RANK() OVER to rank all 20 airlines by performance
- CASE statements to map day numbers to day names
- HAVING clauses to filter routes with enough volume to be statistically meaningful

---

## Project Structure

---

## How to Run This Yourself

1. Download the dataset from Kaggle — US Airline Delay Dataset
2. Drop `DelayedFlights.csv` into the `data/` folder
3. Run `01_data_cleaning.py` — creates `cleaned_flights.csv`
4. Run `02_eda.py` — generates 5 analysis charts
5. Set up PostgreSQL, create a database called `flight_delays`
6. Run `03_load_to_postgres.py` — pushes 1.9M rows into the database
7. Open `queries.sql` in pgAdmin and run queries one by one
8. Open Tableau and connect to PostgreSQL to explore the dashboard

---

## Dataset
Source — Kaggle US Airlines Delay Dataset
Records — 1,928,369 flights
Year — 2008

---

## Updates
- November 2025 — Project completed
- Recent commits reflect code cleanup, improved
  documentation and readability improvements
