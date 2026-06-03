import sqlite3

conn = sqlite3.connect("rumah_sakit.db")
cur = conn.cursor()

cur.execute("SELECT * FROM antrian")

data = cur.fetchall()

for pasien in data:
    print(pasien)

conn.close()