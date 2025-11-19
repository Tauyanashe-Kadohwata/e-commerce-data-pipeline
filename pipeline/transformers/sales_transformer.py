import pandas as pd
from pipeline.transformers.interface import ITransformer

class SalesTransformer(ITransformer):
    """
    Processing logic to calculate sales per category and user segment.
    """

    def transform(
        self, 
        events_df: pd.DataFrame, 
        customers_df: pd.DataFrame, 
        products_df: pd.DataFrame
    ) -> pd.DataFrame:
        
        print("\n Starting Transformation Logic...")
        print(f"   🔍 Input Events: {len(events_df)} rows")

        # 1. Filter: We only care about 'purchase' events
        purchases = events_df[events_df["event_type"] == "purchase"].copy()
        
        # DEBUG: See how many purchases we found
        print(f"   🔍 Found {len(purchases)} purchase events (filtering out views)")

        if purchases.empty:
            print("   ⚠️ Warning: No purchase events found!")
            return pd.DataFrame()

        # 2. Clean Data Types (Ensure IDs are strings for matching)
        purchases["product_id"] = purchases["product_id"].astype(str)
        purchases["customer_id"] = purchases["customer_id"].astype(str)
        
        products_df["product_id"] = products_df["product_id"].astype(str)
        customers_df["customer_id"] = customers_df["customer_id"].astype(str)

        # 3. Enrich: Join with Products
        # Using left join to retain all purchase records
        merged_with_products = purchases.merge(
            products_df, 
            on="product_id", 
            how="left"
        )
        
        # DEBUG: Check for missing products
        # If 'price' is NaN, it means the product_id wasn't found in the DB
        missing_products = merged_with_products[merged_with_products["price"].isna()]
        if not missing_products.empty:
            print(f"MISMATCH: {len(missing_products)} purchases reference product IDs missing from the Database.")
        else:
            print("All products matched successfully.")

        # 4. Joining with Customers
        full_data = merged_with_products.merge(
            customers_df, 
            on="customer_id", 
            how="left"
        )

        # DEBUG: Checking for missing customers
        missing_customers = full_data[full_data["customer_segment"].isna()]
        if not missing_customers.empty:
             print(f"MISMATCH: {len(missing_customers)} purchases reference customer IDs missing from the Database.")
        else:
            print("All customers matched successfully.")

        # 5. Calculation: Total Revenue
        full_data["quantity"] = full_data["quantity"].fillna(1)
        full_data["total_revenue"] = full_data["quantity"] * full_data["price"]

        # 6. Aggregation
        final_report = full_data.groupby(
            ["category", "customer_segment"]
        ).agg(
            total_revenue=("total_revenue", "sum"),
            units_sold=("quantity", "sum"),
            unique_customers=("customer_id", "nunique")
        ).reset_index()

        # 7. Rounding
        final_report["total_revenue"] = final_report["total_revenue"].round(2)

        print(f"Transformation complete. Final Report has {len(final_report)} rows.")
        return final_report