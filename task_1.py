import sqlite3

conn = sqlite3.connect('lab7.db')
cur = conn.cursor()

cur.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER
    )
''')

cur.execute('''
    CREATE TABLE IF NOT EXISTS cities (
        id INTEGER PRIMARY KEY,
        city TEXT
    )
''')

cur.execute("DELETE FROM cities")
cities_data = [('Тула',), ('Москва',)]
cur.executemany("INSERT INTO cities (city) VALUES (?)", cities_data)
conn.commit()

cur.execute("DELETE FROM users")
users_data = [('Даша', 20), ('Иван', 30), ('Мария', 22)]
cur.executemany("INSERT INTO users (name, age) VALUES (?, ?)", users_data)
conn.commit()

print("Вывод всех данных")
cur.execute("SELECT * FROM users")
all_users = cur.fetchall()
for user in all_users:
    print(f"ID: {user[0]}, Имя: {user[1]}, Возраст: {user[2]}")

print("\nВывод данных: возраст > 23")
cur.execute("SELECT * FROM users WHERE age > 23")
filtered_users = cur.fetchall()
for user in filtered_users:
    print(f"Имя: {user[1]}, Возраст: {user[2]}")

cur.close()
conn.close()