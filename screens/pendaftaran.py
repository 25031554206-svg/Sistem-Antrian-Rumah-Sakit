from kivymd.uix.screen import MDScreen
from kivy.lang import Builder
from kivymd.toast import toast
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.selectioncontrol import MDCheckbox
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRaisedButton
from database import DB_PATH

import pandas as pd
import sqlite3
import os
print(os.getcwd())

Builder.load_file("kv/pendaftaran.kv")


class Pendaftaran(MDScreen):

    jenis_kelamin = ""

    def on_kv_post(self, base_widget):
        menu_items = [
            {
                "viewclass": "OneLineListItem",
                "text": "Laki-laki",
                "on_release": lambda x="Laki-laki": self.set_jk(x),
            },
            {
                "viewclass": "OneLineListItem",
                "text": "Perempuan",
                "on_release": lambda x="Perempuan": self.set_jk(x),
            },
        ]

        self.menu = MDDropdownMenu(
            caller=self.ids.jk_dropdown,
            items=menu_items,
            width_mult=4,
        )

        # =========================
        # BACA EXCEL
        # =========================

        excel = pd.ExcelFile(
            r"C:\Users\RETNO\Downloads\Pelita\aturan.xlsx"
        )

        self.data_keluhan = pd.read_excel(excel, "Keluhan")
        self.data_gejala = pd.read_excel(excel, "Gejala")
        self.data_kondisi = pd.read_excel(excel, "Kondisi")

        # tampilkan data
        self.tampilkan_keluhan()
        self.tampilkan_gejala()
        self.tampilkan_kondisi()

    # ======================================
    # DROPDOWN JK
    # ======================================

    def buka_dropdown_jk(self):
        self.menu.open()

    def set_jk(self, value):

        self.jenis_kelamin = value
        self.ids.jk_dropdown.set_item(value)
        self.menu.dismiss()

    # ======================================
    # TAMPILKAN KELUHAN
    # ======================================

    def tampilkan_keluhan(self):

        self.ids.box_keluhan.clear_widgets()

        self.checkbox_keluhan = []

        for index, row in self.data_keluhan.iterrows():

            box = MDBoxLayout(
                orientation="horizontal",
                adaptive_height=True,
                spacing=10,
                padding=[10, 5, 10, 5],
                size_hint_y=None,
                height="48dp"
            )

            checkbox = MDCheckbox(
                active=False,
                size_hint=(None, None),
                size=("32dp", "32dp"),
            )

            label = MDLabel(
                text=row["Keluhan"],
                valign="middle",
                halign="left",
                size_hint_x=0.85,
                text_size=(None, None),
                padding=[60, 0]
            )

            box.add_widget(label)
            box.add_widget(checkbox)

            self.ids.box_keluhan.add_widget(box)

            self.checkbox_keluhan.append(
                {
                    "checkbox": checkbox,
                    "nama": row["Keluhan"],
                    "skor": row["Skor"],
                    "active": lambda cb=checkbox: cb.active
                }
            )

        def update_checkbox_color(self, checkbox, active):
            if active:
                checkbox.color = (0, 0.7, 0, 1)
            else:
                checkbox.color = (1, 1, 1, 1)

    # ======================================
    # TAMPILKAN GEJALA
    # ======================================

    def tampilkan_gejala(self):

        self.ids.box_gejala.clear_widgets()

        self.checkbox_gejala = []

        for index, row in self.data_gejala.iterrows():

            box = MDBoxLayout(
                orientation="horizontal",
                adaptive_height=True,
                spacing=10,
                padding=[10, 5, 10, 5],
                size_hint_y=None,
                height="48dp"
            )

            checkbox = MDCheckbox(
                active=False,
                size_hint=(None, None),
                size=("32dp", "32dp")
            )

            label = MDLabel(
                text=row["Gejala"],
                valign="middle",
                halign="left",
                size_hint_x=0.85,
                text_size=(None, None),
                padding=[60, 0]
            )

            box.add_widget(label)
            box.add_widget(checkbox)

            self.ids.box_gejala.add_widget(box)

            self.checkbox_gejala.append(
                {
                    "checkbox": checkbox,
                    "nama": row["Gejala"],
                    "skor": row["Skor"],
                    "active": lambda cb=checkbox: cb.active
                }
            )

        def update_checkbox_color(self, checkbox, active):
            if active:
                checkbox.color = (0, 0.7, 0, 1)
            else:
                checkbox.color = (1, 1, 1, 1)

    # ======================================
    # TAMPILKAN KONDISI
    # ======================================

    def tampilkan_kondisi(self):

        self.ids.box_kondisi.clear_widgets()

        self.kondisi_data = {}

        for index, row in self.data_kondisi.iterrows():

            container = MDBoxLayout(
                orientation="horizontal",
                size_hint_y=None,
                height="58dp",
                spacing=15,
            )

            label = MDLabel(
                text=row["Kondisi"],
                valign="middle",
                halign="left",
                size_hint_x=0.85,
                text_size=(None, None),
                padding=[60, 0]
            )

            btn_ya = MDRaisedButton(
                text="Ya",
                size_hint_x=None,
                width="70dp",
                md_bg_color=(0.7, 0.7, 0.7, 1)
            )

            btn_tidak = MDRaisedButton(
                text="Tidak",
                size_hint_x=None,
                width="90dp",
                md_bg_color=(0.7, 0.7, 0.7, 1)
            )

            self.kondisi_data[row["Kondisi"]] = {
                "nilai": "Tidak",
                "skor": row["Skor"],
                "btn_ya": btn_ya,
                "btn_tidak": btn_tidak
            }

            btn_ya.bind(
                on_release=lambda x, n=row["Kondisi"]:
                self.set_kondisi(n, "Ya")
            )

            btn_tidak.bind(
                on_release=lambda x, n=row["Kondisi"]:
                self.set_kondisi(n, "Tidak")
            )

            container.add_widget(label)
            container.add_widget(btn_ya)
            container.add_widget(btn_tidak)

            self.ids.box_kondisi.add_widget(container)

    # ======================================
    # SET KONDISI
    # ======================================

    def set_kondisi(self, nama, nilai):

        self.kondisi_data[nama]["nilai"] = nilai

        btn_ya = self.kondisi_data[nama]["btn_ya"]
        btn_tidak = self.kondisi_data[nama]["btn_tidak"]

        # reset warna
        btn_ya.md_bg_color = (0.7, 0.7, 0.7, 1)
        btn_tidak.md_bg_color = (0.7, 0.7, 0.7, 1)

        # warna aktif
        if nilai == "Ya":
            btn_ya.md_bg_color = (0, 0.7, 0, 1)

        else:
            btn_tidak.md_bg_color = (0.8, 0, 0, 1)

    # ======================================
    # VALIDASI FORM
    # ======================================

    def validasi_form(self):

        nama = self.ids.nama.text
        umur = self.ids.umur.text

        if (
            nama.strip() == ""
            or umur.strip() == ""
            or self.jenis_kelamin == ""
        ):

            toast("Data belum lengkap")
            return
        
        total_skor = 0

        keluhan = []
        gejala = []
        kondisi = []

        # =========================
        # KELUHAN
        # =========================

        for item in self.checkbox_keluhan:

            if item["checkbox"].active:

                keluhan.append(item["nama"])
                total_skor += item["skor"]

        # =========================
        # GEJALA
        # =========================

        for item in self.checkbox_gejala:

            if item["checkbox"].active:

                gejala.append(item["nama"])
                total_skor += item["skor"]

        # =========================
        # KONDISI
        # =========================

        for nama_kondisi, data in self.kondisi_data.items():

            if data["nilai"] == "Ya":

                kondisi.append(nama_kondisi)
                total_skor += data["skor"]

        # =========================
        # KATEGORI
        # =========================

        if total_skor >= 120:
            kategori = "Emergency/IGD"
            prioritas = 0

        elif total_skor >= 60:
            kategori = "Prioritas"
            prioritas = 1

        else:
            kategori = "Umum"
            prioritas = 2

        # =========================
        # SIMPAN DATABASE
        # =========================

        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) FROM antrian")

        nomor = cur.fetchone()[0] + 1

        cur.execute("""
        INSERT INTO antrian (
            nomor_antrian,
            nama,
            umur,
            jenis_kelamin,
            keluhan,
            gejala,
            kondisi_anak,
            kategori,
            prioritas
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (

            nomor,
            nama,
            umur,
            self.jenis_kelamin,
            ", ".join(keluhan),
            ", ".join(gejala),
            ", ".join(kondisi),
            kategori,
            prioritas
        ))

        conn.commit()
        conn.close()

        # =========================
        # NOTIFIKASI
        # =========================
        if kategori == "Emergency/IGD":
            toast("SEGERA ALIHKAN KE IGD")
        else:
            toast("Pendaftaran berhasil")

         # reset form untuk pasien berikutnya
        self.reset_form()
        self.manager.current = "berhasil"

    # =========================
    # RESET FORM UNTUK PASIEN BERIKUTNYA
    # =========================
    def reset_form(self):
        self.ids.nama.text = ""
        self.ids.umur.text = ""
        self.jenis_kelamin = ""
        self.ids.jk_dropdown.set_item("Pilih Jenis Kelamin")

        for item in self.checkbox_keluhan:
            item["checkbox"].active = False

        for item in self.checkbox_gejala:
            item["checkbox"].active = False

        for data in self.kondisi_data.values():
            data["nilai"] = "Tidak"
            data["btn_ya"].md_bg_color = (0.7, 0.7, 0.7, 1)
            data["btn_tidak"].md_bg_color = (0.7, 0.7, 0.7, 1)