from kivymd.uix.screen import MDScreen
from kivy.lang import Builder

Builder.load_file("kv/jadwal.kv")

class JadwalDokter(MDScreen):

    def on_kv_post(self, base_widget):
        # Simpan semua kartu untuk manajemen klik
        self.cards = [
            self.ids.card_ayu,
            self.ids.card_bima,
            self.ids.card_citra,
            self.ids.card_damar
        ]

        # Bind klik kartu untuk clear overlay/canvas
        for card in self.cards:
            card.bind(on_release=self.on_card_click)

    def on_card_click(self, card):
        # Bersihkan shadow/canvas overlay lama pada semua kartu
        for c in self.cards:
            c.canvas.before.clear()
            c.canvas.after.clear()

        # Tambahkan highlight atau aksi detail jika perlu
        # Misal toggle highlight property atau buka detail card
        card.canvas.before.clear()

    def on_leave(self):
        # Hapus semua overlay atau highlight saat pindah screen
        for card in self.cards:
            card.canvas.before.clear()
            card.canvas.after.clear()