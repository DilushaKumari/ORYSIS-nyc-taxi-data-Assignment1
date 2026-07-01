import re

import pandas as pd
import glob

from load_dimensions import (
    load_vendor,
    load_payment_type,
    load_rate,
    load_location
)

from load_date_time import (
    load_date,
    load_time
)

from clean_data import clean_data
from load_fact import load_fact

from logger_config import logger

logger.info("TEST LOGGER")

def load_lookup_dimensions():
    load_vendor()
    load_payment_type()
    load_rate()
    load_location()


def load_date_dimension():
    load_date()


def load_time_dimension():
    load_time()


def extract_and_clean():
    parquet_files = sorted(glob.glob("data/yellow_tripdata_*.parquet"))

    pattern = re.compile(r"yellow_tripdata_\d{4}-(0[1-9]|1[0-2])\.parquet$")

    parquet_files = [
        file for file in parquet_files
        if pattern.search(file)
    ]

    cleaned_data = []

    for file in parquet_files:

        print(f"Processing : {file}")

        df = pd.read_parquet(file)

        df = clean_data(df, file)

        cleaned_data.append(df)

    final_df = pd.concat(cleaned_data, ignore_index=True)

    return final_df


def load_fact_table(df):
    load_fact(df)


def main():

    load_lookup_dimensions()

    load_date_dimension()

    load_time_dimension()

    df = extract_and_clean()

    load_fact_table(df)


if __name__ == "__main__":
    main()