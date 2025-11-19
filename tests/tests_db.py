import pandas as pd
from pipeline.extractors.db_extractor import DBExtractor

def test_db_connection():
    print("🔌 Testing Database Connection...")
    
    extractor = DBExtractor()
    
    try:
        # 1. Test Customers
        print("   Fetching Customers...")
        customers = extractor.get_customers()
        print(f"   ✅ Success! Retrieved {len(customers)} customers.")
        print(customers.head(2))
        
        print("-" * 20)
        
        # 2. Test Products
        print("   Fetching Products...")
        products = extractor.get_products()
        print(f"   ✅ Success! Retrieved {len(products)} products.")
        print(products.head(2))
        
    except Exception as e:
        print(f"❌ Database Error: {e}")
        print("   Check if Docker is running: 'docker-compose ps'")

if __name__ == "__main__":
    test_db_connection()