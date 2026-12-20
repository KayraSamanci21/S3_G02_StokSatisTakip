import customtkinter as ctk
from tkinter import messagebox

from tablo import Tablo


class SatisEkrani(ctk.CTkFrame):
    def __init__(self, master, satis_yonetici, stok_yonetici):
        super().__init__(master, fg_color="transparent")
        self.satis_yonetici = satis_yonetici
        self.stok_yonetici = stok_yonetici
        self.urunler = {}

        form = ctk.CTkFrame(self)
        form.pack(side="left", fill="y", padx=(0, 10), pady=5)

        ctk.CTkLabel(form, text="Yeni Satış", font=("Arial", 16, "bold")).pack(pady=(15, 10), padx=20)

        ctk.CTkLabel(form, text="Ürün").pack(anchor="w", padx=20)
        self.urun_secim = ctk.CTkComboBox(form, width=220, values=[], state="readonly", command=self.urun_secildi)
        self.urun_secim.pack(padx=20, pady=(0, 8))

        self.bilgi_etiket = ctk.CTkLabel(form, text="Fiyat: -   Stok: -")
        self.bilgi_etiket.pack(anchor="w", padx=20, pady=(0, 8))

        ctk.CTkLabel(form, text="Adet").pack(anchor="w", padx=20)
        self.adet_giris = ctk.CTkEntry(form, width=220)
        self.adet_giris.pack(padx=20, pady=(0, 8))
        self.adet_giris.bind("<KeyRelease>", self.toplam_hesapla)

        self.toplam_etiket = ctk.CTkLabel(form, text="Toplam: 0.00 TL", font=("Arial", 15, "bold"))
        self.toplam_etiket.pack(anchor="w", padx=20, pady=(5, 15))

        ctk.CTkButton(form, text="Satış Yap", width=220, fg_color="#27ae60", hover_color="#1e8449", command=self.satis_yap).pack(padx=20, pady=4)
        ctk.CTkButton(form, text="Seçili Satışı İptal Et", width=220, fg_color="#c0392b", hover_color="#962d22", command=self.satis_iptal).pack(padx=20, pady=4)

        sutunlar = ("No", "Tarih", "Ürün", "Adet", "Birim Fiyat", "Toplam")
        self.tablo = Tablo(self, sutunlar, (50, 140, 180, 60, 100, 100))
        self.tablo.pack(side="left", fill="both", expand=True, pady=5)

        self.yenile()

    def yenile(self):
        self.urunler = {}
        for urun in self.stok_yonetici.urunleri_listele():
            self.urunler[str(urun)] = urun
        self.urun_secim.configure(values=list(self.urunler.keys()))
        if self.urun_secim.get() not in self.urunler:
            self.urun_secim.set("")
        self.toplam_hesapla()

        self.tablo.temizle()
        for satis in self.satis_yonetici.satislari_listele():
            self.tablo.satir_ekle(satis.tablo_satiri())

    def urun_secildi(self, secim):
        self.toplam_hesapla()

    def toplam_hesapla(self, event=None):
        urun = self.urunler.get(self.urun_secim.get())
        if urun is None:
            self.bilgi_etiket.configure(text="Fiyat: -   Stok: -")
            self.toplam_etiket.configure(text="Toplam: 0.00 TL")
            return
        self.bilgi_etiket.configure(text=f"Fiyat: {urun.fiyat:.2f} TL   Stok: {urun.stok}")
        try:
            adet = int(self.adet_giris.get())
        except ValueError:
            adet = 0
        self.toplam_etiket.configure(text=f"Toplam: {urun.fiyat * adet:.2f} TL")

    def satis_yap(self):
        urun = self.urunler.get(self.urun_secim.get())
        if urun is None:
            messagebox.showwarning("Uyarı", "Lütfen bir ürün seçin.")
            return
        try:
            satis, guncel_urun = self.satis_yonetici.satis_yap(urun.id, self.adet_giris.get())
            messagebox.showinfo("Bilgi", f"Satış kaydedildi. Toplam tutar: {satis.toplam_tutar():.2f} TL")
            if guncel_urun.stok_az_mi():
                messagebox.showwarning("Stok Uyarısı", f"{guncel_urun.ad} ürününün stoğu kritik seviyede! Kalan stok: {guncel_urun.stok}")
            self.adet_giris.delete(0, "end")
            self.yenile()
        except ValueError as hata:
            messagebox.showerror("Hata", str(hata))

    def satis_iptal(self):
        satir = self.tablo.secili_satir()
        if satir is None:
            messagebox.showwarning("Uyarı", "Lütfen listeden bir satış seçin.")
            return
        if not messagebox.askyesno("Onay", "Seçili satış iptal edilecek ve ürün stoğa geri eklenecek. Emin misiniz?"):
            return
        try:
            self.satis_yonetici.satis_iptal(int(satir[0]))
            messagebox.showinfo("Bilgi", "Satış iptal edildi, ürün stoğa geri eklendi.")
            self.yenile()
        except ValueError as hata:
            messagebox.showerror("Hata", str(hata))
