from abc import ABC, abstractmethod
import pandas as pd

class IExtractor(ABC):
    """
    Interface for all data extraction classes.
    """
    
    @abstractmethod
    def extract(self) -> pd.DataFrame:
        """
        Reads data from the source and returns a Pandas DataFrame.
        """
        pass