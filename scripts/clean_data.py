from pathlib import Path
import pandas as pd

from logger_config import logger


def clean_data(df, file_name):

    logger.info("=" * 80)
    logger.info("DATA CLEANING STARTED")
    logger.info("=" * 80)

    original_count = len(df)

    logger.info(f"Original Records : {original_count:,}")

    # ==========================================================
# Keep only records for the month of the source file
# ==========================================================

# Example:
# yellow_tripdata_2023-01.parquet -> 2023-01

    file_stem = Path(file_name).stem
    year_month = file_stem.replace("yellow_tripdata_", "")

    start_date = pd.to_datetime(f"{year_month}-01")

    end_date = start_date + pd.offsets.MonthBegin(1)

    df = df[
        (df["tpep_pickup_datetime"] >= start_date)
        &
        (df["tpep_pickup_datetime"] < end_date)
    ]

    logger.info(    f"After {year_month} Filter : {len(df):,}")

    # ==========================================================
    # Remove invalid trip times
    # ==========================================================

    invalid_time = (
        df["tpep_pickup_datetime"] >
        df["tpep_dropoff_datetime"]
    ).sum()

    df = df[
        df["tpep_pickup_datetime"]
        <=
        df["tpep_dropoff_datetime"]
    ]

    logger.info(f"Invalid Time Removed : {invalid_time:,}")

    # ==========================================================
    # Remove duplicate records - No need run this because there was not duplicate records in the dataset. But I am keeping this code for future use.
    # ==========================================================

    duplicate_count = df.duplicated().sum()

    df = df.drop_duplicates()

    logger.info(f"Duplicate Records Removed : {duplicate_count:,}")

    # ==========================================================
    # Remove negative trip distance
    # ==========================================================

    negative_distance = (df["trip_distance"] < 0).sum()

    df = df[df["trip_distance"] >= 0]

    logger.info(f"Negative Distance Removed : {negative_distance:,}")

    # ==========================================================
    # Remove negative monetary values
    # ==========================================================

    money_columns = [
        "fare_amount",
        "extra",
        "mta_tax",
        "tip_amount",
        "tolls_amount",
        "improvement_surcharge",
        "congestion_surcharge",
        "airport_fee",
        "total_amount"
    ]

    money_columns = [
        column
        for column in money_columns
        if column in df.columns
    ]
    
    if "airport_fee" not in df.columns:

        logger.info("airport_fee column not found. Creating column with default value 0.")

        df["airport_fee"] = 0

    airport_null = df["airport_fee"].isnull().sum()

    df["airport_fee"] = df["airport_fee"].fillna(0)

    logger.info(f"Airport Fee Updated : {airport_null:,}")
    # ==========================================================
    # Replace NULL values
    # ==========================================================

    passenger_null = df["passenger_count"].isnull().sum()

    df["passenger_count"] = df["passenger_count"].fillna(0)

    logger.info(f"Passenger Count Updated : {passenger_null:,}")

    rate_null = df["RatecodeID"].isnull().sum()

    df["RatecodeID"] = df["RatecodeID"].fillna(99)

    logger.info(f"Rate Code Updated : {rate_null:,}")

    store_null = df["store_and_fwd_flag"].isnull().sum()

    df["store_and_fwd_flag"] = df["store_and_fwd_flag"].fillna("N")

    logger.info(f"Store & Forward Updated : {store_null:,}")

    congestion_null = df["congestion_surcharge"].isnull().sum()

    df["congestion_surcharge"] = df["congestion_surcharge"].fillna(0)

    logger.info(f"Congestion Surcharge Updated : {congestion_null:,}")

    if "airport_fee" in df.columns:

        airport_null = df["airport_fee"].isnull().sum()

        df["airport_fee"] = df["airport_fee"].fillna(0)

        logger.info(f"Airport Fee Updated : {airport_null:,}")

    else:

        logger.info("airport_fee column not found.")

    df["airport_fee"] = 0

    logger.info(f"Airport Fee Updated : {airport_null:,}")

    logger.info(f"Final Records : {len(df):,}")

    logger.info("=" * 80)
    logger.info("DATA CLEANING COMPLETED")
    logger.info("=" * 80)

    return df