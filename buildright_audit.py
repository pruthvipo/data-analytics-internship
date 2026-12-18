
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re

# 1. Load the original dataset
df = pd.read_csv("data/buildright_construction_synthetic_training.csv")

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

# 2. Normalise column names
original_columns = df.columns.tolist()

df.columns = [
    re.sub(
        r"_+",
        "_",
        re.sub(r"[^a-z0-9]+", "_", column.strip().lower())
    ).strip("_")
    for column in df.columns
]

column_changes = []

for old, new in zip(original_columns, df.columns):
    if old != new:
        column_changes.append(f"{old} -> {new}")

print("\nColumn names checked and standardised.")

if column_changes:
    print("Changes made:", column_changes)
else:
    print("No column name changes were required.")

# 3. Initial data audit
print("\nFirst 5 rows:")
print(df.head())

print("\nColumn Data Types:")
print(df.dtypes)

total_missing = int(df.isnull().sum().sum())
duplicates = int(df.duplicated().sum())

print("\nTotal Missing Values:", total_missing)
print("Duplicate Rows:", duplicates)

missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing Value Percentage:")
print(missing_percentage[missing_percentage > 0])

# 4. Identify outliers using IQR
numeric_columns = df.select_dtypes(include="number").columns
outlier_counts = {}

print("\nOutlier Report:")

for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = (
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    )

    outlier_counts[column] = int(outliers.sum())
    print(f"{column}: {outlier_counts[column]} outliers")

# 5. Clean the dataset
df_clean = df.copy()

# Fill missing numeric values using the median
columns_to_fill = [
    "design_maturity_pct",
    "material_price_risk_1_to_5",
    "procurement_lead_time_days",
    "labor_availability_pct"
]

for column in columns_to_fill:
    missing_count = int(df_clean[column].isnull().sum())

    if missing_count > 0:
        median_value = df_clean[column].median()

        df_clean[column] = df_clean[column].fillna(median_value)

        print(
            f"{column}: Filled {missing_count} missing values "
            f"using median {median_value:.2f}"
        )

# Convert date columns
date_columns = [
    "planned_start_date",
    "planned_finish_date",
    "actual_finish_date"
]

for column in date_columns:
    original_non_missing = int(df_clean[column].notna().sum())

    df_clean[column] = pd.to_datetime(
        df_clean[column],
        format="%d-%m-%Y",
        errors="coerce"
    )

    converted_non_missing = int(df_clean[column].notna().sum())

    print(f"{column}: Converted to datetime format.")

    if converted_non_missing != original_non_missing:
        raise ValueError(
            f"Date conversion issue in {column}. "
            "Some original values could not be converted."
        )

# Check numeric columns
for column in numeric_columns:
    if not pd.api.types.is_numeric_dtype(df_clean[column]):
        df_clean[column] = pd.to_numeric(
            df_clean[column],
            errors="raise"
        )

        print(f"{column}: Converted to numeric data type.")

# Remove duplicate rows if present
duplicate_count = int(df_clean.duplicated().sum())

df_clean = df_clean.drop_duplicates()

if duplicate_count > 0:
    print(f"\nRemoved {duplicate_count} duplicate rows.")
else:
    print("\nNo duplicate rows found.")

# 6. Validate and export cleaned data
missing_after = int(df_clean.isnull().sum().sum())
duplicates_after = int(df_clean.duplicated().sum())

print("\nFinal Cleaning Validation:")
print("Missing values:", missing_after)
print("Duplicate rows:", duplicates_after)
print("Cleaned dataset shape:", df_clean.shape)

if missing_after > 0:
    raise ValueError(
        "Missing values remain after cleaning. "
        "Review the cleaning steps before submission."
    )

df_clean.to_csv(
    "data/buildright_construction_cleaned.csv",
    index=False
)

print("\nCleaned dataset exported successfully!")

# 7. Correlation analysis
correlation = df_clean.corr(numeric_only=True)

print("\nCorrelation with Cost Overrun:")
print(
    correlation["cost_overrun_pct"].sort_values(
        ascending=False
    )
)

# 8. Create correlation heatmap
plt.figure(figsize=(28, 24))

sns.heatmap(
    correlation,
    cmap="coolwarm",
    center=0,
    annot=True,
    fmt=".2f",
    annot_kws={"size": 6},
    square=True,
    linewidths=0.3,
    cbar_kws={"shrink": 0.7}
)

plt.title(
    "BuildRight Construction - Correlation Heatmap",
    fontsize=18,
    pad=20
)

plt.xticks(rotation=45, ha="right", fontsize=8)
plt.yticks(rotation=0, fontsize=8)

plt.tight_layout()

plt.savefig(
    "correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nCorrelation heatmap saved successfully!")

# 9. Select five potential early-stage predictors
early_predictors = [
    "estimate_uncertainty_pct",
    "design_maturity_pct",
    "labor_availability_pct",
    "material_price_risk_1_to_5",
    "baseline_material_inflation_pct"
]

predictor_correlations = correlation.loc[
    early_predictors,
    "cost_overrun_pct"
].sort_values(key=abs, ascending=False)

print("\nTop 5 Potential Early Predictors:")
print(predictor_correlations)

# 10. Build regression model using NumPy
X = df[early_predictors].copy()
y = df["cost_overrun_pct"].copy()

np.random.seed(42)
indices = np.random.permutation(len(X))

split_index = int(len(X) * 0.8)

train_indices = indices[:split_index]
test_indices = indices[split_index:]

X_train = X.iloc[train_indices].copy()
X_test = X.iloc[test_indices].copy()

y_train = y.iloc[train_indices].to_numpy()
y_test = y.iloc[test_indices].to_numpy()

# Calculate medians using training data only
training_medians = X_train.median()

X_train = X_train.fillna(training_medians)
X_test = X_test.fillna(training_medians)

X_train = X_train.to_numpy()
X_test = X_test.to_numpy()

# Add intercept column
X_train = np.column_stack(
    (np.ones(len(X_train)), X_train)
)

X_test = np.column_stack(
    (np.ones(len(X_test)), X_test)
)

# Fit regression model
coefficients = np.linalg.lstsq(
    X_train,
    y_train,
    rcond=None
)[0]

# Predict test data
y_pred = X_test @ coefficients

# Calculate R-squared
ss_total = np.sum((y_test - np.mean(y_test)) ** 2)
ss_residual = np.sum((y_test - y_pred) ** 2)

r2 = 1 - (ss_residual / ss_total)

print("\nRegression Model Results:")
print("R-squared Score:", round(r2, 3))

print("\nAll analysis steps completed!")
