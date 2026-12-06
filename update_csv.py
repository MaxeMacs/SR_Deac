import pandas as pd

df = pd.read_csv('laptops.csv')

df['item_id'] = [f"item_{i}" for i in range(len(df))]

df.to_csv('laptops.csv', index=False)

print("Added IDs to the Laptops dataset and saved as item_id")