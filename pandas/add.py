import pandas as pd

data = {
    "name": ['ram', 'shyam', 'ghanshyam', 'dhanshaym', 'aditi', 'jagdish', 'raj', 'simran'],
    "age": [10, 20, 30, 40, 50, 60, 56, 98],
    "salary": [50000, 40000, 34000, 86000, 34000, 45000, 23000, 45000],
    "perf_score": [85, 90, 87, 92, 88, 80, 95, 89]
}

df = pd.DataFrame(data)

# df["bonus"] = df["salary"] * 0.1
df.insert(3, "bonus", df['salary']*0.1)
df.insert(0, "employee id", range(1000, len(df) + 1000))
print(df)