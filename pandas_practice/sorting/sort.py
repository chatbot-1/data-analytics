import pandas as pd

df = pd.read_excel("SampleSuperstore.xlsx")
# print(df.head(10))
print(df.sort_values(by=["Sales", "Quantity"], ascending=False).head(10))