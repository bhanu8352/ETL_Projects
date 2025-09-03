import pandas as pd
df = pd.read_csv("imdb_top_1000.csv")
print(df.head())

print(df.columns)
print(df.dtypes)

# clean & convert Gross columns 

df ['Gross'] = df['Gross'].str.replace(',', '').str.strip()
df['Gross'] = pd.to_numeric(df['Gross'], errors='coerce')

print(df.dtypes)

#find the top grossing movie

top_movie = df.loc[df['Gross'].idxmax()]

print("The top grossing movie:", top_movie['Series_Title'], " | Gross:", top_movie['Gross'])

print("Average gross revenue:", df['Gross'].mean())
print("Median gross revenue:", df['Gross'].median())

print(df[['IMDB_Rating', 'Gross']].corr())

df.to_csv("imdb_top_1000_cleaned_data.csv", index=False)
print("cleaned data exported to imdb_top_1000_cleaned_data_csv")