import pandas as pd
from logger_config import logger

# ==========================================================
# Read Dataset
# ==========================================================

df = pd.read_parquet("data/yellow_tripdata_2023-01.parquet")

logger.info("=" * 80)
logger.info("DATA PROFILING FOR CLEANING")
logger.info("=" * 80)

logger.info(f"Total Records : {len(df):,}")

# ==========================================================
# NULL VALUES
# ==========================================================

logger.info( "=" * 80)
logger.info("NULL VALUES")
logger.info("=" * 80)
logger.info(df.isnull().sum())
logger.info( "\n" )
# ==========================================================
# DATE RANGE
# ==========================================================

logger.info( "=" * 80)
logger.info("DATE RANGE")
logger.info("=" * 80)

logger.info(f"Pickup Min : {df['tpep_pickup_datetime'].min()}")
logger.info(f"Pickup Max : {df['tpep_pickup_datetime'].max()}")

logger.info(f"Dropoff Min : {df['tpep_dropoff_datetime'].min()}")
logger.info(f"Dropoff Max : {df['tpep_dropoff_datetime'].max()}")
logger.info( "\n" )
# ==========================================================
# PICKUP AFTER DROPOFF
# ==========================================================

logger.info("=" * 80)
logger.info("INVALID DATE/TIME")
logger.info("=" * 80)

invalid_time = (
    df["tpep_pickup_datetime"] >
    df["tpep_dropoff_datetime"]
).sum()

logger.info(f"Pickup > Dropoff : {invalid_time:,}")
logger.info( "\n" )
# ==========================================================
# NEGATIVE VALUES
# ==========================================================

logger.info( "=" * 80)
logger.info("NEGATIVE VALUES")
logger.info("=" * 80)

numeric_columns = [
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
]

for column in numeric_columns:

    count = (df[column] < 0).sum()

    logger.info(f"{column:25} : {count:,}")
logger.info( "\n" )
# ==========================================================
# DUPLICATE RECORDS
# ==========================================================

logger.info( "=" * 80)
logger.info("DUPLICATE RECORDS")
logger.info("=" * 80)

duplicates = df.duplicated().sum()

logger.info(f"Duplicate Rows : {duplicates:,}")
logger.info( "\n" )

# ==========================================================
# PASSENGER COUNT
# ==========================================================

logger.info( "=" * 80)
logger.info("PASSENGER COUNT")
logger.info("=" * 80)

logger.info(df["passenger_count"].value_counts(dropna=False).sort_index())
logger.info( "\n" )

# ==========================================================
# RATE CODE
# ==========================================================

logger.info( "=" * 80)
logger.info("RATE CODE")
logger.info("=" * 80)

logger.info(df["RatecodeID"].value_counts(dropna=False).sort_index())
logger.info( "\n" )

# ==========================================================
# PAYMENT TYPE
# ==========================================================

logger.info( "=" * 80)
logger.info("PAYMENT TYPE")
logger.info("=" * 80)

logger.info(df["payment_type"].value_counts(dropna=False).sort_index())
logger.info( "\n" )
# ==========================================================
# STORE AND FORWARD FLAG
# ==========================================================

logger.info( "=" * 80)
logger.info("STORE AND FORWARD FLAG")
logger.info("=" * 80)
logger.info(df["store_and_fwd_flag"].value_counts(dropna=False))
logger.info( "\n" )
logger.info("Data profiling completed successfully.")

logger.info("=" * 80)
logger.info("OUTSIDE JANUARY 2023")
logger.info("=" * 80)

outside_january = (
    (df["tpep_pickup_datetime"] < "2023-01-01") |
    (df["tpep_pickup_datetime"] >= "2023-02-01")
).sum()

logger.info(f"Records Outside January 2023 : {outside_january:,}")
