import sqlite3

conn = sqlite3.connect('database.db')
c = conn.cursor()

# Contoh memasukkan data
c.execute("INSERT INTO todo (title, category) VALUES (?, ?)", ("Belajar Python", "Pribadi"))

conn.commit()
conn.close()

print("Data berhasil dimasukkan!")
