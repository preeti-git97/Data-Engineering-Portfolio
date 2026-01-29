import pandas as pd
import mysql.connector

# Step 1: Read CSV file into a pandas DataFrame
csv_file = r"C:\Users\preet\Documents\PythonExercises\SampleData.csv"   # update with your actual path
df = pd.read_csv(csv_file)

# Step 2: Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",        # or your MySQL server host
    user="root",    # MySQL username
    password="#########",# MySQL password
    database="tempdb" # target database
)
cursor = conn.cursor()

# Step 4: Insert CSV data into temp_table
print(df)

for _, row in df.iterrows():
    cursor.execute(
        "INSERT INTO temp (ID, NAME, Address) VALUES (%s, %s, %s)",
        (row["ID"], row["NAME"], row["Address"])   # adjust based on your CSV columns
    )

conn.commit()

print("CSV data successfully loaded into MySQL temporary table!")

# Step 5: Verify data
cursor.execute("SELECT * FROM temp LIMIT 100")
for record in cursor.fetchall():
    print(record)

# Close connection
cursor.close()
conn.close()