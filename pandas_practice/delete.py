import pandas as pd

data = {
    "name": ['ram', 'shyam', 'ghanshyam', 'dhanshaym', 'aditi', 'jagdish', 'raj', 'simran'],
    "age": [10, 20, 30, 40, 50, 60, 56, 98],
    "salary": [50000, 40000, 34000, 86000, 34000, 45000, 23000, 45000],
    "perf_score": [85, 90, 87, 92, 88, 80, 95, 89]
}

df = pd.DataFrame(data)

# df = df.drop(columns=["age"])
# df = df.drop(columns=["age", "salary"])
# df = df.drop(index=[1, 2, 3, 4])
df = df[df["age"] > 50]
print(df)