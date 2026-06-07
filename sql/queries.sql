-- ============================================================
-- Author: Anshu
-- Project: Flight Delay Analytics Pipeline
-- Script: SQL Queries — pulling insights from 1.9M flights
-- Note: run these one by one in pgAdmin, not all at once
-- ============================================================


-- ── QUERY 1: BASIC LOOK AT THE DATA ─────────────────────────
-- just checking what we're working with first
SELECT *
FROM flights
LIMIT 10;


-- ── QUERY 2: WHICH AIRLINE DELAYS THE MOST? ─────────────────
-- average arrival delay per airline, worst first
SELECT
    "UniqueCarrier" AS airline,
    ROUND(AVG("ArrDelay")::numeric, 2) AS avg_arrival_delay,
    COUNT(*) AS total_flights
FROM flights
WHERE "ArrDelay" IS NOT NULL
GROUP BY "UniqueCarrier"
ORDER BY avg_arrival_delay DESC;


-- ── QUERY 3: WHICH MONTH IS WORST FOR FLYING? ───────────────
-- higher number = more delays that month
SELECT
    "Month",
    ROUND(AVG("ArrDelay")::numeric, 2) AS avg_delay,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN "ArrDelay" > 15 THEN 1 ELSE 0 END) AS delayed_flights
FROM flights
GROUP BY "Month"
ORDER BY "Month";


-- ── QUERY 4: TOP 10 WORST DEPARTURE AIRPORTS ────────────────
-- airports causing the most ground delays
SELECT
    "Origin" AS airport,
    ROUND(AVG("DepDelay")::numeric, 2) AS avg_dep_delay,
    COUNT(*) AS total_flights
FROM flights
WHERE "DepDelay" IS NOT NULL
GROUP BY "Origin"
ORDER BY avg_dep_delay DESC
LIMIT 10;


-- ── QUERY 5: WHAT CAUSES MOST DELAYS? ───────────────────────
-- breaking down total minutes lost to each delay cause
SELECT
    ROUND(SUM("CarrierDelay")::numeric, 0) AS carrier_delay_mins,
    ROUND(SUM("WeatherDelay")::numeric, 0) AS weather_delay_mins,
    ROUND(SUM("NASDelay")::numeric, 0) AS nas_delay_mins,
    ROUND(SUM("SecurityDelay")::numeric, 0) AS security_delay_mins,
    ROUND(SUM("LateAircraftDelay")::numeric, 0) AS late_aircraft_mins
FROM flights;


-- ── QUERY 6: RANKING AIRLINES BY PERFORMANCE ────────────────
-- using window function to rank — this is the fancy SQL stuff
SELECT
    "UniqueCarrier" AS airline,
    ROUND(AVG("ArrDelay")::numeric, 2) AS avg_delay,
    COUNT(*) AS total_flights,
    RANK() OVER (ORDER BY AVG("ArrDelay") ASC) AS performance_rank
FROM flights
WHERE "ArrDelay" IS NOT NULL
GROUP BY "UniqueCarrier"
ORDER BY performance_rank;


-- ── QUERY 7: BEST AND WORST ROUTES ──────────────────────────
-- top 10 worst routes in america by average delay
SELECT
    "Origin" || ' → ' || "Dest" AS route,
    ROUND(AVG("ArrDelay")::numeric, 2) AS avg_delay,
    COUNT(*) AS total_flights
FROM flights
WHERE "ArrDelay" IS NOT NULL
GROUP BY "Origin", "Dest"
HAVING COUNT(*) > 100
ORDER BY avg_delay DESC
LIMIT 10;


-- ── QUERY 8: CANCELLATION RATE BY AIRLINE ───────────────────
-- which airline cancels the most flights
-- VVI # Note: Cancelled flights were excluded during cleaning
# because they have no ArrDelay values — cancellation
# analysis would require separate handling of that subset
SELECT
    "UniqueCarrier" AS airline,
    COUNT(*) AS total_flights,
    SUM("Cancelled") AS total_cancelled,
    ROUND(SUM("Cancelled") * 100.0 / COUNT(*), 2) AS cancellation_rate_pct
FROM flights
GROUP BY "UniqueCarrier"
ORDER BY cancellation_rate_pct DESC;


-- ── QUERY 9: DELAY TRENDS BY DAY OF WEEK ────────────────────
-- is friday really the worst day to fly?
SELECT
    CASE "DayOfWeek"
        WHEN 1 THEN 'Monday'
        WHEN 2 THEN 'Tuesday'
        WHEN 3 THEN 'Wednesday'
        WHEN 4 THEN 'Thursday'
        WHEN 5 THEN 'Friday'
        WHEN 6 THEN 'Saturday'
        WHEN 7 THEN 'Sunday'
    END AS day_name,
    ROUND(AVG("ArrDelay")::numeric, 2) AS avg_delay,
    COUNT(*) AS total_flights
FROM flights
GROUP BY "DayOfWeek"
ORDER BY "DayOfWeek";


-- ── QUERY 10: SEASON VS DELAYS ───────────────────────────────
-- does summer really have more delays than winter?
SELECT
    "Season",
    ROUND(AVG("ArrDelay")::numeric, 2) AS avg_delay,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN "IsDelayed" = 1 THEN 1 ELSE 0 END) AS delayed_flights
FROM flights
GROUP BY "Season"
ORDER BY avg_delay DESC;