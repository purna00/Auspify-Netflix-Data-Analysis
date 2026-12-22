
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

# Count Movies and TV Shows
content_counts = df["type"].value_counts()

print("\nNETFLIX CONTENT TYPE ANALYSIS")
print("-" * 35)

print("\nContent Counts:")
print(content_counts)

# Calculate percentages
content_percentages = (
    df["type"].value_counts(normalize=True) * 100
)

print("\nContent Percentages:")
print(content_percentages.round(2).astype(str) + "%")

# Create output folder
output_folder = PROJECT_DIR / "task2_content_analysis"
output_folder.mkdir(parents=True, exist_ok=True)

# Create a bar chart
plt.figure(figsize=(8, 5))
content_counts.plot(kind="bar", color=["steelblue", "orange"])

plt.title("Netflix Content Type Distribution")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.xticks(rotation=0)
plt.tight_layout()

bar_chart = output_folder / "content_type_bar_chart.png"
plt.savefig(bar_chart, dpi=300)
plt.show()

# Create a pie chart
plt.figure(figsize=(7, 7))
content_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Netflix Movies vs TV Shows")
plt.ylabel("")

plt.tight_layout()

pie_chart = output_folder / "content_type_pie_chart.png"
plt.savefig(pie_chart, dpi=300)
plt.show()

# Save summary as CSV
summary = pd.DataFrame({
    "Content Type": content_counts.index,
    "Count": content_counts.values,
    "Percentage": [
        round(value, 2)
        for value in content_percentages.values
    ]
})

summary.to_csv(
    output_folder / "content_type_summary.csv",
    index=False
)

print("\nCharts and summary saved in:")
print(output_folder)

print("\nTASK 2 CONTENT TYPE ANALYSIS COMPLETED")
