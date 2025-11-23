import psycopg2
import pandas as pd
import contextlib
import warnings
from pipeline.utils.config import settings
from pipeline.utils import get_db_engine

class DBExtractor:
    def __init__(self):
        self.conn_params = {
            "host": settings.db_host,
            "port": settings.db_port,
            "user": settings.db_user,
            "password": settings.db_password,
            "dbname": settings.db_name
        }

    @contextlib.contextmanager
    def get_connection(self):
        conn = psycopg2.connect(**self.conn_params)
        try:
            yield conn
        finally:
            conn.close()

    def get_customers(self) -> pd.DataFrame:
        query = "SELECT * FROM customers;"
        with self.get_connection() as conn:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                return pd.read_sql(query, conn)

    def get_products(self) -> pd.DataFrame:
        query = "SELECT * FROM products;"
        with self.get_connection() as conn:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                return pd.read_sql(query, conn)