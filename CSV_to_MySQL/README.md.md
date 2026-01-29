**# CSV to MySQL Temporary Table Loader**



**This project demonstrates a simple \*\*ETL pipeline\*\* in Python:**

**- \*\*Extract\*\*: Read data from a CSV file using pandas.**

**- \*\*Transform\*\*: Basic type casting (e.g., integers and strings).**

**- \*\*Load\*\*: Insert the data into a \*\*temporary table\*\* in MySQL using `mysql-connector-python`.**



**Temporary tables are session-specific and disappear once the connection is closed, making them useful for staging or intermediate processing.**



**---**



**## 📂 Project Files**

**- `Exercise1.py` → Python script to read CSV and load into MySQL temp table.**

**- `SampleData.csv` → Example input file with columns `ID`, `NAME`, `Address`.**



**---**



**## ⚙️ Requirements**

**Install dependencies with:**



**```bash**

**pip install pandas mysql-connector-python**

