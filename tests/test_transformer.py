import pandas as pd
from pipeline.transformers.sales_transformer import SalesTransformer

def test_transformation_logic():
    events_data = {
        "event_type": ["purchase", "view_product"],
        "product_id": ["p001", "p001"],
        "customer_id": ["c001", "c001"],
        "quantity": [2, None]
    }

    events_df = pd.DataFrame(events_data)
    products_df = pd.DataFrame({
        "product_id": ["p001"],
        "category": ["Electronics"],
        "price": [100.00]
    })

    customers_df = pd.DataFrame({
        "customer_id": ["c001"],
        "customer_segment": ["VIP"]
    })
    
    transformer = SalesTransformer()
    result_df = transformer.transform(events_df, customers_df, products_df)
    print(result_df)

    expected_revenue = 200.00
    actual_revenue = result_df.iloc[0]["total_revenue"]
    
    if actual_revenue == expected_revenue:
        print(f"Math Check Passed: Revenue is {actual_revenue}")
    else:
        print(f"Math Check Failed: Expected {expected_revenue}, got {actual_revenue}")

if __name__ == "__main__":
    test_transformation_logic()