from prefect import flow, task, get_run_logger

from etl import (
    load_lookup_dimensions,
    load_date_dimension,
    load_time_dimension,
    extract_and_clean,
    load_fact_table
)


@task(name="Load Lookup Dimensions")
def task_load_lookup_dimensions():
    load_lookup_dimensions()


@task(name="Load Date Dimension")
def task_load_date_dimension():
    load_date_dimension()


@task(name="Load Time Dimension")
def task_load_time_dimension():
    load_time_dimension()


@task(name="Extract and Clean Data")
def task_extract_and_clean():
    return extract_and_clean()


@task(name="Load Fact Table")
def task_load_fact_table(df):
    load_fact_table(df)

@flow(name="NYC Taxi ETL Pipeline")
def taxi_etl_pipeline():

    logger = get_run_logger()

    logger.info("NYC Taxi ETL Flow Started")

    try:

        task_load_lookup_dimensions()

        task_load_date_dimension()

        task_load_time_dimension()

        df = task_extract_and_clean()

        task_load_fact_table(df)

        logger.info("NYC Taxi ETL Flow Completed Successfully")

    except Exception as ex:

        logger.error(f"ETL Flow Failed : {ex}")

        raise

if __name__ == "__main__":
    taxi_etl_pipeline()