"""
=========================================================
Enterprise Data Quality Monitoring System
Module : suggestions.py

Purpose:
Generate business recommendations based on
data quality issues.
=========================================================
"""


def generate_suggestions(results):
    """
    Returns a list of business recommendations.
    """

    suggestions = []

    # Missing Values
    missing = results["Missing Values"]["Missing Values"].sum()

    if missing > 0:
        suggestions.append(
            f"Missing values detected ({missing}). "
            "Review data collection and consider data imputation."
        )

    # Duplicate Rows
    duplicates = len(results["Duplicate Rows"])

    if duplicates > 0:
        suggestions.append(
            f"{duplicates} duplicate rows found. "
            "Remove duplicates before analysis."
        )

    # Negative Prices
    negative_price = len(results["Negative Price Rows"])

    if negative_price > 0:
        suggestions.append(
            f"{negative_price} negative prices detected. "
            "Verify accounting adjustments."
        )

    # Negative Quantity
    negative_quantity = len(results["Negative Quantity Rows"])

    if negative_quantity > 0:
        suggestions.append(
            f"{negative_quantity} negative quantities detected. "
            "Likely returns or cancelled orders."
        )

    # Quantity Outliers
    quantity_outliers = len(results["Quantity Outliers"]["Rows"])

    if quantity_outliers > 0:
        suggestions.append(
            f"{quantity_outliers} quantity outliers detected. "
            "Review unusually large transactions."
        )

    # Unit Price Outliers
    price_outliers = len(results["Price Outliers"]["Rows"])

    if price_outliers > 0:
        suggestions.append(
            f"{price_outliers} price outliers detected. "
            "Investigate premium products or data entry errors."
        )

    return suggestions