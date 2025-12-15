
import pandas as pd

df = pd.read_csv("books_data.csv")

print("Dataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nRating Counts:")
print(df['Rating'].value_counts())
