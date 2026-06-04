import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Show first 5 rows
print("\nFIRST 5 ROWS")
print(df.head())

# Show dataset information
print("\nDATASET INFO")
print(df.info())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Remove missing values
df = df.dropna()

# Count Movies vs TV Shows
type_count = df['type'].value_counts()

print("\nMOVIES VS TV SHOWS")
print(type_count)

# Create Bar Chart
type_count.plot(kind='bar')

plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")

plt.show()

# Top 10 countries
top_countries = df['country'].value_counts().head(10)

print("\nTOP 10 COUNTRIES")
print(top_countries)

# Create Pie Chart
top_countries.plot(kind='pie', autopct='%1.1f%%')

plt.title("Top 10 Countries")
plt.ylabel("")

plt.show()

# Ratings count
ratings = df['rating'].value_counts().head(10)

print("\nTOP RATINGS")
print(ratings)

# Ratings Bar Chart
ratings.plot(kind='bar')

plt.title("Top Ratings on Netflix")
plt.xlabel("Ratings")
plt.ylabel("Count")

plt.show()

# Release year trend
release_year = df['release_year'].value_counts().sort_index()

release_year.plot(kind='line')

plt.title("Netflix Content Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Shows")

plt.show()

print("\nPROJECT COMPLETED SUCCESSFULLY")
