from sqlalchemy import text
from db import engine
from logger_config import logger

try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT current_database();"))

        logger.info("Connected Database :", result.scalar())

        result = conn.execute(text("SELECT version();"))

        logger.info("PostgreSQL Version")
        logger.info(result.scalar())

        logger.info("Database connection successful!")

except Exception as e:
    logger.info(" Database connection failed")
    logger.info(e)