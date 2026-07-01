/* ============================================================================
   NYC Taxi Analytics Queries
   Analysis Period: January 2023 - February 2023
   ============================================================================ */

-- ============================================================================
-- 1. Average Fare Amount per Mile
-- ============================================================================

SELECT
    ROUND(
        AVG(fare_amount / NULLIF(trip_distance, 0)),
        2
    ) AS average_fare_per_mile
FROM fact_taxi_trip
WHERE trip_distance > 0;


-- ============================================================================
-- 2. Total Revenue by Payment Type
-- ============================================================================

SELECT
    p.payment_type_name AS payment_type,
    ROUND(SUM(f.total_amount), 2) AS total_revenue
FROM fact_taxi_trip f
JOIN dim_payment_type p
    ON f.payment_type_id = p.payment_type_id
GROUP BY p.payment_type_name
ORDER BY total_revenue DESC;


-- ============================================================================
-- 3. Peak Hours for Taxi Rides
-- ============================================================================

SELECT
    CASE
        WHEN t.hour = 0 THEN '12 AM'
        WHEN t.hour < 12 THEN CONCAT(t.hour, ' AM')
        WHEN t.hour = 12 THEN '12 PM'
        ELSE CONCAT(t.hour - 12, ' PM')
    END AS peak_hour,
    COUNT(*) AS total_rides
FROM fact_taxi_trip f
JOIN dim_time t
    ON f.pickup_time_id = t.time_id
GROUP BY t.hour
ORDER BY t.hour;


-- ============================================================================
-- Additional KPI Queries
-- ============================================================================

-- Total Taxi Trips

SELECT
    COUNT(*) AS total_taxi_trips
FROM fact_taxi_trip;


-- Total Revenue

SELECT
    ROUND(SUM(total_amount), 2) AS total_revenue
FROM fact_taxi_trip;


-- Total Distance Travelled

SELECT
    ROUND(SUM(trip_distance), 2) AS total_distance_miles
FROM fact_taxi_trip;

