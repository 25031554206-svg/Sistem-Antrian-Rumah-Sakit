from kivymd.uix.screen import MDScreen
from kivy.lang import Builder
from kivymd.uix.list import ThreeLineListItem
from database import panggil_pasien, selesai_pemeriksaan
from database import DB_PATH
import sqlite3

Builder.load_file("kv/antrian.kv")


class Antrian(MDScreen):

    def on_pre_enter(self):

        self.tampilkan_antrian()
        self.tampilkan_pemeriksaan()

    # =========================
    # TAMPILKAN ANTRIAN
    # =========================

    def tampilkan_antrian(self):

        self.ids.daftar_antrian.clear_widgets()

        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute("""
        SELECT nomor_antrian, nama, kategori
        FROM antrian
        ORDER BY prioritas ASC, nomor_antrian ASC
        """)

        data = cur.fetchall()

        conn.close()

        if data:

            for pasien in data:

                item = ThreeLineListItem(
                    text=f"Pasien {pasien[0]:03d}",
                    secondary_text=f"Nama : {pasien[1]}",
                    tertiary_text=f"Kategori : {pasien[2]}"
                )

                item.text_color = (0, 0, 0, 1)
                item.secondary_text_color = (0, 0, 0, 1)
                item.tertiary_text_color = (0, 0, 0, 1)

                self.ids.daftar_antrian.add_widget(item)

        else:

            item = ThreeLineListItem(
                text="Belum ada antrian",
                secondary_text="",
                tertiary_text=""
            )

            self.ids.daftar_antrian.add_widget(item)

    # =========================
    # TAMPILKAN PEMERIKSAAN
    # =========================

    def tampilkan_pemeriksaan(self):

        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute("""
        SELECT nomor_antrian, nama, kategori
        FROM pemeriksaan
        LIMIT 1
        """)

        pasien = cur.fetchone()

        conn.close()

        if pasien:

            self.ids.nomor_diperiksa.text = str(pasien[0])
            self.ids.nama_diperiksa.text = pasien[1]
            self.ids.kategori_diperiksa.text = pasien[2]

        else:

            self.ids.nomor_diperiksa.text = "-"
            self.ids.nama_diperiksa.text = "-"
            self.ids.kategori_diperiksa.text = "-"

    # =========================
    # PANGGIL PASIEN
    # =========================

    def panggil_pasien_btn(self):

        panggil_pasien()

        self.tampilkan_antrian()
        self.tampilkan_pemeriksaan()

    # =========================
    # SELESAI PEMERIKSAAN
    # =========================

    def selesai_btn(self):

        selesai_pemeriksaan()

        self.tampilkan_antrian()
        self.tampilkan_pemeriksaan()