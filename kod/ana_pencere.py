import customtkinter as ctk
from tkinter import ttk

from veritabani import VeriTabani
from stok_yonetici import StokYonetici
from satis_yonetici import SatisYonetici
from rapor import SatisRaporu
from kategori_ekrani import KategoriEkrani
from urun_ekrani import UrunEkrani
from satis_ekrani import SatisEkrani
from rapor_ekrani import RaporEkrani


class AnaPencere(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Stok ve Satış Takip Sistemi")
        self.geometry("1050x640")
        self.minsize(950, 580)

        self.vt = VeriTabani()
        self.stok_yonetici = StokYonetici(self.vt)
        self.satis_yonetici = SatisYonetici(self.vt, self.stok_yonetici)
        self.rapor = SatisRaporu(self.vt, self.stok_yonetici)

        self.tablo_stilini_ayarla()

        baslik = ctk.CTkLabel(self, text="Stok ve Satış Takip Sistemi", font=("Arial", 22, "bold"))
        baslik.pack(pady=(15, 5))

        self.sekmeler = ctk.CTkTabview(self, command=self.sekme_degisti)
        self.sekmeler.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.sekmeler.add("Ürünler")
        self.sekmeler.add("Kategoriler")
        self.sekmeler.add("Satışlar")
        self.sekmeler.add("Raporlar")

        self.urun_ekrani = UrunEkrani(self.sekmeler.tab("Ürünler"), self.stok_yonetici)
        self.urun_ekrani.pack(fill="both", expand=True)

        self.kategori_ekrani = KategoriEkrani(self.sekmeler.tab("Kategoriler"), self.stok_yonetici)
        self.kategori_ekrani.pack(fill="both", expand=True)

        self.satis_ekrani = SatisEkrani(self.sekmeler.tab("Satışlar"), self.satis_yonetici, self.stok_yonetici)
        self.satis_ekrani.pack(fill="both", expand=True)

        self.rapor_ekrani = RaporEkrani(self.sekmeler.tab("Raporlar"), self.rapor)
        self.rapor_ekrani.pack(fill="both", expand=True)

        self.protocol("WM_DELETE_WINDOW", self.kapat)

    def tablo_stilini_ayarla(self):
        stil = ttk.Style()
        stil.theme_use("clam")
        stil.configure("Treeview", font=("Arial", 11), rowheight=28)
        stil.configure("Treeview.Heading", font=("Arial", 11, "bold"))

    def sekme_degisti(self):
        secili = self.sekmeler.get()
        if secili == "Ürünler":
            self.urun_ekrani.yenile()
        elif secili == "Kategoriler":
            self.kategori_ekrani.yenile()
        elif secili == "Satışlar":
            self.satis_ekrani.yenile()
        elif secili == "Raporlar":
            self.rapor_ekrani.yenile()

    def kapat(self):
        self.vt.kapat()
        self.destroy()
