import pandas as pd
df = pd.read_csv("imdb_top_1000_cleaned_data.csv")
print(df.head())

print(df.columns)
print(df.dtypes)