import sqlite3
import os

print(os.path.abspath("rumah_sakit.db"))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "rumah_sakit.db")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
# cur.execute("ALTER TABLE antrian ADD COLUMN prioritas INTEGER")

# =========================
# TABEL ANTRIAN
# =========================

cur.execute("""
CREATE TABLE IF NOT EXISTS antrian (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    nomor_antrian INTEGER,

    nama TEXT,
    umur TEXT,
    jenis_kelamin TEXT,

    keluhan TEXT,
    gejala TEXT,
    kondisi_anak TEXT,

    kategori TEXT,
    prioritas INTEGER
)
""")

# =========================
# TABEL PEMERIKSAAN
# =========================

cur.execute("""
CREATE TABLE IF NOT EXISTS pemeriksaan (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    nomor_antrian INTEGER,

    nama TEXT,
    umur TEXT,
    jenis_kelamin TEXT,

    keluhan TEXT,
    gejala TEXT,
    kondisi_anak TEXT,

    kategori TEXT
)
""")

# =========================
# TABEL RIWAYAT
# =========================

cur.execute("""
CREATE TABLE IF NOT EXISTS riwayat (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    nomor_antrian INTEGER,

    nama TEXT,
    umur TEXT,
    jenis_kelamin TEXT,

    keluhan TEXT,
    gejala TEXT,
    kondisi_anak TEXT,

    kategori TEXT,

    tanggal TEXT
)
""")

conn.commit()
conn.close()

# =====================================================
# PINDAH PASIEN KE PEMERIKSAAN
# =====================================================

def panggil_pasien():

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # PRIORITAS TRIAGE
    cur.execute("""
    SELECT id, nomor_antrian, nama, umur, jenis_kelamin,
           keluhan, gejala, kondisi_anak, kategori
    FROM antrian
    ORDER BY prioritas ASC, nomor_antrian ASC
    LIMIT 1
    """)
    pasien = cur.fetchone()

    if pasien:

        # kosongkan pasien sebelumnya
        cur.execute("DELETE FROM pemeriksaan")

        # pindahkan pasien ke pemeriksaan
        cur.execute("""
        INSERT INTO pemeriksaan (

            nomor_antrian,
            nama,
            umur,
            jenis_kelamin,
            keluhan,
            gejala,
            kondisi_anak,
            kategori
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (

            pasien[1],
            pasien[2],
            pasien[3],
            pasien[4],
            pasien[5],
            pasien[6],
            pasien[7],
            pasien[8]
        ))

        # hapus dari antrian
        cur.execute("DELETE FROM antrian WHERE id = ?", (pasien[0],))

    else:
        print("Tidak ada pasien di antrian")

    conn.commit()
    conn.close()

# =====================================================
# SELESAI PEMERIKSAAN
# =====================================================

def selesai_pemeriksaan():

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    SELECT id, nomor_antrian, nama, umur, jenis_kelamin,
        keluhan, gejala, kondisi_anak, kategori
    FROM pemeriksaan
    LIMIT 1
    """)

    pasien = cur.fetchone()

    if pasien:

        # pindah ke riwayat
        cur.execute("""
        INSERT INTO riwayat (

            nomor_antrian,
            nama,
            umur,
            jenis_kelamin,

            keluhan,
            gejala,
            kondisi_anak,

            kategori,
            tanggal

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, date('now'))
        """, (

            pasien[1],
            pasien[2],
            pasien[3],
            pasien[4],

            pasien[5],
            pasien[6],
            pasien[7],

            pasien[8]
        ))

        # hapus dari pemeriksaan
        cur.execute("DELETE FROM pemeriksaan WHERE 1=1")

    conn.commit()
    conn.close()