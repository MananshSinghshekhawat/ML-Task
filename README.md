# Financial Analysis with Machine Learning Project (Backend Only)

## Overview
This project performs financial analysis using the XGBoost machine learning model, fetching data via the StockTicker API, analyzing it to generate insights, and storing results in a MySQL database.

## Setup Instructions
1. **Python Installation**: Ensure Python 3.9+ is installed.
2. **Virtual Environment**: Create and activate a virtual environment:
   - `python -m venv venv`
   - `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
3. **Package Installation**: Install required packages:
   - `pip install pandas requests sqlalchemy pymysql xgboost python-dotenv`
4. **MySQL Setup**: Install MySQL and create a database. Use the provided SQL script to create the `ml` table.
5. **Nifty100Companies.xlsx**: Obtain the Excel file with company IDs and place it in the project root.

## Running the Project
1. **Data Fetching and Analysis**: Run `python main.py` to fetch data, analyze with XGBoost, and store results.

## API Usage
- **Base URL**: https://bluemutualfund.in/server/api/company.php
- **Endpoint**: GET https://bluemutualfund.in/server/api/company.php?id={company_id}&api_key=ghfkffu6378382826hhdjgk
- Data includes Balance Sheet, Profit & Loss, and Cash Flow statements.

## Machine Learning Logic
- Uses XGBoost to predict and analyze financial metrics (Compounded Sales Growth, Profit Growth, and ROE for 3, 5, and 10 years).
- Categorizes metrics > 10% as Pros, < 10% as Cons.
- Selects up to 3 significant pros/cons dynamically.

## MySQL Table Schema
```sql
CREATE TABLE ml (
    company_id VARCHAR(20),
    sales_growth_3yr DECIMAL(10,2),
    sales_growth_5yr DECIMAL(10,2),
    sales_growth_10yr DECIMAL(10,2),
    profit_growth_3yr DECIMAL(10,2),
    profit_growth_5yr DECIMAL(10,2),
    profit_growth_10yr DECIMAL(10,2),
    roe_3yr DECIMAL(10,2),
    roe_5yr DECIMAL(10,2),
    roe_10yr DECIMAL(10,2),
    pros_json TEXT,
    cons_json TEXT
);
```

## Known Issues
- Missing 10-year data may result in "%" placeholders or poor XGBoost predictions.
- API rate limits may require delay implementation.

## Troubleshooting
- Check logs in `app.log` for errors.
- Ensure API key and database credentials are correctly set in `.env`.