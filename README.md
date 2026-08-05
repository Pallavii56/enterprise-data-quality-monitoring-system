# 📊 Enterprise Data Quality Monitoring System

A Python-based Enterprise Data Quality Monitoring System that automatically analyzes datasets, detects data quality issues, calculates a comprehensive Data Quality Score, generates AI-inspired business insights, and creates a professional Excel dashboard for business reporting.

This project demonstrates real-world data quality monitoring techniques commonly used by Data Analysts, Business Analysts, Data Engineers, and BI teams before performing reporting, dashboarding, or machine learning.

---

## 🚀 Features

- ✅ Automatic CSV data loading
- ✅ Missing value detection
- ✅ Duplicate record identification
- ✅ Invalid date validation
- ✅ Negative quantity detection
- ✅ Negative price detection
- ✅ Quantity outlier detection (IQR)
- ✅ Price outlier detection (IQR)
- ✅ Enterprise Data Quality Score
- ✅ Data Quality Grade (A+ to D)
- ✅ AI-inspired business insights
- ✅ Automated business recommendations
- ✅ Professional Excel dashboard generation
- ✅ Executive KPI Summary
- ✅ Charts and visualizations
- ✅ Modular and scalable Python architecture

---

# 📂 Project Structure

```
Enterprise Data Quality Monitoring System
│
├── data
│   └── online_retail.csv
│
├── reports
│   └── Enterprise_Data_Quality_Report.xlsx
│
├── screenshots
│
├── src
│   ├── main.py
│   ├── load_data.py
│   ├── quality_checks.py
│   ├── scoring.py
│   ├── ai_explainer.py
│   ├── suggestions.py
│   ├── report_generator.py
│   └── excel_report.py
│
├── requirements.txt
└── README.md
```

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- XlsxWriter
- OpenPyXL
- Statistics
- Data Validation
- Business Reporting

---

# 📈 Data Quality Checks

The system automatically performs:

### Data Completeness

- Missing values
- Missing percentage by column

### Data Uniqueness

- Duplicate records

### Data Validity

- Invalid dates
- Negative prices
- Negative quantities

### Data Consistency

- Quantity outliers
- Unit price outliers

---

# 📊 Data Quality Score

The project calculates an Enterprise Data Quality Score based on four dimensions:

| Metric | Description |
|----------|------------|
| Completeness | Missing values |
| Uniqueness | Duplicate records |
| Validity | Invalid values |
| Outlier Score | Quantity & Price anomalies |

Overall Score

```
0 – 69     D
70 – 79    C
80 – 89    B
90 – 94    A
95 –100    A+
```

---

# 🧠 AI Business Insights

The system automatically generates business-friendly insights such as:

- Dataset quality assessment
- Missing data impact
- Duplicate record impact
- Business interpretation of negative quantities
- Outlier explanations
- Data quality observations

Example:

> CustomerID contains 24.93% missing values. Investigate the data collection process or consider data imputation.

---

# 💡 Business Recommendations

Example recommendations:

- Remove duplicate records before reporting.
- Investigate missing customer information.
- Review unusually large transactions.
- Validate negative prices.
- Check returned or cancelled orders.
- Verify premium-priced products.

---

# 📊 Excel Dashboard

The system automatically generates an Excel dashboard containing:

- Enterprise KPI Summary
- Data Quality Score
- Grade
- Bar Chart
- Pie Chart
- AI Summary
- Business Recommendations
- Data Dictionary
- Detailed Quality Report

---

# ▶️ How to Run

## 1 Clone Repository

```bash
git clone https://github.com/yourusername/Enterprise-Data-Quality-Monitoring-System.git
```

---

## 2 Install Requirements

```bash
pip install -r requirements.txt
```

---

## 3 Place Dataset

```
data/
    online_retail.csv
```

---

## 4 Run Project

```bash
python src/main.py
```

---

# 📋 Sample Output

```
DATASET LOADED SUCCESSFULLY

Running Data Quality Checks...

✔ Missing Values
✔ Duplicate Rows
✔ Invalid Dates
✔ Negative Prices
✔ Negative Quantities
✔ Quantity Outliers
✔ Price Outliers

Enterprise Report Generated Successfully

Excel Report Created Successfully

Project Executed Successfully
```

---

# 📸 Screenshots

## Dashboard

> Add screenshot here

```
screenshots/dashboard.png
```

---

## AI Summary

> Add screenshot here

```
screenshots/ai_summary.png
```

---

## Quality Report

> Add screenshot here

```
screenshots/quality_report.png
```

---

# 💼 Business Use Cases

This project can be used for:

- Enterprise Data Quality Monitoring
- ETL Validation
- Data Governance
- Business Intelligence
- Data Warehousing
- Data Cleaning Pipelines
- Financial Reporting
- Retail Analytics
- Data Audit Automation

---

# 🎯 Skills Demonstrated

- Python Programming
- Data Cleaning
- Exploratory Data Analysis
- Data Validation
- Statistical Analysis
- Business Reporting
- Excel Automation
- Dashboard Development
- Modular Programming
- Data Quality Management

---

# 🔮 Future Enhancements

- Email report automation
- Interactive Streamlit dashboard
- SQL database integration
- Scheduled daily monitoring
- PDF report generation
- Machine learning-based anomaly detection
- Cloud deployment
- REST API integration
- Power BI connectivity

---

# 👩‍💻 Author

**Pallavi Mohapatra**

B.Tech (AI & ML)

Aspiring Data Analyst | Python | SQL | Excel | Power BI | Data Analytics

GitHub: https://github.com/yourusername

LinkedIn: https://linkedin.com/in/yourprofile

---

## ⭐ If you found this project useful, consider giving it a Star!