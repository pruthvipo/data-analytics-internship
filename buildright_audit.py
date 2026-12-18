import pandas as pd

# Load the BuildRight dataset
df = pd.read_csv("data/buildright_construction_synthetic_training.csv")

# Display basic dataset information
print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

# Check column data types
print("\nColumn Data Types:")
print(df.dtypes)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check total missing values
print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Calculate missing value percentages
print("\nMissing Value Percentage:")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage[missing_percentage > 0])

# Check outliers using the IQR method

print("\nOutlier Report:")

numeric_columns = df.select_dtypes(include="number").columns

for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"{column}: {len(outliers)} outliers")

    # Create a copy for cleaning
df_clean = df.copy()

print("\nOriginal dataset shape:", df.shape)
print("Cleaning copy created successfully!")

# Fill missing values using median
columns_to_fill = [
    "design_maturity_pct",
    "material_price_risk_1_to_5",
    "procurement_lead_time_days",
    "labor_availability_pct"
]

for column in columns_to_fill:
    df_clean[column] = df_clean[column].fillna(
        df_clean[column].median()
    )

print("\nMissing values after cleaning:")
print(df_clean.isnull().sum().sum())

# Convert date columns
date_columns = [
    "planned_start_date",
    "planned_finish_date",
    "actual_finish_date"
]

for column in date_columns:
    df_clean[column] = pd.to_datetime(df_clean[column], dayfirst=True)
print("\nUpdated Date Data Types:")
print(df_clean[date_columns].dtypes)

# Final cleaning validation
print("\nFinal Cleaning Validation:")
print("Missing values:", df_clean.isnull().sum().sum())
print("Duplicate rows:", df_clean.duplicated().sum())
print("Cleaned dataset shape:", df_clean.shape)
# Export cleaned dataset
df_clean.to_csv(
    "data/buildright_construction_cleaned.csv",
    index=False
)

print("Cleaned dataset exported successfully!")
# Correlation analysis
correlation = df_clean.corr(numeric_only=True)

print("\nCorrelation with Cost Overrun:")
print(
    correlation["cost_overrun_pct"]
    .sort_values(ascending=False)
)

# Create correlation heatmap
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(20, 16))

sns.heatmap(
    correlation,
    cmap="coolwarm",
    center=0,
    annot=False
)

plt.title("BuildRight Construction - Correlation Heatmap")
plt.xticks(rotation=45, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()

plt.savefig("correlation_heatmap.png", dpi=300)
plt.show()

print("\nCorrelation heatmap saved successfully!")

# Top 5 potential early predictors
early_predictors = [
    "estimate_uncertainty_pct",
    "design_maturity_pct",
    "material_price_risk_1_to_5",
    "baseline_material_inflation_pct",
    "labor_availability_pct"
]

print("\nTop 5 Potential Early Predictors:")
print(
    correlation.loc[early_predictors, "cost_overrun_pct"]
    .sort_values(key=abs, ascending=False)
)

# Top 5 potential early predictors
early_predictors = [
    "estimate_uncertainty_pct",
    "design_maturity_pct",
    "material_price_risk_1_to_5",
    "baseline_material_inflation_pct",
    "labor_availability_pct"
]

print("\nTop 5 Potential Early Predictors:")
print(
    correlation.loc[early_predictors, "cost_overrun_pct"]
    .sort_values(key=abs, ascending=False)
)

# Linear Regression using NumPy

import numpy as np

# Select input features
X = df_clean[early_predictors].to_numpy()

# Select target variable
y = df_clean["cost_overrun_pct"].to_numpy()

# Add a column of ones for the intercept
X = np.column_stack((np.ones(len(X)), X))

# Split data into training and testing sets
np.random.seed(42)
indices = np.random.permutation(len(X))

split_index = int(len(X) * 0.8)

train_indices = indices[:split_index]
test_indices = indices[split_index:]

X_train = X[train_indices]
X_test = X[test_indices]

y_train = y[train_indices]
y_test = y[test_indices]

# Train the regression model using least squares
coefficients = np.linalg.lstsq(X_train, y_train, rcond=None)[0]

# Make predictions
y_pred = X_test @ coefficients

# Calculate R-squared
ss_total = np.sum((y_test - np.mean(y_test)) ** 2)
ss_residual = np.sum((y_test - y_pred) ** 2)

r2 = 1 - (ss_residual / ss_total)

print("\nRegression Model Results:")
print("R-squared Score:", round(r2, 3))