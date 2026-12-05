import pandas as pd

filename = './dataFile/train.csv'
df = pd.read_csv(filename)


age = df['Age'].mean()
df["Age"] = df['Age'].fillna(age)
df.isnull().sum()

print(df.isnull().sum())