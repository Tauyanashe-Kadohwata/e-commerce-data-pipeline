from pipeline.utils.config import settings
from pipeline.extractors import FileExtractor, DBExtractor
from pipeline.transformers import SalesTransformer
from pipeline.loaders import FileLoader
from pipeline.utils.logging_setup import logger

def run_pipeline():
    """Main function to run the ETL pipeline for e-commerce sales data.
    Steps:
    1. Extract data from files and database.
    2. Transform data to generate sales reports.
    3. Load reports into CSV files, partitioned by product category.
    Args:
        None
    Returns:
        None
    """
    logger.info("Starting E-commerce ETL Pipeline")
    logger.info("[1/3] Extracting Data")
   
    file_extractor = FileExtractor(data_dir=settings.data_path)
    events_df = file_extractor.extract()
    
    if events_df.empty:
        logger.error("Critical: No events found. Stopping.")
        return

    try:
        with DBExtractor() as db_extractor:
            customers_df = db_extractor.get_customers()
            products_df = db_extractor.get_products()
            
    except Exception as e:
        logger.error(f"Critical: Database extraction failed: {e}")
        return

    logger.info("[2/3] Transforming Data")
    transformer = SalesTransformer()
    final_report = transformer.transform(
        events_df=events_df, 
        customers_df=customers_df, 
        products_df=products_df
    )

    logger.info("[3/3] Loading Data")
    loader = FileLoader(output_dir="reports")
    
    loader.load(final_report, "final_sales_report.csv")
    
    loader.load_split_reports(final_report, split_by_col="category")

    logger.info("Pipeline finished successfully.")