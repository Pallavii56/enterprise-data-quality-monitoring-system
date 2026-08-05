"""
=========================================================
Enterprise Data Quality Monitoring System
Module : report_generator.py

Purpose:
Displays the complete Enterprise Data Quality Report.
=========================================================
"""


def display_console_report(results):

    print("\n" + "=" * 70)
    print("ENTERPRISE DATA QUALITY REPORT")
    print("=" * 70)

    # ==========================================================
    # DATASET OVERVIEW
    # ==========================================================

    overview = results["Overview"]

    print("\nDATASET OVERVIEW")
    print("-" * 70)

    print(f"Rows              : {overview['Rows']}")
    print(f"Columns           : {overview['Columns']}")

    print("\nColumn Names")
    print(overview["Column Names"])

    print("\nData Types")
    print(overview["Data Types"])

    print("\nMissing Values")
    print(overview["Missing Values"])

    print(f"\nDuplicate Rows : {overview['Duplicate Rows']}")

    print(f"\nMemory Usage : {overview['Memory Usage (MB)']} MB")

    print("\nStatistical Summary")
    print(overview["Statistics"])

    print("\nFirst Five Rows")
    print(overview["First Rows"])

    # ==========================================================
    # SCORE CARD
    # ==========================================================

    score = results["Score Card"]

    print("\n" + "=" * 70)
    print("DATA QUALITY SCORE")
    print("=" * 70)

    print(f"Completeness      : {score['Completeness']}%")
    print(f"Uniqueness        : {score['Uniqueness']}%")
    print(f"Validity          : {score['Validity']}%")
    print(f"Outlier Score     : {score['Outlier Score']}%")

    print("-" * 70)

    print(f"Overall Score     : {score['Overall Score']}%")
    print(f"Grade             : {score['Grade']}")

    # ==========================================================
    # MISSING VALUES
    # ==========================================================

    print("\nMISSING VALUE REPORT")
    print("-" * 70)

    print(results["Missing Values"])

    # ==========================================================
    # DUPLICATES
    # ==========================================================

    duplicate_rows = results["Duplicate Rows"]

    print("\nDUPLICATE ROW REPORT")
    print("-" * 70)

    print(f"Total Duplicate Rows : {len(duplicate_rows)}")

    if not duplicate_rows.empty:
        print("\nSample Duplicate Rows\n")
        print(duplicate_rows.head(10))

    # ==========================================================
    # INVALID DATES
    # ==========================================================

    invalid_rows = results["Invalid Date Rows"]

    print("\nDATE VALIDATION REPORT")
    print("-" * 70)

    print(f"Invalid Dates : {len(invalid_rows)}")

    if invalid_rows.empty:
        print("All dates are valid.")
    else:
        print("\nSample Invalid Dates\n")
        print(invalid_rows.head(10))

    # ==========================================================
    # NEGATIVE UNIT PRICE
    # ==========================================================

    negative_price = results["Negative Price Rows"]

    print("\nNEGATIVE UNIT PRICE REPORT")
    print("-" * 70)

    print(f"Negative Unit Prices : {len(negative_price)}")

    if not negative_price.empty:
        print("\nSample Records\n")
        print(negative_price.head(10))

    # ==========================================================
    # NEGATIVE QUANTITY
    # ==========================================================

    negative_quantity = results["Negative Quantity Rows"]

    print("\nNEGATIVE QUANTITY REPORT")
    print("-" * 70)

    print(f"Negative Quantities : {len(negative_quantity)}")

    if not negative_quantity.empty:

        print("\nBusiness Interpretation:")
        print("Negative quantities generally indicate returned or cancelled orders.")

        print("\nSample Records\n")
        print(negative_quantity.head(10))

    # ==========================================================
    # QUANTITY OUTLIERS
    # ==========================================================

    quantity = results["Quantity Outliers"]

    print("\nQUANTITY OUTLIER REPORT")
    print("-" * 70)

    print(f"Lower Bound : {quantity['Lower Bound']:.2f}")
    print(f"Upper Bound : {quantity['Upper Bound']:.2f}")

    print(f"Total Outliers : {len(quantity['Rows'])}")

    if not quantity["Rows"].empty:

        print("\nSample Quantity Outliers\n")
        print(quantity["Rows"].head(10))

    # ==========================================================
    # UNIT PRICE OUTLIERS
    # ==========================================================

    price = results["Price Outliers"]

    print("\nUNIT PRICE OUTLIER REPORT")
    print("-" * 70)

    print(f"Lower Bound : {price['Lower Bound']:.2f}")
    print(f"Upper Bound : {price['Upper Bound']:.2f}")

    print(f"Total Outliers : {len(price['Rows'])}")

    if not price["Rows"].empty:

        print("\nSample Unit Price Outliers\n")
        print(price["Rows"].head(10))

    # ==========================================================
    # SUMMARY
    # ==========================================================

    print("\n" + "=" * 70)
    print("REPORT SUMMARY")
    print("=" * 70)

    print(f"Missing Values          : {score['Missing Count']}")
    print(f"Duplicate Rows          : {score['Duplicate Count']}")
    print(f"Invalid Dates           : {score['Invalid Dates']}")
    print(f"Negative Prices         : {score['Negative Prices']}")
    print(f"Negative Quantities     : {score['Negative Quantities']}")
    print(f"Quantity Outliers       : {score['Quantity Outliers']}")
    print(f"Unit Price Outliers     : {score['Price Outliers']}")

    print("\n" + "=" * 70)
    print("ENTERPRISE REPORT GENERATED SUCCESSFULLY")
    print("=" * 70)