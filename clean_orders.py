import pandas as pd

def clean_orders(input_path, output_path):
    df = pd.read_csv(input_path)

    print("Raw Data:")
    print(df)

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df['amount'] = df['amount'].fillna(0)
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

    # Normalize currency
    df['currency'] = df['currency'].str.upper()

    # Drop invalid rows
    df = df.dropna(subset=['order_date'])

    print("\nCleaned Data:")
    print(df)

    df.to_csv(output_path, index=False)

if __name__ == "__main__":
    clean_orders("orders_raw.csv", "orders_cleaned.csv")