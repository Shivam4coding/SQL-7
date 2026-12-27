import sqlite3
import pandas as pd

database = '/Users/ramnareshyadav/Desktop/Shivam Coding/SQL 1/mydatabase.db'

connection = sqlite3.connect (database)

print ("open connection successfully")

tables = pd.read_sql (""" select * from sqlite_master where type = 'table'; """, connection) 
print(tables)






