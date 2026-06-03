from kivymd.uix.screen import MDScreen
from kivy.lang import Builder
from kivymd.uix.list import ThreeLineListItem
from database import DB_PATH
import database
import sqlite3

Builder.load_file("kv/riwayat.kv")

print("DATABASE RIWAYAT:", DB_PATH)

class Riwayat(MDScreen):

    def on_pre_enter(self):

        self.tampilkan_riwayat()

    def tampilkan_riwayat(self):

        self.ids.list_riwayat.clear_widgets()

        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute("""
        SELECT nama, kategori, tanggal
        FROM riwayat
        ORDER BY id DESC
        """)

        data = cur.fetchall()

        conn.close()

        if data:

            for pasien in data:

                item = ThreeLineListItem(
                    text=f"Nama : {pasien[0]}",
                    secondary_text=f"Kategori : {pasien[1]}",
                    tertiary_text=f"Tanggal : {pasien[2]}"
                )

                self.ids.list_riwayat.add_widget(item)

        else:

            item = ThreeLineListItem(
                text="Belum ada riwayat pasien",
                secondary_text="",
                tertiary_text=""
            )

            self.ids.list_riwayat.add_widget(item)