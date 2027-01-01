import pandas as pd
import numpy as np

# Load the sales dataset
df = pd.read_csv("practice-project/week-1/day-1/sales.csv")

# Display original dataset
print("Original Dataset:")
print(df.head())

# Check dataset shape
print("\nOriginal Shape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())

# Create a reusable data cleaning function
def clean_data(df):

    # Make a copy of the original dataset
    df = df.copy()

    # 1. Normalise column names
    df.columns = df.columns.str.strip().str.lower()

    # 2. Remove duplicate rows
    df = df.drop_duplicates()

    # 3. Fill missing numeric values with median
    numeric_columns = df.select_dtypes(include='number').columns

    for col in numeric_columns:
        df[col] = df[col].fillna(df[col].median())

    # 4. Convert date column to datetime
    df['sale_date'] = pd.to_datetime(df['sale_date'])

    return df


# Apply cleaning function
cleaned_df = clean_data(df)

print("\nCleaned Dataset:")
print(cleaned_df.head())

print("\nCleaned Shape:", cleaned_df.shape)

print("\nMissing Values After Cleaning:")
print(cleaned_df.isnull().sum())

print("\nDuplicate Rows After Cleaning:", cleaned_df.duplicated().sum())

# Export cleaned dataset
cleaned_df.to_csv(
    "practice-project/week-2/day-4/clean_data.csv",
    index=False
)

print("\nCleaned dataset exported successfully!")