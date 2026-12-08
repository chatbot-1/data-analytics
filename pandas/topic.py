import pandas as pd

df = pd.read_excel("SampleSuperstore.xlsx")
print(f"shape: {df.shape}")
print(f"column names: {df.columns}") 