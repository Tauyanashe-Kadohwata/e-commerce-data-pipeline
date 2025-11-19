from pipeline.utils.config import settings
from pipeline.extractors.file_extractor import FileExtractor
from pipeline.extractors.db_extractor import DBExtractor
from pipeline.transformers.sales_transformer import SalesTransformer
from pipeline.loaders.file_loader import FileLoader

def run_pipeline():
    print("Starting E-commerce ETL Pipeline")

    # --- EXTRACT ---
    print("\n[1/3] Extracting Data...")
    
    # Get Events from Zips
    file_extractor = FileExtractor(data_dir=settings.data_path)
    events_df = file_extractor.extract()
    
    if events_df.empty:
        print("No events found. Stopping.")
        return

    # Get Context from DB
    db_extractor = DBExtractor()
    try:
        customers_df = db_extractor.get_customers()
        products_df = db_extractor.get_products()
    except Exception as e:
        print(f"Database extraction failed: {e}")
        return

    # ---TRANSFORM ---
    print("\n[2/3] Transforming Data...")
    transformer = SalesTransformer()
    final_report = transformer.transform(
        events_df=events_df, 
        customers_df=customers_df, 
        products_df=products_df
    )

    # ---LOAD ---
    print("\n[3/3] Loading Data...")
    loader = FileLoader(output_dir="reports")
    
    # 1. Saving the Master Report (All data)
    loader.load(final_report, "final_sales_report.csv")

    # 2. Saving the Split Reports (Bonus Task)
    loader.load_split_reports(final_report, split_by_col="category")

    print("\n Pipeline finished successfully!")