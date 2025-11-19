from abc import ABC, abstractmethod
import pandas as pd

class ILoader(ABC):
    """
    Interface for data loading (saving).
    """
    
    @abstractmethod
    def load(self, df: pd.DataFrame, filename: str) -> None:
        """
        Saves the dataframe to a destination.
        """
        pass