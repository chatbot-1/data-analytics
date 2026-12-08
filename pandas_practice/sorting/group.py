import pandas as pd

df = pd.read_excel("SampleSuperstore.xlsx")

grp = df.groupby("Sales")["Quantity"].sum()
print(grp)