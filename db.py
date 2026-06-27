import pyodbc

conn = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=.;"
    "DATABASE=LibraryManagement;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()