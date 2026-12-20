import customtkinter as ctk

from tablo import Tablo
from rapor import SatisRaporu


class RaporEkrani(ctk.CTkFrame):
    def __init__(self, master, rapor):
        super().__init__(master, fg_color="transparent")
        self.rapor = rapor

        ust = ctk.CTkFrame(self, fg_color="transparent")
        ust.pack(fill="x", pady=(5, 10))
        ctk.CTkLabel(ust, text="Rapor Dönemi:", font=("Arial", 14)).pack(side="left", padx=(5, 10))
        self.donem_secim = ctk.CTkOptionMenu(ust, values=SatisRaporu.DONEMLER, command=self.donem_degisti)
        self.donem_secim.pack(side="left")
        ctk.CTkButton(ust, text="Yenile", width=100, command=self.yenile).pack(side="left", padx=10)

        kartlar = ctk.CTkFrame(self, fg_color="transparent")
        kartlar.pack(fill="x", pady=(0, 10))
        self.ciro_etiket = self.kart_olustur(kartlar, "Toplam Ciro")
        self.sayi_etiket = self.kart_olustur(kartlar, "Satış Sayısı")
        self.adet_etiket = self.kart_olustur(kartlar, "Satılan Ürün Adedi")

        alt = ctk.CTkFrame(self, fg_color="transparent")
        alt.pack(fill="both", expand=True)

        sol = ctk.CTkFrame(alt, fg_color="transparent")
        sol.pack(side="left", fill="both", expand=True, padx=(0, 5))
        ctk.CTkLabel(sol, text="En Çok Satan Ürünler", font=("Arial", 15, "bold")).pack(anchor="w", pady=(0, 5))
        self.en_cok_tablo = Tablo(sol, ("Sıra", "Ürün", "Satılan Adet", "Tutar"), (50, 170, 100, 110))
        self.en_cok_tablo.pack(fill="both", expand=True)

        sag = ctk.CTkFrame(alt, fg_color="transparent")
        sag.pack(side="left", fill="both", expand=True, padx=(5, 0))
        ctk.CTkLabel(sag, text="Kritik Stoktaki Ürünler", font=("Arial", 15, "bold")).pack(anchor="w", pady=(0, 5))
        self.kritik_tablo = Tablo(sag, ("Ürün", "Kategori", "Stok", "Kritik Seviye"), (170, 120, 70, 100))
        self.kritik_tablo.pack(fill="both", expand=True)

        self.yenile()

    def kart_olustur(self, master, baslik):
        kart = ctk.CTkFrame(master, corner_radius=10)
        kart.pack(side="left", fill="x", expand=True, padx=5)
        ctk.CTkLabel(kart, text=baslik, font=("Arial", 13)).pack(pady=(10, 0))
        deger = ctk.CTkLabel(kart, text="0", font=("Arial", 22, "bold"))
        deger.pack(pady=(0, 10))
        return deger

    def donem_degisti(self, secim):
        self.rapor.donem = secim
        self.yenile()

    def yenile(self):
        ozet = self.rapor.ozet()
        self.ciro_etiket.configure(text=f"{ozet['ciro']:.2f} TL")
        self.sayi_etiket.configure(text=str(ozet["satis_sayisi"]))
        self.adet_etiket.configure(text=str(ozet["urun_adedi"]))

        self.en_cok_tablo.temizle()
        sira = 1
        for satir in self.rapor.en_cok_satanlar():
            self.en_cok_tablo.satir_ekle((sira, satir[0], satir[1], f"{satir[2]:.2f} TL"))
            sira += 1

        self.kritik_tablo.temizle()
        for urun in self.rapor.kritik_stoklar():
            self.kritik_tablo.satir_ekle((urun.ad, urun.kategori_adi, urun.stok, urun.kritik_stok), "kritik")
