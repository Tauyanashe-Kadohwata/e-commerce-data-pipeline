import os
import pandas as pd
from pathlib import Path
from pipeline.loaders.interface import ILoader
from pipeline.utils import logger

class FileLoader(ILoader):
    """_summary_
    Args:
        ILoader (_type_): _description_
        Loads sales report dataframes to CSV files in a specified directory.
    """
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def load(self, df: pd.DataFrame, filename: str) -> None:
        file_path = self.output_dir / filename
        logger.info(f"Saving report to: {file_path}")
        df.to_csv(file_path, index=False)
        logger.info("Save complete.")

    def load_split_reports(self, df: pd.DataFrame, split_by_col: str) -> None:
        logger.info(f"Partitioning report by '{split_by_col}'...")

        if split_by_col not in df.columns:
            logger.error(f"Error: Column '{split_by_col}' not found in DataFrame.")
            return

        unique_values = df[split_by_col].unique()

        for value in unique_values:
            subset = df[df[split_by_col] == value]
            
            clean_name = str(value).replace(" ", "_").lower()
            filename = f"sales_report_{clean_name}.csv"
            file_path = self.output_dir / filename
            
            logger.info(f"Saving partition: {filename}")
            subset.to_csv(file_path, index=False)

        logger.info(f"Partitioning complete. Created {len(unique_values)} files.")