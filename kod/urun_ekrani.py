import customtkinter as ctk
from tkinter import messagebox

from tablo import Tablo


class UrunEkrani(ctk.CTkFrame):
    def __init__(self, master, yonetici):
        super().__init__(master, fg_color="transparent")
        self.yonetici = yonetici
        self.secili_id = None
        self.kategoriler = {}

        form = ctk.CTkFrame(self)
        form.pack(side="left", fill="y", padx=(0, 10), pady=5)

        ctk.CTkLabel(form, text="Ürün Bilgileri", font=("Arial", 16, "bold")).pack(pady=(15, 10), padx=20)

        self.ad_giris = self.giris_olustur(form, "Ürün Adı")

        ctk.CTkLabel(form, text="Kategori").pack(anchor="w", padx=20)
        self.kategori_secim = ctk.CTkComboBox(form, width=220, values=[], state="readonly")
        self.kategori_secim.pack(padx=20, pady=(0, 8))

        self.fiyat_giris = self.giris_olustur(form, "Fiyat (TL)")
        self.stok_giris = self.giris_olustur(form, "Stok Miktarı")
        self.kritik_giris = self.giris_olustur(form, "Kritik Stok Seviyesi")

        ctk.CTkButton(form, text="Ekle", width=220, command=self.ekle).pack(padx=20, pady=(10, 4))
        ctk.CTkButton(form, text="Güncelle", width=220, command=self.guncelle).pack(padx=20, pady=4)
        ctk.CTkButton(form, text="Sil", width=220, fg_color="#c0392b", hover_color="#962d22", command=self.sil).pack(padx=20, pady=4)
        ctk.CTkButton(form, text="Temizle", width=220, fg_color="gray", hover_color="#555555", command=self.temizle).pack(padx=20, pady=4)

        sutunlar = ("No", "Ürün Adı", "Kategori", "Fiyat", "Stok", "Kritik Stok", "Durum")
        self.tablo = Tablo(self, sutunlar, (50, 180, 120, 90, 60, 80, 80))
        self.tablo.pack(side="left", fill="both", expand=True, pady=5)
        self.tablo.secim_olayi(self.satir_secildi)

        self.yenile()

    def giris_olustur(self, form, yazi):
        ctk.CTkLabel(form, text=yazi).pack(anchor="w", padx=20)
        giris = ctk.CTkEntry(form, width=220)
        giris.pack(padx=20, pady=(0, 8))
        return giris

    def yenile(self):
        self.kategoriler = {}
        for kategori in self.yonetici.kategorileri_listele():
            self.kategoriler[kategori.ad] = kategori.id
        self.kategori_secim.configure(values=list(self.kategoriler.keys()))

        self.tablo.temizle()
        for urun in self.yonetici.urunleri_listele():
            if urun.stok_az_mi():
                self.tablo.satir_ekle(urun.tablo_satiri(), "kritik")
            else:
                self.tablo.satir_ekle(urun.tablo_satiri())

    def secili_kategori_id(self):
        return self.kategoriler.get(self.kategori_secim.get())

    def satir_secildi(self, event):
        satir = self.tablo.secili_satir()
        if satir is None:
            return
        urun = self.yonetici.urun_bul(int(satir[0]))
        if urun is None:
            return
        self.temizle()
        self.secili_id = urun.id
        self.ad_giris.insert(0, urun.ad)
        self.kategori_secim.set(urun.kategori_adi)
        self.fiyat_giris.insert(0, str(urun.fiyat))
        self.stok_giris.insert(0, str(urun.stok))
        self.kritik_giris.insert(0, str(urun.kritik_stok))

    def ekle(self):
        try:
            self.yonetici.urun_ekle(self.ad_giris.get(), self.secili_kategori_id(), self.fiyat_giris.get(),
                                    self.stok_giris.get(), self.kritik_giris.get())
            messagebox.showinfo("Bilgi", "Ürün eklendi.")
            self.temizle()
            self.yenile()
        except ValueError as hata:
            messagebox.showerror("Hata", str(hata))

    def guncelle(self):
        if self.secili_id is None:
            messagebox.showwarning("Uyarı", "Lütfen listeden bir ürün seçin.")
            return
        try:
            self.yonetici.urun_guncelle(self.secili_id, self.ad_giris.get(), self.secili_kategori_id(),
                                        self.fiyat_giris.get(), self.stok_giris.get(), self.kritik_giris.get())
            messagebox.showinfo("Bilgi", "Ürün güncellendi.")
            self.temizle()
            self.yenile()
        except ValueError as hata:
            messagebox.showerror("Hata", str(hata))

    def sil(self):
        if self.secili_id is None:
            messagebox.showwarning("Uyarı", "Lütfen listeden bir ürün seçin.")
            return
        if not messagebox.askyesno("Onay", "Seçili ürünü silmek istediğinize emin misiniz?"):
            return
        try:
            self.yonetici.urun_sil(self.secili_id)
            messagebox.showinfo("Bilgi", "Ürün silindi.")
            self.temizle()
            self.yenile()
        except ValueError as hata:
            messagebox.showerror("Hata", str(hata))

    def temizle(self):
        self.secili_id = None
        self.ad_giris.delete(0, "end")
        self.kategori_secim.set("")
        self.fiyat_giris.delete(0, "end")
        self.stok_giris.delete(0, "end")
        self.kritik_giris.delete(0, "end")
