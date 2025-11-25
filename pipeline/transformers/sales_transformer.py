import pandas as pd
from pipeline.transformers.interface import ITransformer
from pipeline.utils import logger

class SalesTransformer(ITransformer):
    """
    Transformer to process sales events and generate sales reports.
    Args:
        ITransformer (_type_): _description_
    Returns:
        Transformed data from dataframes
    """
    def transform(
        self, 
        events_df: pd.DataFrame, 
        customers_df: pd.DataFrame, 
        products_df: pd.DataFrame
    ) -> pd.DataFrame:
        
        logger.info(f"Starting Transformation Logic. Input Events: {len(events_df)}")

        purchases = events_df[events_df["event_type"] == "purchase"].copy()
        logger.info(f"Found {len(purchases)} purchase events")

        if purchases.empty:
            logger.warning("Warning: No purchase events found!")
            return pd.DataFrame()

        purchases["product_id"] = purchases["product_id"].astype(str)
        purchases["customer_id"] = purchases["customer_id"].astype(str)
        products_df["product_id"] = products_df["product_id"].astype(str)
        customers_df["customer_id"] = customers_df["customer_id"].astype(str)

        merged_with_products = purchases.merge(products_df, on="product_id", how="left")
        
        missing_products = merged_with_products[merged_with_products["price"].isna()]
        if not missing_products.empty:
            logger.warning(f"MISMATCH: {len(missing_products)} purchases missing Product IDs.")
        
        full_data = merged_with_products.merge(customers_df, on="customer_id", how="left")
        
        missing_customers = full_data[full_data["customer_segment"].isna()]
        if not missing_customers.empty:
             logger.warning(f"MISMATCH: {len(missing_customers)} purchases missing Customer IDs.")

        full_data["quantity"] = full_data["quantity"].fillna(1)
        full_data["total_revenue"] = full_data["quantity"] * full_data["price"]

        final_report = full_data.groupby(["category", "customer_segment"]).agg(
            total_revenue=("total_revenue", "sum"),
            units_sold=("quantity", "sum"),
            unique_customers=("customer_id", "nunique")
        ).reset_index()

        final_report["total_revenue"] = final_report["total_revenue"].round(2)

        logger.info(f"Transformation complete. Final Report has {len(final_report)} rows.")
        return final_report