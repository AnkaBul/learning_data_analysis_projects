import mysql.connector
import pandas as pd

# Połączenie do bazy MySQL - wpisz swoje dane
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Opportunity2023!',
    database='mysql'
)

cursor = conn.cursor()

# Wczytanie danych z pliku CSV - 
data = pd.read_csv('data/GS_LIT_1.csv', encoding='latin-1', sep=';')

conn.commit()
print