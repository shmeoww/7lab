import sqlite3

conn = sqlite3.connect('laba7.db')
cur = conn.cursor()

try:
    cur.execute("DELETE FROM cities")
    cur.execute("DELETE FROM users")
    cur.executemany("INSERT INTO cities (city) VALUES (?)", [('Тула',), ('Москва',)])
    cur.executemany("INSERT INTO users (name, age) VALUES (?, ?)", [('Даша', 20), ('Иван', 30)])
    
    cur.execute("SELECT COUNT(*) FROM users WHERE age < 0 OR age > 120")
    fail = cur.fetchone()[0]
    if fail > 0:
        raise ValueError("Обнаружены некорректные возраста!")

    conn.commit()
    print("Все данные сохранены")
    
except Exception as e:
    print(f"Ошибка: {e}")
    conn.rollback()
    print("Все изменения отменены")

print("Вывод всех городов:")
cur.execute("SELECT * FROM cities")
all_users = cur.fetchall()
for user in all_users:
    print(f"ID: {user[0]}, Город: {user[1]}")

print("Вывод всех имен:")
cur.execute("SELECT * FROM users")
all_users = cur.fetchall()
for user in all_users:
    print(f"ID: {user[0]}, Имя: {user[1]}, Возраст: {user[2]}")

cur.close()
conn.close()