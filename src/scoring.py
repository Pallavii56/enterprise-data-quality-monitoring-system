"""
=========================================================
Enterprise Data Quality Monitoring System
Module : scoring.py

Purpose:
Calculates Data Quality Score based on the
results returned from quality_checks.py
=========================================================
"""


def calculate_quality_score(results, total_rows):
    """
    Calculate Enterprise Data Quality Score.

    Parameters
    ----------
    results : dict
        Dictionary returned from run_quality_checks()

    total_rows : int
        Total number of rows in dataset.

    Returns
    -------
    dict
        Data Quality Score Card
    """

    # =====================================================
    # Extract Counts
    # =====================================================

    missing_count = results["Missing Values"]["Missing Values"].sum()

    duplicate_count = len(results["Duplicate Rows"])

    invalid_date_count = len(results["Invalid Date Rows"])

    negative_price_count = len(results["Negative Price Rows"])

    negative_quantity_count = len(results["Negative Quantity Rows"])

    quantity_outlier_count = len(results["Quantity Outliers"]["Rows"])

    price_outlier_count = len(results["Price Outliers"]["Rows"])

    # =====================================================
    # Individual Scores
    # =====================================================

    completeness = max(
        0,
        100 - ((missing_count / total_rows) * 100)
    )

    uniqueness = max(
        0,
        100 - ((duplicate_count / total_rows) * 100)
    )

    validity = max(
        0,
        100
        - (
            (
                invalid_date_count
                + negative_price_count
                + negative_quantity_count
            )
            / total_rows
        )
        * 100
    )

    outlier_score = max(
        0,
        100
        - (
            (
                quantity_outlier_count
                + price_outlier_count
            )
            / total_rows
        )
        * 100
    )

    # =====================================================
    # Overall Score
    # =====================================================

    overall_score = round(

        (
            completeness
            + uniqueness
            + validity
            + outlier_score
        )
        / 4,

        2,
    )

    # =====================================================
    # Grade
    # =====================================================

    if overall_score >= 95:
        grade = "A+ (Excellent)"

    elif overall_score >= 90:
        grade = "A"

    elif overall_score >= 80:
        grade = "B"

    elif overall_score >= 70:
        grade = "C"

    else:
        grade = "D"

    # =====================================================
    # Return Score Card
    # =====================================================

    score_card = {

        "Completeness": round(completeness, 2),

        "Uniqueness": round(uniqueness, 2),

        "Validity": round(validity, 2),

        "Outlier Score": round(outlier_score, 2),

        "Overall Score": overall_score,

        "Grade": grade,

        "Missing Count": missing_count,

        "Duplicate Count": duplicate_count,

        "Invalid Dates": invalid_date_count,

        "Negative Prices": negative_price_count,

        "Negative Quantities": negative_quantity_count,

        "Quantity Outliers": quantity_outlier_count,

        "Price Outliers": price_outlier_count

    }

    return score_card


# ==========================================================
# Test Module
# ==========================================================

if __name__ == "__main__":

    print("scoring.py loaded successfully.")