import json
import zipfile
import io
import pandas as pd
from pathlib import Path
from typing import List, Dict, Any
from pipeline.extractors.interface import IExtractor
from pipeline.utils.logging_setup import logger

class FileExtractor(IExtractor):
    """Extractor to read and process nested zip files containing JSON data.
    Reads master zip files from a specified directory, extracts daily zip files within them,
    and loads JSON data into a pandas DataFrame.
    Args:
        data_dir (str): Directory containing the master zip files.
    Returns:
        pd.DataFrame: DataFrame containing all extracted events.
    """
    def __init__(self, data_dir: str):
        self.data_dir = Path(data_dir)

    def extract(self) -> pd.DataFrame:
        logger.info(f"Starting extraction from: {self.data_dir}")
        
        all_events: List[Dict[str, Any]] = []
        master_zip_files = list(self.data_dir.glob("*.zip"))
        
        if not master_zip_files:
            logger.warning("No zip files found!")
            return pd.DataFrame()

        for master_path in master_zip_files:
            logger.info(f"Processing master archive: {master_path.name}")
            
            try:
                with zipfile.ZipFile(master_path, "r") as master_zip:
                    for inner_filename in master_zip.namelist():
                        if inner_filename.endswith(".zip"):
                            inner_zip_bytes = master_zip.read(inner_filename)
                            daily_zip_buffer = io.BytesIO(inner_zip_bytes)
                            
                            with zipfile.ZipFile(daily_zip_buffer) as daily_zip:
                                for json_filename in daily_zip.namelist():
                                    if json_filename.endswith(".json"):
                                        with daily_zip.open(json_filename) as f:
                                            data_part = json.load(f)
                                            all_events.extend(data_part)
            except Exception as e:
                logger.error(f"Failed to process {master_path.name}: {e}")

        logger.info(f"Extraction complete. Loaded {len(all_events)} events.")
        return pd.DataFrame(all_events)