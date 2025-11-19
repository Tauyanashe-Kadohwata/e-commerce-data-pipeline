import os
import pandas as pd
from pipeline.utils.config import settings
from pipeline.extractors.file_extractor import FileExtractor

def test_run():
    print(f"Testing extraction from: {settings.data_path}")
    
    # This check ensures the test fails gracefully if the data directory is missing
    if not os.path.exists(settings.data_path):
        print(f"ERROR: The folder '{settings.data_path}' does not exist.")
        return

    extractor = FileExtractor(data_dir=settings.data_path)
    df = extractor.extract()
    
    if df.empty:
        print("Result: DataFrame is empty. Check if zip files exist in /data.")
    else:
        print("\n--- Success! ---")
        print(df.head())
        print(f"\nTotal Rows: {len(df)}")

if __name__ == "__main__":
    test_run()