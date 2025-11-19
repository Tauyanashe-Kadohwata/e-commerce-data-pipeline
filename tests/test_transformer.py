import pandas as pd
from pipeline.transformers.sales_transformer import SalesTransformer

def test_transformation_logic():
    print("🧪 Testing Sales Transformer Logic...")

    # 1. Create Mock Data (Fake inputs)
    # Events: 1 Purchase, 1 View (View should be ignored)
    events_data = {
        "event_type": ["purchase", "view_product"],
        "product_id": ["p001", "p001"],
        "customer_id": ["c001", "c001"],
        "quantity": [2, None]
    }
    events_df = pd.DataFrame(events_data)

    # Products: p001 costs $100.00
    products_df = pd.DataFrame({
        "product_id": ["p001"],
        "category": ["Electronics"],
        "price": [100.00]
    })

    # Customers: c001 is a VIP
    customers_df = pd.DataFrame({
        "customer_id": ["c001"],
        "customer_segment": ["VIP"]
    })

    # 2. Run the Transformer
    transformer = SalesTransformer()
    result_df = transformer.transform(events_df, customers_df, products_df)

    # 3. Verify Results
    print("\n--- Result Report ---")
    print(result_df)

    # Check Math: 2 units * $100 = $200 Revenue
    expected_revenue = 200.00
    actual_revenue = result_df.iloc[0]["total_revenue"]
    
    if actual_revenue == expected_revenue:
        print(f"\n✅ Math Check Passed: Revenue is {actual_revenue}")
    else:
        print(f"\n❌ Math Check Failed: Expected {expected_revenue}, got {actual_revenue}")

if __name__ == "__main__":
    test_transformation_logic()