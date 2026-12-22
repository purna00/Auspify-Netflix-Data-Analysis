
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent

# Load the cleaned dataset
file_path = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "netflix_titles_cleaned.csv"
)

df = pd.read_csv(file_path)

print("\nCOUNTRY-WISE NETFLIX CONTENT ANALYSIS")
print("-" * 40)

# Select rows that have country information
country_df = df.dropna(subset=["country"]).copy()

# Split countries when a title has multiple countries
country_df["country"] = country_df["country"].str.split(",")

# Create one row per title-country association
country_df = country_df.explode("country")

# Remove extra spaces around country names
country_df["country"] = country_df["country"].str.strip()

# Remove empty country entries
country_df = country_df[country_df["country"] != ""]

# Count titles associated with each country
country_counts = country_df["country"].value_counts()

print("\nTotal countries identified:", country_counts.size)
print("\nTop 10 Countries by Title Count:")
print(country_counts.head(10))

# Create the output folder
output_folder = PROJECT_DIR / "task3_country_analysis"
output_folder.mkdir(parents=True, exist_ok=True)

# Save the full country ranking
country_counts.rename_axis("Country").reset_index(
    name="Title Count"
).to_csv(
    output_folder / "country_content_counts.csv",
    index=False
)

# Create a horizontal bar chart
top_countries = country_counts.head(10).sort_values()

plt.figure(figsize=(10, 6))
top_countries.plot(kind="barh")

plt.title("Top 10 Countries by Netflix Title Count")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()

chart_path = output_folder / "top_10_countries.png"
plt.savefig(chart_path, dpi=300)
plt.show()

print("\nChart saved to:", chart_path)
print("\nFull country ranking saved in:", output_folder)
print("\nTASK 3 COUNTRY ANALYSIS COMPLETED")
