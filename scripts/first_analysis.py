import pandas as pd

file_path = "data/raw/air_quality_sample.csv"

df = pd.read_csv(file_path)
print("\nShape")
print(df.shape)

print("\nColumns")
print(df.columns.tolist())

print("\nFirst 10 records")
print(df.head(10))

print("\nData Types")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())

print("\nStatistical summary:")
print(df.describe(include="all"))