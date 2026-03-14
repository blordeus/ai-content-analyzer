import pandas as pd

# --- Load ---
df = pd.read_csv("../books_20260313_201707.csv", encoding="utf-8")

print(f"Total books scraped: {len(df)}")
print(f"Columns: {list(df.columns)}\n")

# --- Clean price column ---
# Right now price is a string like "£51.77" — strip the symbol and convert to float
df["price"] = df["price"].str.replace("£", "", regex=False).astype(float)

# --- Summary stats ---
print("=== Price Summary ===")
print(f"  Average price:  £{df['price'].mean():.2f}")
print(f"  Highest price:  £{df['price'].max():.2f}")
print(f"  Lowest price:   £{df['price'].min():.2f}")

# --- Ratings breakdown ---
print("\n=== Books by Rating ===")
rating_counts = df["rating"].value_counts()
for rating, count in rating_counts.items():
    print(f"  {rating}: {count} books")

# --- Average price per rating ---
print("\n=== Average Price by Rating ===")
avg_by_rating = df.groupby("rating")["price"].mean().sort_values(ascending=False)
for rating, avg in avg_by_rating.items():
    print(f"  {rating}: £{avg:.2f}")

# --- Top 5 most expensive ---
print("\n=== Top 5 Most Expensive ===")
top5 = df.sort_values("price", ascending=False).head(5)
for _, row in top5.iterrows():
    print(f"  {row['title']} — £{row['price']}")

# --- Filter: only five-star books ---
five_star = df[df["rating"] == "Five"]
print(f"\n=== Five Star Books ({len(five_star)} total) ===")
for _, row in five_star.head(5).iterrows():
    print(f"  {row['title']} — £{row['price']}")

# --- Export cleaned + analyzed data ---
df.to_csv("books_analyzed.csv", index=False)
print("\nCleaned data saved to books_analyzed.csv")