import psycopg2
import pandas as pd
from pipeline.utils.config import settings

class DBExtractor:
    """
    Extracts reference data (Customers, Products) from PostgreSQL.
    """

    def __init__(self):
        # The connection string/params from the settings
        self.conn_params = {
            "host": settings.db_host,
            "port": settings.db_port,
            "user": settings.db_user,
            "password": settings.db_password,
            "dbname": settings.db_name
        }

    def get_connection(self):
        """Helper to create a new connection."""
        return psycopg2.connect(**self.conn_params)

    def get_customers(self) -> pd.DataFrame:
        """
        Fetches the 'customers' table.
        """
        query = "SELECT * FROM customers;"
        
        # Context Manager
        with self.get_connection() as conn:
            return pd.read_sql(query, conn)

    def get_products(self) -> pd.DataFrame:
        """
        Fetches the 'products' table.
        """
        query = "SELECT * FROM products;"
        
        with self.get_connection() as conn:
            return pd.read_sql(query, conn)