import pandas as pd

df = pd.read_excel("SampleSuperstore.xlsx")

average_sales = df["Sales"].mean()
print(average_sales)