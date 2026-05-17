import pandas as pd

df = pd.read_csv("data/original_data.csv")

df.drop(['isbn10', 'isbn13', 'subtitle', 'thumbnail', 'published_year', 'average_rating', 'num_pages', 'ratings_count'], axis=1, inplace=True)
df.dropna(inplace=True, ignore_index=True)
df.rename(columns={'categories': 'category'}, inplace=True)
print(f"data info 2 \n {df.info()} \n")

# Group everything containing 'fiction' into one bucket
df.loc[df['category'].str.contains('fiction', case=False), 'category'] = 'Fiction'

# Replace categories appearing less than 10 times with 'Other'
counts = df['category'].value_counts()
rare_categories = counts[counts < 10].index
df['category'] = df['category'].replace(rare_categories, 'Other')

df.to_csv("data/cleaned_data_books.csv")
print("done")