import logging
import sys
import os

def setup_logger(name: str = "ecommerce_pipeline", log_file: str = "pipeline.log"):
    """
    Sets up a logger that writes to console (stdout) and a file.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    c_handler = logging.StreamHandler(sys.stdout)
    
    f_handler = logging.FileHandler(log_file)

    
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
    c_handler.setFormatter(formatter)
    f_handler.setFormatter(formatter)

    logger.addHandler(c_handler)
    logger.addHandler(f_handler)

    return logger

logger = setup_logger()