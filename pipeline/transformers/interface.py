from abc import ABC, abstractmethod
import pandas as pd

class ITransformer(ABC):
    """
    Interface for data transformation.
    Defines the contract for transforming raw dataframes into a final report.
    """
    
    @abstractmethod
    def transform(
        self, 
        events_df: pd.DataFrame, 
        customers_df: pd.DataFrame, 
        products_df: pd.DataFrame
    ) -> pd.DataFrame:
        """
        Takes raw dataframes, merges them, cleans them, 
        and returns the final aggregated report.
        Args:
            events_df (pd.DataFrame): DataFrame containing event data.
            customers_df (pd.DataFrame): DataFrame containing customer data.
            products_df (pd.DataFrame): DataFrame containing product data.
        Returns:
            pd.DataFrame: The final transformed report.
        """
        pass