import os
import json
import zipfile
import io
import pandas as pd
from typing import List, Dict
from pipeline.extractors.interface import IExtractor
from pathlib import Path

class FileExtractor(IExtractor):
    """
    Concrete implementation of IExtractor for the File System.
    It handles nested zip archives:
    Master Zip -> Daily Zip (in memory) -> JSON parts.
    """

    def __init__(self, data_dir: str):
        """
        :param data_dir: The absolute path to the 'data' directory.
        """
        self.data_dir = Path(data_dir)

    def extract(self) -> pd.DataFrame:
        """
        Reads all nested event data and returns a single combined DataFrame.
        """
        print(f"Starting extraction from: {self.data_dir}")
        
        all_events: List[Dict[str, any]] = []
        
        # 1. Find all Master Zip files (e.g., events_week_42.zip)
        master_zip_files = list(self.data_dir.glob("*.zip"))
        
        if not master_zip_files:
            print("⚠️  No zip files found!")
            return pd.DataFrame()

        for master_path in master_zip_files:
            print(f"  ↳ Processing master archive: {master_path.name}")
            
            # 2. Open the Master Zip
            with zipfile.ZipFile(master_path, "r") as master_zip:
                
                # List files inside the master zip
                for inner_filename in master_zip.namelist():
                    
                    # We only care about the daily zip files inside
                    if inner_filename.endswith(".zip"):
                        
                        # 3. Read the inner zip bytes into RAM
                        inner_zip_bytes = master_zip.read(inner_filename)
                        daily_zip_buffer = io.BytesIO(inner_zip_bytes)
                        
                        # 4. Open the Daily Zip from RAM
                        with zipfile.ZipFile(daily_zip_buffer) as daily_zip:
                            
                            # 5. Iterate through the JSON part files
                            for json_filename in daily_zip.namelist():
                                if json_filename.endswith(".json"):
                                    
                                    # Read and Parse JSON
                                    with daily_zip.open(json_filename) as f:
                                        # json.load reads directly from the file-like object
                                        data_part = json.load(f)
                                        
                                        # Add the list of events to our master list
                                        all_events.extend(data_part)

        print(f"Extraction complete. Loaded {len(all_events)} events.")
        
        # 6. Convert the list of dictionaries to a Pandas DataFrame
        return pd.DataFrame(all_events)