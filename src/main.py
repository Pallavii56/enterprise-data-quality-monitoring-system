"""
=========================================================
Enterprise Data Quality Monitoring System
Module : main.py

Purpose:
Main entry point for the Enterprise Data
Quality Monitoring System.
=========================================================
"""

from load_data import load_dataset
from quality_checks import run_quality_checks
from scoring import calculate_quality_score
from report_generator import display_console_report
from ai_explainer import generate_ai_insights, display_ai_insights
from suggestions import generate_suggestions
from excel_report import create_excel_report


def main():

    print("=" * 70)
    print("ENTERPRISE DATA QUALITY MONITORING SYSTEM")
    print("=" * 70)

    # =====================================================
    # Load Dataset
    # =====================================================

    df = load_dataset("data/online_retail.csv")

    if df is None:
        print("Dataset could not be loaded.")
        return

    # =====================================================
    # Run Quality Checks
    # =====================================================

    results = run_quality_checks(df)

    # =====================================================
    # Calculate Data Quality Score
    # =====================================================

    score_card = calculate_quality_score(
        results,
        len(df)
    )

    results["Score Card"] = score_card

    # =====================================================
    # Console Report
    # =====================================================

    display_console_report(results)

    # =====================================================
    # AI Insights
    # =====================================================

    insights = generate_ai_insights(
        results,
        score_card
    )

    display_ai_insights(insights)

    results["AI Insights"] = insights

    # =====================================================
    # Business Recommendations
    # =====================================================

    recommendations = generate_suggestions(results)

    print("\n" + "=" * 70)
    print("BUSINESS RECOMMENDATIONS")
    print("=" * 70)

    for i, recommendation in enumerate(recommendations, start=1):
        print(f"{i}. {recommendation}")

    print("=" * 70)

    results["Recommendations"] = recommendations

    # =====================================================
    # Excel Dashboard
    # =====================================================

    create_excel_report(
        df,
        results
    )

    # =====================================================
    # Finished
    # =====================================================

    print("\n" + "=" * 70)
    print("PROJECT EXECUTED SUCCESSFULLY")
    print("=" * 70)


if __name__ == "__main__":
    main()