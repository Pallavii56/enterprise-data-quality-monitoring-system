"""
=========================================================
Enterprise Data Quality Monitoring System
Module : ai_explainer.py

Purpose:
Generate business-friendly explanations and
recommendations for detected data quality issues.
=========================================================
"""


def generate_ai_insights(results, score_card):

    insights = []

    # =====================================================
    # Overall Quality
    # =====================================================

    overall = score_card["Overall Score"]

    if overall >= 95:
        insights.append(
            "Overall data quality is excellent. The dataset is suitable for reporting and analytics."
        )

    elif overall >= 85:
        insights.append(
            "Overall data quality is good. Minor cleaning is recommended before analysis."
        )

    elif overall >= 70:
        insights.append(
            "Data quality is acceptable, but several issues should be corrected before business reporting."
        )

    else:
        insights.append(
            "Data quality is poor. Extensive cleaning is required before using this dataset."
        )

    # =====================================================
    # Missing Values
    # =====================================================

    missing = results["Missing Values"]

    for column, row in missing.iterrows():

        if row["Percentage (%)"] > 20:

            insights.append(
                f"{column} contains {row['Percentage (%)']}% missing values. "
                "Investigate the data collection process or consider imputation."
            )

    # =====================================================
    # Duplicate Records
    # =====================================================

    duplicate_count = len(results["Duplicate Rows"])

    if duplicate_count > 0:

        insights.append(
            f"{duplicate_count} duplicate rows detected. "
            "Duplicates can distort KPIs and should be removed."
        )

    # =====================================================
    # Invalid Dates
    # =====================================================

    invalid_dates = len(results["Invalid Date Rows"])

    if invalid_dates > 0:

        insights.append(
            f"{invalid_dates} invalid dates found. "
            "These records may break time-series reporting."
        )

    # =====================================================
    # Negative Unit Price
    # =====================================================

    negative_price = len(results["Negative Price Rows"])

    if negative_price > 0:

        insights.append(
            f"{negative_price} negative UnitPrice values detected. "
            "Verify whether they represent accounting adjustments."
        )

    # =====================================================
    # Negative Quantity
    # =====================================================

    negative_qty = len(results["Negative Quantity Rows"])

    if negative_qty > 0:

        insights.append(
            f"{negative_qty} negative Quantity values detected. "
            "These usually represent returned or cancelled orders."
        )

    # =====================================================
    # Quantity Outliers
    # =====================================================

    qty_outliers = len(results["Quantity Outliers"]["Rows"])

    if qty_outliers > 0:

        insights.append(
            f"{qty_outliers} quantity outliers detected. "
            "Review unusually large transactions before forecasting."
        )

    # =====================================================
    # Price Outliers
    # =====================================================

    price_outliers = len(results["Price Outliers"]["Rows"])

    if price_outliers > 0:

        insights.append(
            f"{price_outliers} unit price outliers detected. "
            "These may represent premium products, bulk purchases, or data entry errors."
        )

    return insights


# =========================================================
# Console Display
# =========================================================

def display_ai_insights(insights):

    print("\n" + "=" * 70)
    print("AI BUSINESS INSIGHTS")
    print("=" * 70)

    for i, insight in enumerate(insights, start=1):

        print(f"{i}. {insight}")

    print("=" * 70)