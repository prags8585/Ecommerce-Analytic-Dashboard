import pandas as pd
from sqlalchemy import create_engine

def main():
    engine = create_engine("sqlite:///ecommerce.db")

    customers = pd.read_csv("seeds/customers.csv")
    products = pd.read_csv("seeds/products.csv")
    orders = pd.read_csv("seeds/orders.csv")

    customers.to_sql("customers", engine, if_exists="replace", index=False)
    products.to_sql("products", engine, if_exists="replace", index=False)
    orders.to_sql("orders", engine, if_exists="replace", index=False)

    print("[ingest] Loaded tables: customers, products, orders into ecommerce.db")

if __name__ == "__main__":
    main()
