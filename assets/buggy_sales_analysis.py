import pandas as pd

# Intentional bug: revenue column name and grouping are wrong.
df = pd.read_csv("assets/sales_data.csv")
monthly = df.groupby("month")["revenue"].sum()
print(monthly)
print("Top product:", df.groupby("product")["revenue"].sum().sort_values(ascending=False).head(1))
