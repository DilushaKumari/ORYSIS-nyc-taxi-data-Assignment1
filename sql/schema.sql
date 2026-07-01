-- ===========================================================
-- ORYSYS Data Engineering Assignment
-- Star Schema
-- Database : PostgreSQL 15.4
-- ===========================================================

-- ===========================================================
-- DROP TABLES (Optional)
-- ===========================================================

DROP TABLE IF EXISTS fact_taxi_trip CASCADE;
DROP TABLE IF EXISTS dim_vendor CASCADE;
DROP TABLE IF EXISTS dim_payment_type CASCADE;
DROP TABLE IF EXISTS dim_rate CASCADE;
DROP TABLE IF EXISTS dim_location CASCADE;
DROP TABLE IF EXISTS dim_date CASCADE;
DROP TABLE IF EXISTS dim_time CASCADE;

-- ===========================================================
-- DIM_VENDOR
-- ===========================================================

CREATE TABLE IF NOT EXISTS dim_vendor
(
    vendor_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    vendor_code INTEGER NOT NULL UNIQUE,

    vendor_name VARCHAR(100) NOT NULL
);

-- ===========================================================
-- DIM_PAYMENT_TYPE
-- ===========================================================

CREATE TABLE IF NOT EXISTS dim_payment_type
(
    payment_type_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    payment_type_code INTEGER NOT NULL UNIQUE,

    payment_type_name VARCHAR(100) NOT NULL
);

-- ===========================================================
-- DIM_RATE
-- ===========================================================

CREATE TABLE IF NOT EXISTS dim_rate
(
    rate_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    rate_code INTEGER NOT NULL UNIQUE,

    rate_description VARCHAR(100) NOT NULL
);

-- ===========================================================
-- DIM_LOCATION
-- ===========================================================

CREATE TABLE IF NOT EXISTS dim_location
(
    location_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    location_code INTEGER NOT NULL UNIQUE,

    zone VARCHAR(150)
);

-- ===========================================================
-- DIM_DATE
-- Smart Key Example : 20230115
-- ===========================================================

CREATE TABLE IF NOT EXISTS dim_date
(
    date_id INTEGER PRIMARY KEY,

    full_date DATE NOT NULL UNIQUE,

    day INTEGER NOT NULL,

    month INTEGER NOT NULL,

    month_name VARCHAR(20) NOT NULL,

    year INTEGER NOT NULL,

    day_of_week INTEGER NOT NULL,

    day_name VARCHAR(20) NOT NULL
);

-- ===========================================================
-- DIM_TIME
-- Smart Key Example : 143015
-- ===========================================================

CREATE TABLE IF NOT EXISTS dim_time
(
    time_id INTEGER PRIMARY KEY,

    hour INTEGER NOT NULL,

    minute INTEGER NOT NULL,

    second INTEGER NOT NULL,

    am_pm VARCHAR(2) NOT NULL
);

-- ===========================================================
-- FACT TABLE
-- Grain :
-- One row represents one completed taxi trip.
-- ===========================================================

CREATE TABLE IF NOT EXISTS fact_taxi_trip
(
    trip_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    pickup_date_id INTEGER NOT NULL,

    pickup_time_id INTEGER NOT NULL,

    dropoff_date_id INTEGER NOT NULL,

    dropoff_time_id INTEGER NOT NULL,

    vendor_id INTEGER NOT NULL,

    payment_type_id INTEGER NOT NULL,

    rate_id INTEGER NOT NULL,

    pickup_location_id INTEGER NOT NULL,

    dropoff_location_id INTEGER NOT NULL,

    store_and_fwd_flag CHAR(1),

    passenger_count INTEGER,

    trip_distance NUMERIC(10,2),

    fare_amount NUMERIC(10,2),

    extra NUMERIC(10,2),

    mta_tax NUMERIC(10,2),

    tip_amount NUMERIC(10,2),

    tolls_amount NUMERIC(10,2),

    improvement_surcharge NUMERIC(10,2),

    congestion_surcharge NUMERIC(10,2),

    airport_fee NUMERIC(10,2),

    total_amount NUMERIC(10,2),

    CONSTRAINT fk_pickup_date
        FOREIGN KEY (pickup_date_id)
        REFERENCES dim_date(date_id),

    CONSTRAINT fk_pickup_time
        FOREIGN KEY (pickup_time_id)
        REFERENCES dim_time(time_id),

    CONSTRAINT fk_dropoff_date
        FOREIGN KEY (dropoff_date_id)
        REFERENCES dim_date(date_id),

    CONSTRAINT fk_dropoff_time
        FOREIGN KEY (dropoff_time_id)
        REFERENCES dim_time(time_id),

    CONSTRAINT fk_vendor
        FOREIGN KEY (vendor_id)
        REFERENCES dim_vendor(vendor_id),

    CONSTRAINT fk_payment
        FOREIGN KEY (payment_type_id)
        REFERENCES dim_payment_type(payment_type_id),

    CONSTRAINT fk_rate
        FOREIGN KEY (rate_id)
        REFERENCES dim_rate(rate_id),

    CONSTRAINT fk_pickup_location
        FOREIGN KEY (pickup_location_id)
        REFERENCES dim_location(location_id),

    CONSTRAINT fk_dropoff_location
        FOREIGN KEY (dropoff_location_id)
        REFERENCES dim_location(location_id)
);

-- ===========================================================
-- INDEXES
-- ===========================================================

CREATE INDEX IF NOT EXISTS idx_fact_pickup_date
ON fact_taxi_trip(pickup_date_id);

CREATE INDEX IF NOT EXISTS idx_fact_pickup_time
ON fact_taxi_trip(pickup_time_id);

CREATE INDEX IF NOT EXISTS idx_fact_dropoff_date
ON fact_taxi_trip(dropoff_date_id);

CREATE INDEX IF NOT EXISTS idx_fact_dropoff_time
ON fact_taxi_trip(dropoff_time_id);

CREATE INDEX IF NOT EXISTS idx_fact_vendor
ON fact_taxi_trip(vendor_id);

CREATE INDEX IF NOT EXISTS idx_fact_payment
ON fact_taxi_trip(payment_type_id);

CREATE INDEX IF NOT EXISTS idx_fact_rate
ON fact_taxi_trip(rate_id);

CREATE INDEX IF NOT EXISTS idx_fact_pickup_location
ON fact_taxi_trip(pickup_location_id);

CREATE INDEX IF NOT EXISTS idx_fact_dropoff_location
ON fact_taxi_trip(dropoff_location_id);