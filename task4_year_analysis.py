
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent

# Load the cleaned Netflix dataset
file_path = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "netflix_titles_cleaned.csv"
)

df = pd.read_csv(file_path)

print("\nNETFLIX RELEASE YEAR TREND ANALYSIS")
print("-" * 40)

# Convert release_year to numeric
df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
)

# Count titles released each year
year_counts = (
    df.dropna(subset=["release_year"])
    .groupby("release_year")
    .size()
    .sort_index()
)

print("\nMost Recent 10 Release Years in the Dataset:")
print(year_counts.tail(10))

print("\nYear with the Highest Title Count:")
print("Year:", int(year_counts.idxmax()))
print("Titles:", int(year_counts.max()))

# Create output folder
output_folder = PROJECT_DIR / "task4_year_analysis"
output_folder.mkdir(parents=True, exist_ok=True)

# Save yearly counts
year_counts.rename_axis("Release Year").reset_index(
    name="Title Count"
).to_csv(
    output_folder / "yearly_release_counts.csv",
    index=False
)

# Create a trend chart
plt.figure(figsize=(12, 6))
plt.plot(year_counts.index, year_counts.values)

plt.title("Netflix Titles by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True, alpha=0.3)
plt.tight_layout()

chart_path = output_folder / "release_year_trend.png"
plt.savefig(chart_path, dpi=300)
plt.show()

print("\nTrend chart saved to:", chart_path)
print("Yearly counts saved in:", output_folder)
print("\nTASK 4 RELEASE YEAR ANALYSIS COMPLETED")
