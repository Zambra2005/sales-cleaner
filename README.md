# Sales Data Cleaner 🧹

An automated ETL pipeline that takes raw messy sales data, cleans it, stores it in a database, and generates business insights.

## What it does

- **Extracts** raw sales data from a CSV file
- **Transforms** it by fixing inconsistencies and errors
- **Loads** the clean data into a SQLite database
- **Queries** the database to generate business insights

## Problems it solves in the raw data

- Inconsistent product names (Apple, APPLE, apple)
- Missing prices
- Negative and invalid quantities
- Inconsistent date formats
- Missing categories, sellers and cities

## Business insights generated

- Total revenue
- Revenue and units sold by product
- Revenue and transactions by seller
- Revenue by city

## Tech stack

- Python 3
- Pandas
- SQLite
- Git

## How to run it

1. Clone the repository
   
   git clone https://github.com/Zambra2005/sales-cleaner.git

2. Create and activate virtual environment
   
   python -m venv venv
   venv\Scripts\activate

3. Install dependencies
   
   pip install -r requirements.txt

4. Generate the raw data
   
   python create_data.py

5. Clean the data
   
   python clean_data.py

6. Load into database and see insights
   
   python load_data.py

## Results

| Metric | Value |
|--------|-------|
| Raw rows | 45 |
| Clean rows | 31 |
| Bad rows removed | 14 |
| Total revenue | $743.60 |
| Top product | Strawberry |
| Top seller | Maria |
| Top city | Bogota |

## Author

Samuel Zambrano — Informatics Engineering Student
Universidad Autónoma de Occidente, Cali Colombia