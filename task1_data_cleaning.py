
import pandas as pd
from pathlib import Path

# Find the project folder automatically
PROJECT_DIR = Path(__file__).resolve().parent

# Location of the original Netflix dataset
file_path = PROJECT_DIR / "data" / "raw" / "netflix_titles.csv"

# Load the dataset
df = pd.read_csv(file_path)

# Display the first five records
print("\nFIRST FIVE ROWS")
print(df.head())

# Display dataset dimensions
print("\nDATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Count missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Count duplicate rows
print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

# TASK 1: DATA CLEANING

print("\n--- STARTING DATA CLEANING ---")

# Make a copy so the original dataset stays unchanged
cleaned_df = df.copy()

# Remove duplicate rows
before_duplicates = len(cleaned_df)
cleaned_df = cleaned_df.drop_duplicates()
duplicates_removed = before_duplicates - len(cleaned_df)

print("Duplicate rows removed:", duplicates_removed)

# Remove extra spaces from text columns
text_columns = cleaned_df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    cleaned_df[column] = cleaned_df[column].apply(
        lambda value: value.strip() if isinstance(value, str) else value
    )

# Standardize selected text columns
for column in ["type", "country", "rating"]:
    if column in cleaned_df.columns:
        cleaned_df[column] = cleaned_df[column].apply(
            lambda value: value.title() if isinstance(value, str) else value
        )

# Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(cleaned_df.isnull().sum())

# Save the cleaned dataset
output_folder = PROJECT_DIR / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "netflix_titles_cleaned.csv"
cleaned_df.to_csv(output_file, index=False)

print("\nCleaned dataset saved to:")
print(output_file)

print("\nOriginal rows:", len(df))
print("Cleaned rows:", len(cleaned_df))
print("\nTASK 1 CLEANING COMPLETED")
