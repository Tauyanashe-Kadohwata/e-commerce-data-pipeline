import os
import pandas as pd
from pipeline.utils.config import settings
from pipeline.extractors.file_extractor import FileExtractor

def test_run():
    print(f"Testing extraction from: {settings.data_path}")
    if not os.path.exists(settings.data_path):
        print(f"ERROR: The folder '{settings.data_path}' does not exist.")
        return

    extractor = FileExtractor(data_dir=settings.data_path)
    df = extractor.extract()
    
    if df.empty:
        print("Result: DataFrame is empty. Check if zip files exist in /data.")
    else:
        print(df.head())
        print(f"Total Rows: {len(df)}")

if __name__ == "__main__":
    test_run()