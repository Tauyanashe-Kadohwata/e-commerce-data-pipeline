import psycopg2
import pandas as pd
import contextlib
import warnings
from sqlalchemy import text
from pipeline.utils.config import settings
from pipeline.utils import get_db_engine

class DBExtractor:
    """Extractor for retrieving data from the PostgreSQL database.
       Utilizes SQLAlchemy for database connections and pandas for data handling.
    Methods:
        get_customers: Retrieves customer data from the 'customers' table.
        get_products: Retrieves product data from the 'products' table.
    Args:
        None
    Returns:
        pd.DataFrame: DataFrames containing the requested data.
    """
    def __init__(self):
        self.engine = get_db_engine()
        self.conn = None

    def __enter__(self):
        self.conn = self.engine.connect()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if self.conn:
            self.conn.close()

    def get_customers(self) -> pd.DataFrame:
        query = "SELECT * FROM customers;"
        return pd.read_sql(text(query), self.conn)

    def get_products(self) -> pd.DataFrame:
        query = "SELECT * FROM products;"
        return pd.read_sql(text(query), self.conn)