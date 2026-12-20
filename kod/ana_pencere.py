import customtkinter as ctk

from veritabani import VeriTabani
from stok_yonetici import StokYonetici


class AnaPencere(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Stok ve Satış Takip Sistemi")
        self.geometry("1050x640")
        self.minsize(950, 580)

        self.vt = VeriTabani()
        self.stok_yonetici = StokYonetici(self.vt)

        baslik = ctk.CTkLabel(self, text="Stok ve Satış Takip Sistemi", font=("Arial", 22, "bold"))
        baslik.pack(pady=(15, 5))

        self.sekmeler = ctk.CTkTabview(self)
        self.sekmeler.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        for sekme_adi in ["Ürünler", "Kategoriler", "Satışlar", "Raporlar"]:
            self.sekmeler.add(sekme_adi)
            yazi = ctk.CTkLabel(self.sekmeler.tab(sekme_adi), text="Bu bölüm henüz hazır değil.", font=("Arial", 14))
            yazi.pack(pady=40)

        self.protocol("WM_DELETE_WINDOW", self.kapat)

    def kapat(self):
        self.vt.kapat()
        self.destroy()
