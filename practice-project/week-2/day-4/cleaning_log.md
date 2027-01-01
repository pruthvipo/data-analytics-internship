Data Cleaning Log – Week 2 Day 4

Dataset Information

Dataset: Sales Dataset
Original Rows: 12
Original Columns: 7

Data Quality Issues Found

1. One missing value was found in the `discount` column.
2. No duplicate rows were found.
3. The `sale_date` column required datetime conversion.
4. Column names were standardised to lowercase.

Cleaning Actions Performed

1. Removed duplicate rows using `drop_duplicates()`.
2. Filled missing numeric values using median imputation.
3. Converted `sale_date` into datetime format.
4. Normalised column names by removing extra spaces and converting them to lowercase.

Before and After Comparison

Check Before After

Rows 12 12
Columns 7 7
Missing values 1 0
Duplicate rows 0 0

Conclusion

The dataset was successfully cleaned using Pandas. The missing discount value was filled using the median, and the date column was converted to datetime. The cleaned dataset was exported as `clean_data.csv` for further analysis.
