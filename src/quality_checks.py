"""
=========================================================
Enterprise Data Quality Monitoring System
Module : quality_checks.py

Purpose:
Contains all data quality validation functions.
Each function returns results only.
No printing is performed here.
=========================================================
"""

import pandas as pd


# ==========================================================
# DATASET OVERVIEW
# ==========================================================

def dataset_overview(df):
    """Return basic dataset information."""

    overview = {
        "Rows": len(df),
        "Columns": len(df.columns),
        "Column Names": list(df.columns),
        "Data Types": df.dtypes,
        "Missing Values": df.isnull().sum(),
        "Duplicate Rows": df.duplicated().sum(),
        "Memory Usage (MB)": round(df.memory_usage(deep=True).sum() / (1024**2), 2),
        "Statistics": df.describe(include="all"),
        "First Rows": df.head()
    }

    return overview


# ==========================================================
# MISSING VALUES
# ==========================================================

def missing_value_report(df):

    missing = df.isnull().sum()

    percentage = round((missing / len(df)) * 100, 2)

    report = pd.DataFrame({
        "Missing Values": missing,
        "Percentage (%)": percentage
    })

    return report


# ==========================================================
# DUPLICATES
# ==========================================================

def duplicate_report(df):

    duplicate_rows = df[df.duplicated()]

    return duplicate_rows


# ==========================================================
# DATE VALIDATION
# ==========================================================

def validate_dates(df):

    temp = pd.to_datetime(
        df["InvoiceDate"],
        errors="coerce"
    )

    invalid_rows = df[temp.isna()]

    return invalid_rows


# ==========================================================
# NEGATIVE UNIT PRICE
# ==========================================================

def negative_unit_price_report(df):

    rows = df[df["UnitPrice"] < 0]

    return rows


# ==========================================================
# NEGATIVE QUANTITY
# ==========================================================

def negative_quantity_report(df):

    rows = df[df["Quantity"] < 0]

    return rows


# ==========================================================
# QUANTITY OUTLIERS (IQR)
# ==========================================================

def quantity_outlier_report(df):

    q1 = df["Quantity"].quantile(0.25)

    q3 = df["Quantity"].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr

    upper = q3 + 1.5 * iqr

    rows = df[
        (df["Quantity"] < lower)
        |
        (df["Quantity"] > upper)
    ]

    return {
        "Lower Bound": lower,
        "Upper Bound": upper,
        "Rows": rows
    }


# ==========================================================
# UNIT PRICE OUTLIERS (IQR)
# ==========================================================

def unitprice_outlier_report(df):

    q1 = df["UnitPrice"].quantile(0.25)

    q3 = df["UnitPrice"].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr

    upper = q3 + 1.5 * iqr

    rows = df[
        (df["UnitPrice"] < lower)
        |
        (df["UnitPrice"] > upper)
    ]

    return {
        "Lower Bound": lower,
        "Upper Bound": upper,
        "Rows": rows
    }


# ==========================================================
# COLLECT ALL RESULTS
# ==========================================================

def run_quality_checks(df):
    """
    Runs every quality check and
    returns a single dictionary.
    """

    results = {}

    results["Overview"] = dataset_overview(df)

    results["Missing Values"] = missing_value_report(df)

    results["Duplicate Rows"] = duplicate_report(df)

    results["Invalid Date Rows"] = validate_dates(df)

    results["Negative Price Rows"] = negative_unit_price_report(df)

    results["Negative Quantity Rows"] = negative_quantity_report(df)

    results["Quantity Outliers"] = quantity_outlier_report(df)

    results["Price Outliers"] = unitprice_outlier_report(df)

    return results


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print("quality_checks.py loaded successfully.")