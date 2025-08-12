import sqlite3

# Membuat / membuka database
conn = sqlite3.connect('database.db')
c = conn.cursor()

# Membuat tabel todo
c.execute('''
    CREATE TABLE IF NOT EXISTS todo (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        due_date TEXT,
        status TEXT DEFAULT 'Pending'
    )
''')

# Commit perubahan dan tutup koneksi
conn.commit()
conn.close()

print("Database dan tabel todo berhasil dibuat!")
