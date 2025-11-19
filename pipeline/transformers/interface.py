from abc import ABC, abstractmethod
import pandas as pd

class ITransformer(ABC):
    """
    Interface for data transformation.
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
        """
        pass