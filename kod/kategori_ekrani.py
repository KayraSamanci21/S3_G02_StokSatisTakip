import customtkinter as ctk
from tkinter import messagebox

from tablo import Tablo


class KategoriEkrani(ctk.CTkFrame):
    def __init__(self, master, yonetici):
        super().__init__(master, fg_color="transparent")
        self.yonetici = yonetici
        self.secili_id = None

        form = ctk.CTkFrame(self)
        form.pack(side="left", fill="y", padx=(0, 10), pady=5)

        ctk.CTkLabel(form, text="Kategori Bilgileri", font=("Arial", 16, "bold")).pack(pady=(15, 10), padx=20)

        ctk.CTkLabel(form, text="Kategori Adı").pack(anchor="w", padx=20)
        self.ad_giris = ctk.CTkEntry(form, width=220)
        self.ad_giris.pack(padx=20, pady=(0, 8))

        ctk.CTkLabel(form, text="Açıklama").pack(anchor="w", padx=20)
        self.aciklama_giris = ctk.CTkEntry(form, width=220)
        self.aciklama_giris.pack(padx=20, pady=(0, 15))

        ctk.CTkButton(form, text="Ekle", width=220, command=self.ekle).pack(padx=20, pady=4)
        ctk.CTkButton(form, text="Güncelle", width=220, command=self.guncelle).pack(padx=20, pady=4)
        ctk.CTkButton(form, text="Sil", width=220, fg_color="#c0392b", hover_color="#962d22", command=self.sil).pack(padx=20, pady=4)
        ctk.CTkButton(form, text="Temizle", width=220, fg_color="gray", hover_color="#555555", command=self.temizle).pack(padx=20, pady=4)

        self.tablo = Tablo(self, ("No", "Kategori Adı", "Açıklama"), (60, 200, 350))
        self.tablo.pack(side="left", fill="both", expand=True, pady=5)
        self.tablo.secim_olayi(self.satir_secildi)

        self.yenile()

    def yenile(self):
        self.tablo.temizle()
        for kategori in self.yonetici.kategorileri_listele():
            self.tablo.satir_ekle(kategori.tablo_satiri())

    def satir_secildi(self, event):
        satir = self.tablo.secili_satir()
        if satir is None:
            return
        self.secili_id = int(satir[0])
        self.ad_giris.delete(0, "end")
        self.ad_giris.insert(0, satir[1])
        self.aciklama_giris.delete(0, "end")
        self.aciklama_giris.insert(0, satir[2])

    def ekle(self):
        try:
            self.yonetici.kategori_ekle(self.ad_giris.get(), self.aciklama_giris.get())
            messagebox.showinfo("Bilgi", "Kategori eklendi.")
            self.temizle()
            self.yenile()
        except ValueError as hata:
            messagebox.showerror("Hata", str(hata))

    def guncelle(self):
        if self.secili_id is None:
            messagebox.showwarning("Uyarı", "Lütfen listeden bir kategori seçin.")
            return
        try:
            self.yonetici.kategori_guncelle(self.secili_id, self.ad_giris.get(), self.aciklama_giris.get())
            messagebox.showinfo("Bilgi", "Kategori güncellendi.")
            self.temizle()
            self.yenile()
        except ValueError as hata:
            messagebox.showerror("Hata", str(hata))

    def sil(self):
        if self.secili_id is None:
            messagebox.showwarning("Uyarı", "Lütfen listeden bir kategori seçin.")
            return
        if not messagebox.askyesno("Onay", "Seçili kategoriyi silmek istediğinize emin misiniz?"):
            return
        try:
            self.yonetici.kategori_sil(self.secili_id)
            messagebox.showinfo("Bilgi", "Kategori silindi.")
            self.temizle()
            self.yenile()
        except ValueError as hata:
            messagebox.showerror("Hata", str(hata))

    def temizle(self):
        self.secili_id = None
        self.ad_giris.delete(0, "end")
        self.aciklama_giris.delete(0, "end")
        self.tablo.secimi_kaldir()
