
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the original dataset
df = pd.read_csv("data/buildright_construction_synthetic_training.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

# Check data types
print("\nColumn Data Types:")
print(df.dtypes)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

# Check duplicate records
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Calculate missing value percentages
missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing Value Percentage:")
print(missing_percentage[missing_percentage > 0])

# Identify outliers using IQR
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

# Create a separate copy for cleaning
df_clean = df.copy()

# Fill missing numeric values using median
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

# Convert date columns
date_columns = [
    "planned_start_date",
    "planned_finish_date",
    "actual_finish_date"
]

for column in date_columns:
    df_clean[column] = pd.to_datetime(
        df_clean[column],
        dayfirst=True
    )

# Validate cleaned dataset
print("\nFinal Cleaning Validation:")
print("Missing values:", df_clean.isnull().sum().sum())
print("Duplicate rows:", df_clean.duplicated().sum())
print("Cleaned dataset shape:", df_clean.shape)

# Export cleaned dataset
df_clean.to_csv(
    "data/buildright_construction_cleaned.csv",
    index=False
)

print("\nCleaned dataset exported successfully!")

# Perform correlation analysis
correlation = df_clean.corr(numeric_only=True)

print("\nCorrelation with Cost Overrun:")
print(
    correlation["cost_overrun_pct"].sort_values(
        ascending=False
    )
)

# Create correlation heatmap
plt.figure(figsize=(22, 18))

sns.heatmap(
    correlation,
    cmap="coolwarm",
    center=0,
    annot=True,
    fmt=".2f",
    annot_kws={"size": 6},
    square=True
)

plt.title(
    "BuildRight Construction - Correlation Heatmap",
    fontsize=16
)
plt.xticks(rotation=45, ha="right", fontsize=8)
plt.yticks(rotation=0, fontsize=8)

plt.tight_layout()
plt.savefig(
    "correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

print("\nCorrelation heatmap saved successfully!")

# Select five potential early-stage predictors
early_predictors = [
    "estimate_uncertainty_pct",
    "design_maturity_pct",
    "material_price_risk_1_to_5",
    "baseline_material_inflation_pct",
    "labor_availability_pct"
]

print("\nTop 5 Potential Early Predictors:")
print(
    correlation.loc[
        early_predictors,
        "cost_overrun_pct"
    ].sort_values(key=abs, ascending=False)
)

# Build a multiple linear regression model using NumPy
X = df_clean[early_predictors].to_numpy()
y = df_clean["cost_overrun_pct"].to_numpy()

# Add intercept column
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

# Fit regression model
coefficients = np.linalg.lstsq(
    X_train,
    y_train,
    rcond=None
)[0]

# Generate predictions
y_pred = X_test @ coefficients

# Calculate R-squared
ss_total = np.sum((y_test - np.mean(y_test)) ** 2)
ss_residual = np.sum((y_test - y_pred) ** 2)

r2 = 1 - (ss_residual / ss_total)

print("\nRegression Model Results:")
print("R-squared Score:", round(r2, 3))
