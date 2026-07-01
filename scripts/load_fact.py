import pandas as pd

from sqlalchemy import text

from db import engine
from logger_config import logger

def load_fact(df):

    logger.info("=" * 80)
    logger.info("LOADING FACT TABLE")
    logger.info("=" * 80)

    logger.info(f"Input Records : {len(df):,}")

    logger.info("Generating Date Keys...")

    df["pickup_date_id"] = (
        df["tpep_pickup_datetime"]
        .dt.strftime("%Y%m%d")
        .astype(int)
    )

    df["dropoff_date_id"] = (
        df["tpep_dropoff_datetime"]
        .dt.strftime("%Y%m%d")
        .astype(int)
    )

    logger.info("Generating Time Keys...")

    df["pickup_time_id"] = (
        df["tpep_pickup_datetime"]
        .dt.strftime("%H%M%S")
        .astype(int)
    )

    df["dropoff_time_id"] = (
        df["tpep_dropoff_datetime"]
        .dt.strftime("%H%M%S")
        .astype(int)
    )

    logger.info("Reading Dimension Tables...")

    dim_vendor = pd.read_sql(
        "SELECT vendor_id, vendor_code FROM dim_vendor",
        engine
    )

    dim_payment = pd.read_sql(
        """
        SELECT payment_type_id,
               payment_type_code
        FROM dim_payment_type
        """,
        engine
    )

    dim_rate = pd.read_sql(
        """
        SELECT rate_id,
               rate_code
        FROM dim_rate
        """,
        engine
    )

    dim_location = pd.read_sql(
        """
        SELECT location_id,
               location_code
        FROM dim_location
        """,
        engine
    )

    logger.info("Dimension Tables Loaded Successfully.")

    logger.info("Mapping Vendor...")

    df = df.merge(
        dim_vendor,
        left_on="VendorID",
        right_on="vendor_code",
        how="left"
    )

    logger.info("Mapping Payment Type...")

    df = df.merge(
        dim_payment,
        left_on="payment_type",
        right_on="payment_type_code",
        how="left"
    )

    logger.info("Mapping Rate Code...")

    df = df.merge(
        dim_rate,
        left_on="RatecodeID",
        right_on="rate_code",
        how="left"
    )

    logger.info("Mapping Pickup Location...")

    pickup_location = dim_location.rename(
        columns={
            "location_id": "pickup_location_id",
            "location_code": "PULocationID"
        }
    )

    df = df.merge(
        pickup_location,
        on="PULocationID",
        how="left"
    )

    logger.info("Mapping Dropoff Location...")

    dropoff_location = dim_location.rename(
        columns={
            "location_id": "dropoff_location_id",
            "location_code": "DOLocationID"
        }
    )

    df = df.merge(
        dropoff_location,
        on="DOLocationID",
        how="left"
    )

    fact_df = df[
    [
        "pickup_date_id",
        "pickup_time_id",
        "dropoff_date_id",
        "dropoff_time_id",
        "vendor_id",
        "payment_type_id",
        "rate_id",
        "pickup_location_id",
        "dropoff_location_id",
        "store_and_fwd_flag",
        "passenger_count",
        "trip_distance",
        "fare_amount",
        "extra",
        "mta_tax",
        "tip_amount",
        "tolls_amount",
        "improvement_surcharge",
        "congestion_surcharge",
        "airport_fee",
        "total_amount"
    ]]

    logger.info("Validating Dimension Mapping...")

    if fact_df[
        [
            "vendor_id",
            "payment_type_id",
            "rate_id",
            "pickup_location_id",
            "dropoff_location_id"
        ]
    ].isnull().any().any():

        logger.error("Dimension mapping failed. NULL foreign keys found.")
        raise Exception("Dimension mapping failed.")

    logger.info("Dimension Mapping Successful.")

    logger.info(f"Fact Records Ready : {len(fact_df):,}")

    logger.info("Loading FACT_TAXI_TRIP...")

    try:
        
        with engine.begin() as conn:
              # Only for development/testing
            conn.execute(
                text("TRUNCATE TABLE fact_taxi_trip RESTART IDENTITY")
            )

            fact_df.to_sql(
                "fact_taxi_trip",
                conn,
                if_exists="append",
                index=False,
                method="multi",
                chunksize=10000
            )

        logger.info(
            f"{len(fact_df):,} records inserted successfully into FACT_TAXI_TRIP."
        )

    except Exception:

        logger.exception("Failed to load FACT_TAXI_TRIP.")

        raise

    logger.info("=" * 80)
    logger.info("FACT TABLE LOADING COMPLETED")
    logger.info("=" * 80)
    