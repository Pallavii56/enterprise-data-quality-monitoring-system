"""
=========================================================
Enterprise Data Quality Monitoring System
Module : excel_report.py

Purpose:
Generate an Enterprise Excel Dashboard
using XlsxWriter.
=========================================================
"""

import os
from datetime import datetime
import xlsxwriter


def create_excel_report(df, results):

    # ======================================================
    # OUTPUT FOLDER
    # ======================================================

    current_directory = os.path.dirname(os.path.abspath(__file__))

    reports_folder = os.path.join(
        current_directory,
        "..",
        "reports"
    )

    os.makedirs(reports_folder, exist_ok=True)

    output_file = os.path.join(
        reports_folder,
        "Enterprise_Data_Quality_Report.xlsx"
    )

    # ======================================================
    # CREATE WORKBOOK
    # ======================================================

    workbook = xlsxwriter.Workbook(output_file)

    dashboard = workbook.add_worksheet("Dashboard")

    # ======================================================
    # FORMATS
    # ======================================================

    title_format = workbook.add_format({

        "bold": True,
        "font_size": 18,
        "align": "center",
        "valign": "vcenter",
        "bg_color": "#1F4E78",
        "font_color": "white"

    })

    header_format = workbook.add_format({

        "bold": True,
        "bg_color": "#D9EAD3",
        "border": 1,
        "align": "center"

    })

    cell_format = workbook.add_format({

        "border": 1,
        "align": "center"

    })

    good_format = workbook.add_format({

        "bold": True,
        "bg_color": "#C6EFCE",
        "font_color": "#006100",
        "border": 1,
        "align": "center"

    })

    warning_format = workbook.add_format({

        "bold": True,
        "bg_color": "#FFEB9C",
        "font_color": "#9C6500",
        "border": 1,
        "align": "center"

    })

    bad_format = workbook.add_format({

        "bold": True,
        "bg_color": "#FFC7CE",
        "font_color": "#9C0006",
        "border": 1,
        "align": "center"

    })

    # ======================================================
    # DASHBOARD TITLE
    # ======================================================

    dashboard.merge_range(
        "A1:D2",
        "ENTERPRISE DATA QUALITY DASHBOARD",
        title_format
    )

    dashboard.write("A3", "Generated On")

    dashboard.write(
        "B3",
        datetime.now().strftime("%d-%m-%Y %H:%M")
    )

    # ======================================================
    # KPI HEADER
    # ======================================================

    dashboard.write("A5", "Metric", header_format)

    dashboard.write("B5", "Value", header_format)

    # ======================================================
    # DATASET KPIs
    # ======================================================

    dashboard.write("A6", "Rows")
    dashboard.write("B6", len(df), cell_format)

    dashboard.write("A7", "Columns")
    dashboard.write("B7", len(df.columns), cell_format)

    dashboard.write("A8", "Missing Values")
    dashboard.write(
        "B8",
        results["Missing Values"]["Missing Values"].sum(),
        warning_format
    )

    dashboard.write("A9", "Duplicate Rows")
    dashboard.write(
        "B9",
        len(results["Duplicate Rows"]),
        warning_format
    )

    dashboard.write("A10", "Negative Prices")
    dashboard.write(
        "B10",
        len(results["Negative Price Rows"]),
        bad_format
    )

    dashboard.write("A11", "Negative Quantities")
    dashboard.write(
        "B11",
        len(results["Negative Quantity Rows"]),
        bad_format
    )

    dashboard.write("A12", "Quantity Outliers")
    dashboard.write(
        "B12",
        len(results["Quantity Outliers"]["Rows"]),
        warning_format
    )

    dashboard.write("A13", "Price Outliers")
    dashboard.write(
        "B13",
        len(results["Price Outliers"]["Rows"]),
        warning_format
    )

    # ======================================================
    # SCORE CARD
    # ======================================================

    score = results["Score Card"]

    dashboard.write(
        "A15",
        "Overall Data Quality Score",
        header_format
    )

    dashboard.write(
        "B15",
        score["Overall Score"],
        good_format
    )

    dashboard.write(
        "A16",
        "Grade",
        header_format
    )

    dashboard.write(
        "B16",
        score["Grade"],
        good_format
    )

    dashboard.write(
        "A17",
        "Completeness",
        header_format
    )

    dashboard.write(
        "B17",
        score["Completeness"],
        cell_format
    )

    dashboard.write(
        "A18",
        "Uniqueness",
        header_format
    )

    dashboard.write(
        "B18",
        score["Uniqueness"],
        cell_format
    )

    dashboard.write(
        "A19",
        "Validity",
        header_format
    )

    dashboard.write(
        "B19",
        score["Validity"],
        cell_format
    )

    dashboard.write(
        "A20",
        "Outlier Score",
        header_format
    )

    dashboard.write(
        "B20",
        score["Outlier Score"],
        cell_format
    )

        # ======================================================
    # AI EXECUTIVE SUMMARY
    # ======================================================

    ai_sheet = workbook.add_worksheet("AI Summary")

    ai_sheet.set_column("A:A", 120)

    ai_sheet.merge_range(
        "A1:D2",
        "AI BUSINESS INSIGHTS",
        title_format
    )

    ai_sheet.write(
        "A4",
        "Generated Insights",
        header_format
    )

    score = results["Score Card"]

    insights = []

    # Overall Quality

    if score["Overall Score"] >= 95:

        insights.append(
            "Overall data quality is excellent. The dataset is highly reliable for analytics and business reporting."
        )

    elif score["Overall Score"] >= 85:

        insights.append(
            "Overall data quality is good. Minor cleaning is recommended before analysis."
        )

    else:

        insights.append(
            "Overall data quality requires significant improvement before business reporting."
        )

    # Missing Values

    missing = results["Missing Values"]["Missing Values"].sum()

    if missing > 0:

        insights.append(
            f"The dataset contains {missing:,} missing values. Missing records may impact reporting accuracy."
        )

    # Duplicates

    duplicates = len(results["Duplicate Rows"])

    if duplicates > 0:

        insights.append(
            f"{duplicates:,} duplicate rows were detected. Duplicate records should be removed before KPI calculations."
        )

    # Negative Prices

    negative_price = len(results["Negative Price Rows"])

    if negative_price > 0:

        insights.append(
            f"{negative_price:,} negative unit prices were found. These likely represent accounting adjustments."
        )

    # Negative Quantities

    negative_qty = len(results["Negative Quantity Rows"])

    if negative_qty > 0:

        insights.append(
            f"{negative_qty:,} negative quantities were found. These typically represent returned or cancelled orders."
        )

    # Quantity Outliers

    qty_outliers = len(results["Quantity Outliers"]["Rows"])

    if qty_outliers > 0:

        insights.append(
            f"{qty_outliers:,} quantity outliers were detected. Review unusually large transactions before forecasting."
        )

    # Price Outliers

    price_outliers = len(results["Price Outliers"]["Rows"])

    if price_outliers > 0:

        insights.append(
            f"{price_outliers:,} unit price outliers were identified. Verify premium products and possible data-entry errors."
        )

    # Final Recommendation

    insights.append(
        "Recommendation: Perform data cleaning before dashboard creation, forecasting, machine learning, or executive reporting."
    )

    row = 5

    for i, insight in enumerate(insights, start=1):

        ai_sheet.write(

            row,

            0,

            f"{i}. {insight}"

        )

        row += 2

            # ======================================================
    # DATA DICTIONARY
    # ======================================================

    dictionary = workbook.add_worksheet("Data Dictionary")
    dictionary.set_zoom(110)
    dictionary.set_landscape()
    dictionary.hide_gridlines(2)
    dictionary.set_column("A:A", 25)
    dictionary.set_column("B:B", 18)
    dictionary.set_column("C:C", 65)

    dictionary.merge_range(
        "A1:C2",
        "DATA DICTIONARY",
        title_format
    )

    dictionary.write("A4", "Column Name", header_format)
    dictionary.write("B4", "Data Type", header_format)
    dictionary.write("C4", "Description", header_format)

    descriptions = {

        "InvoiceNo": "Unique invoice number for each transaction.",

        "StockCode": "Unique identifier for each product.",

        "Description": "Product description.",

        "Quantity": "Number of units purchased or returned.",

        "InvoiceDate": "Transaction date and time.",

        "UnitPrice": "Price per unit of the product.",

        "CustomerID": "Unique customer identifier.",

        "Country": "Country where the customer is located."

    }

    row = 4

    for column in df.columns:

        dictionary.write(
            row,
            0,
            column,
            cell_format
        )

        dictionary.write(
            row,
            1,
            str(df[column].dtype),
            cell_format
        )

        dictionary.write(
            row,
            2,
            descriptions.get(
                column,
                "No description available."
            ),
            cell_format
        )

        row += 1

            # ======================================================
    # PROFESSIONAL FORMATTING
    # ======================================================

    dashboard.freeze_panes(5, 0)
    dashboard.set_zoom(120)
    dashboard.set_landscape()
    dashboard.fit_to_pages(1, 1)
    dashboard.hide_gridlines(2) 

    # Landscape printing
    dashboard.set_landscape()
    dashboard.fit_to_pages(1, 1)

    # Gridlines

    dashboard.hide_gridlines(2)

    # Footer
    footer_text = (
        "&LEnterprise Data Quality Monitoring System"
        "&CGenerated Automatically"
        "&RPage &P of &N"
    )

    dashboard.set_footer(footer_text)
    ai_sheet.set_footer(footer_text)
    
    dictionary.set_footer(footer_text)

    # Header
    dashboard.set_header("&CEnterprise Data Quality Report")
    ai_sheet.set_header("&CAI Executive Summary")
    dictionary.set_header("&CData Dictionary")

    # ======================================================
    # CHART DATA SHEET
    # ======================================================

    chart_sheet = workbook.add_worksheet("ChartData")

    chart_sheet.write("A1", "Metric")
    chart_sheet.write("B1", "Count")

    chart_data = [

        (
            "Missing Values",
            results["Missing Values"]["Missing Values"].sum()
        ),

        (
            "Duplicate Rows",
            len(results["Duplicate Rows"])
        ),

        (
            "Negative Prices",
            len(results["Negative Price Rows"])
        ),

        (
            "Negative Quantities",
            len(results["Negative Quantity Rows"])
        ),

        (
            "Quantity Outliers",
            len(results["Quantity Outliers"]["Rows"])
        ),

        (
            "Price Outliers",
            len(results["Price Outliers"]["Rows"])
        )

    ]

    row = 1

    for metric, value in chart_data:

        chart_sheet.write(row, 0, metric)

        chart_sheet.write(row, 1, value)

        row += 1

    # ======================================================
    # COLUMN CHART
    # ======================================================

    column_chart = workbook.add_chart({

        "type": "column"

    })

    column_chart.add_series({

        "name": "Quality Issues",

        "categories": "=ChartData!$A$2:$A$7",

        "values": "=ChartData!$B$2:$B$7"

    })

    column_chart.set_title({

        "name": "Enterprise Data Quality Issues"

    })

    column_chart.set_x_axis({

        "name": "Issue Type"

    })

    column_chart.set_y_axis({

        "name": "Count"

    })

    column_chart.set_style(11)

    dashboard.insert_chart(

        "D5",

        column_chart,

        {

            "x_scale": 1.5,

            "y_scale": 1.5

        }

    )

    # ======================================================
    # PIE CHART
    # ======================================================

    pie_chart = workbook.add_chart({

        "type": "pie"

    })

    pie_chart.add_series({

        "name": "Issue Distribution",

        "categories": "=ChartData!$A$2:$A$7",

        "values": "=ChartData!$B$2:$B$7",

        "data_labels": {

            "percentage": True

        }

    })

    pie_chart.set_title({

        "name": "Issue Distribution"

    })

    pie_chart.set_style(10)

    dashboard.insert_chart(

        "D22",

        pie_chart,

        {

            "x_scale": 1.3,

            "y_scale": 1.3

        }

    )

    # ======================================================
    # COLUMN WIDTHS
    # ======================================================

    dashboard.set_column("A:A", 35)

    dashboard.set_column("B:B", 22)

    dashboard.set_column("D:J", 16)

    # ======================================================
    # HIDE CHART DATA SHEET
    # ======================================================

    chart_sheet.hide()

    # ======================================================
    # DETAILED QUALITY REPORT
    # ======================================================

    details = workbook.add_worksheet("Quality Report")
    details.set_zoom(110)
    details.set_landscape()
    details.hide_gridlines(2)
    details.set_header("&CQuality Report")
    details.set_footer(footer_text)
    details.set_column("A:A", 35)
    details.set_column("B:B", 20)

    details.write("A1", "Quality Metric", header_format)
    details.write("B1", "Count", header_format)

    detail_rows = [

        (
            "Missing Values",
            results["Missing Values"]["Missing Values"].sum()
        ),

        (
            "Duplicate Rows",
            len(results["Duplicate Rows"])
        ),

        (
            "Invalid Dates",
            len(results["Invalid Date Rows"])
        ),

        (
            "Negative Prices",
            len(results["Negative Price Rows"])
        ),

        (
            "Negative Quantities",
            len(results["Negative Quantity Rows"])
        ),

        (
            "Quantity Outliers",
            len(results["Quantity Outliers"]["Rows"])
        ),

        (
            "Price Outliers",
            len(results["Price Outliers"]["Rows"])
        )

    ]

    row = 1

    for metric, value in detail_rows:

        details.write(row, 0, metric, cell_format)

        if value == 0:

            details.write(row, 1, value, good_format)

        elif value < 100:

            details.write(row, 1, value, warning_format)

        else:

            details.write(row, 1, value, bad_format)

        row += 1

    # ======================================================
    # CLOSE WORKBOOK
    # ======================================================

    workbook.close()

    print("\n" + "=" * 70)

    print("EXCEL REPORT CREATED SUCCESSFULLY")

    print("=" * 70)

    print(output_file)

    return output_file


# ======================================================
# TEST
# ======================================================

if __name__ == "__main__":

    print("excel_report.py loaded successfully.")