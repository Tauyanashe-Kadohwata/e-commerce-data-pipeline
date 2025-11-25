from abc import ABC, abstractmethod
import pandas as pd

class IExtractor(ABC):
    """
    Interface for all data extraction classes.
    Defines the contract for extracting data from various sources.
    Methods:
        extract() -> pd.DataFrame: Extracts data and returns it as a Pandas DataFrame.
    """
    
    @abstractmethod
    def extract(self) -> pd.DataFrame:
        """
        Reads data from the source and returns a Pandas DataFrame.
        Returns:
            pd.DataFrame: Extracted data as a DataFrame.
        """
        pass