import os
import pandas as pd
from pathlib import Path
from pipeline.loaders.interface import ILoader

class FileLoader(ILoader):
    """
    Saves DataFrames to CSV files in a specific directory.
    """

    def __init__(self, output_dir: str):
        """
        :param output_dir: The folder where files will be saved.
        """
        self.output_dir = Path(output_dir)
        # Ensure the output directory exists
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def load(self, df: pd.DataFrame, filename: str) -> None:
        """
        Saves the entire DataFrame as a single CSV.
        """
        file_path = self.output_dir / filename
        print(f"💾 Saving report to: {file_path}")
        df.to_csv(file_path, index=False)
        print("Save complete.")

    # 👇 NEW METHOD ADDED HERE
    def load_split_reports(self, df: pd.DataFrame, split_by_col: str) -> None:
        """
        Splits the DataFrame by unique values in a column and saves separate files.
        Example: sales_report_Electronics.csv, sales_report_Clothing.csv
        """
        print(f"\n Partitioning report by '{split_by_col}'...")

        if split_by_col not in df.columns:
            print(f" Error: Column '{split_by_col}' not found in DataFrame.")
            return

        # Get unique values (e.g., Electronics, Home, Apparel)
        unique_values = df[split_by_col].unique()

        for value in unique_values:
            # 1. Filter data
            subset = df[df[split_by_col] == value]
            
            # 2. Create a clean filename (remove spaces, lower case)
            # e.g., "Electronics" -> "sales_report_electronics.csv"
            clean_name = str(value).replace(" ", "_").lower()
            filename = f"sales_report_{clean_name}.csv"
            file_path = self.output_dir / filename
            
            # 3. Save
            print(f" Saving partition: {filename}")
            subset.to_csv(file_path, index=False)

        print(f" Partitioning complete. Created {len(unique_values)} files.")