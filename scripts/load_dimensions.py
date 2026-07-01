import pandas as pd
from sqlalchemy import text

from db import engine

from logger_config import logger

# ==========================================================
# Load Vendor Dimension
# ==========================================================

def load_vendor():

    logger.info("Loading Dim Vendor...")

    df = pd.read_csv("data/vendor_lookup.csv")

    sql = text("""
        INSERT INTO dim_vendor
        (
            vendor_code,
            vendor_name
        )
        VALUES
        (
            :vendor_code,
            :vendor_name
        )

        ON CONFLICT (vendor_code)

        DO UPDATE
        SET
            vendor_name = EXCLUDED.vendor_name;
    """)

    with engine.begin() as conn:

        for _, row in df.iterrows():

            conn.execute(
                sql,
                {
                    "vendor_code": int(row["vendor_code"]),
                    "vendor_name": row["vendor_name"]
                }
            )

    logger.info(f"{len(df)} Vendor records processed.")


# ==========================================================
# Load Payment Type Dimension
# ==========================================================

def load_payment_type():

    logger.info("Loading Dim Payment Type...")

    df = pd.read_csv("data/payment_type_lookup.csv")

    sql = text("""
        INSERT INTO dim_payment_type
        (
            payment_type_code,
            payment_type_name
        )
        VALUES
        (
            :payment_type_code,
            :payment_type_name
        )

        ON CONFLICT (payment_type_code)

        DO UPDATE
        SET
            payment_type_name = EXCLUDED.payment_type_name;
    """)

    with engine.begin() as conn:

        conn.execute(sql, df.to_dict(orient="records"))

    logger.info(f"{len(df)} Payment Type records processed.")


# ==========================================================
# Load Rate Dimension
# ==========================================================

def load_rate():

    logger.info("Loading Dim Rate...")

    df = pd.read_csv("data/rate_lookup.csv")

    sql = text("""
        INSERT INTO dim_rate
        (
            rate_code,
            rate_description
        )
        VALUES
        (
            :rate_code,
            :rate_description
        )

        ON CONFLICT (rate_code)

        DO UPDATE
        SET
            rate_description = EXCLUDED.rate_description;
    """)

    with engine.begin() as conn:

        conn.execute(sql, df.to_dict(orient="records"))

    logger.info(f"{len(df)} Rate records processed.")


# ==========================================================
# Load Location Dimension
# ==========================================================

def load_location():

    logger.info("Loading Dim Location...")

    df = pd.read_csv("data/location_lookup.csv")

    sql = text("""
        INSERT INTO dim_location
        (
            location_code,
            zone
        )
        VALUES
        (
            :location_code,
            :zone
        )

        ON CONFLICT (location_code)

        DO UPDATE
        SET
            zone = EXCLUDED.zone;
    """)

    with engine.begin() as conn:

        conn.execute(sql, df.to_dict(orient="records"))

    logger.info(f"{len(df)} Location records processed.")