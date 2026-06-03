from kivymd.app import MDApp
from kivymd.uix.screenmanager import ScreenManager
from kivy.core.text import LabelBase
from kivy.core.window import Window
import database
Window.maximize()

from screens.screens import*


class WindowManager(ScreenManager):
    pass

class PelitaNusantara(MDApp):
    ui_scale = 1
    def build(self):
        self.wm = WindowManager()
        screens = [
            Beranda(name="beranda"),
            Pendaftaran(name="pendaftaran"),
            Berhasil(name="berhasil"),
            Antrian(name="antrian"),
            Riwayat(name="riwayat"),
            JadwalDokter(name="jadwal_dokter")
        ]
        for screen in screens:
            self.wm.add_widget(screen)
        return self.wm

if __name__ == "__main__":
    LabelBase.register(name="TTSlabs", fn_regular="kv/asset/fonts/TTSlabsTrial-Bold.otf")
    LabelBase.register(name="Monradok", fn_regular="kv/asset/fonts/MonradokTrial-Regular.otf")
    LabelBase.register(name="Glacial", fn_regular="kv/asset/fonts/Glacial-Indifference.otf")
    LabelBase.register(name="MontserratSemiBold", fn_regular="kv/asset/fonts/montserrat.semibold.ttf")
    LabelBase.register(name="MontserratBold", fn_regular="kv/asset/fonts/montserrat.bold.ttf")
    LabelBase.register(name="TradeGothicBold", fn_regular="kv/asset/fonts/TradeGothic Bold.ttf")
    PelitaNusantara().run()






