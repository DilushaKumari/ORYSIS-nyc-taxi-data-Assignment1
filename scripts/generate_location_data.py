import pandas as pd
from logger_config import logger

# Read the official Taxi Zone lookup
df = pd.read_csv("data/taxi_zone_lookup.csv",    keep_default_na=False)

# Keep only the required columns
df = df[["LocationID", "Zone"]]

# Rename columns to match the dimension table
df.columns = ["location_code", "zone"]

# Save the new lookup file
df.to_csv("data/location_lookup.csv", index=False)

logger.info("location_lookup.csv created successfully!")