import pandas as pd
from logger_config import logger

# ==========================================================
# Read Dataset
# ==========================================================

df = pd.read_parquet("data/yellow_tripdata_2023-01.parquet")

# logger.info("=" * 80)
# logger.info("NULL RECORDS BY VENDOR")
# logger.info("=" * 80)

null_df = df[df["passenger_count"].isnull()]

# vendor_counts = (
#     null_df["VendorID"]
#     .value_counts()
#     .sort_index()
# )

# for vendor, count in vendor_counts.items():
#     logger.info(f"Vendor {vendor:<2} : {count:,}")

# same_null = (
#     df["passenger_count"].isnull()
#     &
#     df["RatecodeID"].isnull()
#     &
#     df["store_and_fwd_flag"].isnull()
#     &
#     df["congestion_surcharge"].isnull()
#     &
#     df["airport_fee"].isnull()
# ).sum()

# logger.info(f"All five columns NULL together : {same_null:,}")

# logger.info("=" * 80)
# logger.info("NULL RECORDS BY VENDOR & PAYMENT")
# logger.info("=" * 80)

# logger.info(
#     null_df
#     .groupby(["VendorID", "payment_type"])
#     .size()
# )


logger.info("=" * 80)
logger.info("PAYMENT TYPE 0 ANALYSIS")
logger.info("=" * 80)

payment_zero = df[df["payment_type"] == 0]

# logger.info(f"Records : {len(payment_zero):,}")

# logger.info(f"Negative Fare : {(payment_zero['fare_amount'] < 0).sum():,}")

# logger.info(f"Zero Total Amount : {(payment_zero['total_amount'] == 0).sum():,}")

# logger.info(f"Negative Distance : {(payment_zero['trip_distance'] < 0).sum():,}")

# # Export first 100 records
# payment_zero.head(100).to_csv(
#     "output/payment_type_0_sample.csv",
#     index=False
# )

# print("CSV created successfully.")

negative_fare = df[df["fare_amount"] < 0]

negative_fare.to_csv(
    "output/negative_fare_records.csv",
    index=False
)

logger.info(f"Negative Fare Records : {len(negative_fare):,}")