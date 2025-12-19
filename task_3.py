import sqlite3
import csv

conn = sqlite3.connect('lab7.db')
cur = conn.cursor()

cur.execute("SELECT * FROM users")
data = cur.fetchall()

with open('task.csv', 'w', newline='', encoding='utf-8') as f:
    csv_writer = csv.writer(f)
    csv_writer.writerow(['ID', 'Имя', 'Возраст'])
    csv_writer.writerows(data)

cur.close()
conn.close()                     