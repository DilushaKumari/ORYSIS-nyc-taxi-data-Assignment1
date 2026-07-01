from datetime import datetime, timedelta

import pandas as pd

from sqlalchemy import text
from streamlit import logger

from db import engine

from logger_config import logger

def load_date():

    logger.info("Loading Dim Date...")

    start_date = datetime(2023, 1, 1)
    end_date = datetime(2023, 12, 31)

    rows = []

    current_date = start_date

    while current_date <= end_date:

        rows.append(
            {
                "date_id": int(current_date.strftime("%Y%m%d")),
                "full_date": current_date.date(),
                "day": current_date.day,
                "month": current_date.month,
                "month_name": current_date.strftime("%B"),
                "year": current_date.year,
                "day_of_week": current_date.isoweekday(),
                "day_name": current_date.strftime("%A")
            }
        )

        current_date += timedelta(days=1)

    df = pd.DataFrame(rows)

    sql = text("""
        INSERT INTO dim_date
        (
            date_id,
            full_date,
            day,
            month,
            month_name,
            year,
            day_of_week,
            day_name
        )
        VALUES
        (
            :date_id,
            :full_date,
            :day,
            :month,
            :month_name,
            :year,
            :day_of_week,
            :day_name
        )

        ON CONFLICT (date_id)

        DO UPDATE SET

            full_date = EXCLUDED.full_date,
            day = EXCLUDED.day,
            month = EXCLUDED.month,
            month_name = EXCLUDED.month_name,
            year = EXCLUDED.year,
            day_of_week = EXCLUDED.day_of_week,
            day_name = EXCLUDED.day_name;
    """)

    with engine.begin() as conn:

        conn.execute(sql, df.to_dict(orient="records"))

    logger.info(f"{len(df)} Date records processed.")

# ==========================================================
# Load Time Dimension
# Generates one record for every second in a day
# Total Records = 24 × 60 × 60 = 86,400
# ==========================================================

def load_time():

    logger.info("Loading Dim Time...")

    rows = []

    # Generate every second in a day
    for hour in range(24):

        for minute in range(60):

            for second in range(60):

                current_time = datetime(
                    2023,
                    1,
                    1,
                    hour,
                    minute,
                    second
                )

                rows.append(
                    {
                        "time_id": int(current_time.strftime("%H%M%S")),
                        "hour": hour,
                        "minute": minute,
                        "second": second,
                        "am_pm": current_time.strftime("%p")
                    }
                )

    df = pd.DataFrame(rows)

    sql = text("""
        INSERT INTO dim_time
        (
            time_id,
            hour,
            minute,
            second,
            am_pm
        )
        VALUES
        (
            :time_id,
            :hour,
            :minute,
            :second,
            :am_pm
        )

        ON CONFLICT (time_id)

        DO UPDATE
        SET
            hour = EXCLUDED.hour,
            minute = EXCLUDED.minute,
            second = EXCLUDED.second,
            am_pm = EXCLUDED.am_pm;
    """)

    with engine.begin() as conn:

        conn.execute(sql, df.to_dict(orient="records"))

    logger.info(f"{len(df):,} Time records processed.")