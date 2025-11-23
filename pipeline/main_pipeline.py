from pipeline.utils.config import settings
from pipeline.extractors import FileExtractor, DBExtractor
from pipeline.transformers import SalesTransformer
from pipeline.loaders import FileLoader
from pipeline.utils.logging_setup import logger

def run_pipeline():
    logger.info("Starting E-commerce ETL Pipeline...")

    # --- STEP 1: EXTRACT ---
    logger.info("[1/3] Extracting Data...")
    
    # 1.1 Get Events from Zips
    file_extractor = FileExtractor(data_dir=settings.data_path)
    events_df = file_extractor.extract()
    
    if events_df.empty:
        logger.error("Critical: No events found. Stopping.")
        return

    # 1.2 Get Context from DB
    db_extractor = DBExtractor()
    try:
        customers_df = db_extractor.get_customers()
        products_df = db_extractor.get_products()
    except Exception as e:
        logger.error(f"Critical: Database extraction failed: {e}")
        return

    # --- STEP 2: TRANSFORM ---
    logger.info("[2/3] Transforming Data...")
    transformer = SalesTransformer()
    final_report = transformer.transform(
        events_df=events_df, 
        customers_df=customers_df, 
        products_df=products_df
    )

    # --- STEP 3: LOAD ---
    logger.info("[3/3] Loading Data...")
    loader = FileLoader(output_dir="reports")
    
    # 1. Save Master Report
    loader.load(final_report, "final_sales_report.csv")
    
    # 2. Save Split Reports
    loader.load_split_reports(final_report, split_by_col="category")

    logger.info("Pipeline finished successfully.")