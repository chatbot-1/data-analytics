import pandas as pd

data = {
    "name": ['ram', "shyam", 'ghanshyam', 'dhanshaym', 'aditi', 'jagdish', 'raj', 'simran'],
    "age": [10, None, 30, 40, 50, 60, 56, 98],
    "salary": [50000, None, 34000, 86000, 34000, 45000, 23000, 45000],
    "perf_score": [85, None, 87, 92, 88, 80, 95, 89]
}

df = pd.DataFrame(data)

df['age'] = df['age'].interpolate()
df['salary'] = df['salary'].interpolate()
df['perf_score'] = df['perf_score'].interpolate()
print(df)