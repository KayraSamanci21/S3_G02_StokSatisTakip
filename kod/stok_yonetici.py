import sqlite3

from kategori import Kategori
from urun import Urun


class StokYonetici:
    def __init__(self, vt):
        self.vt = vt

    def kategorileri_listele(self):
        liste = []
        for satir in self.vt.kategorileri_getir():
            liste.append(Kategori(satir[1], satir[2], satir[0]))
        return liste

    def kategori_ekle(self, ad, aciklama):
        kategori = Kategori(ad, aciklama)
        try:
            self.vt.kategori_ekle(kategori.ad, kategori.aciklama)
        except sqlite3.IntegrityError:
            raise ValueError("Bu isimde bir kategori zaten var.")

    def kategori_guncelle(self, kategori_id, ad, aciklama):
        kategori = Kategori(ad, aciklama, kategori_id)
        try:
            self.vt.kategori_guncelle(kategori.id, kategori.ad, kategori.aciklama)
        except sqlite3.IntegrityError:
            raise ValueError("Bu isimde bir kategori zaten var.")

    def kategori_sil(self, kategori_id):
        if self.vt.kategorideki_urun_sayisi(kategori_id) > 0:
            raise ValueError("Bu kategoride ürün var. Önce ürünleri silin veya başka kategoriye taşıyın.")
        self.vt.kategori_sil(kategori_id)

    def satirdan_urun(self, satir):
        return Urun(satir[1], satir[2], satir[4], satir[5], satir[6], satir[0], satir[3])

    def urunleri_listele(self):
        liste = []
        for satir in self.vt.urunleri_getir():
            liste.append(self.satirdan_urun(satir))
        return liste

    def urun_bul(self, urun_id):
        satir = self.vt.urun_getir(urun_id)
        if satir is None:
            return None
        return self.satirdan_urun(satir)

    def urun_ekle(self, ad, kategori_id, fiyat, stok, kritik_stok):
        if kategori_id is None:
            raise ValueError("Lütfen bir kategori seçin.")
        urun = Urun(ad, kategori_id, fiyat, stok, kritik_stok)
        self.vt.urun_ekle(urun.ad, urun.kategori_id, urun.fiyat, urun.stok, urun.kritik_stok)

    def urun_guncelle(self, urun_id, ad, kategori_id, fiyat, stok, kritik_stok):
        if kategori_id is None:
            raise ValueError("Lütfen bir kategori seçin.")
        urun = Urun(ad, kategori_id, fiyat, stok, kritik_stok, urun_id)
        self.vt.urun_guncelle(urun.id, urun.ad, urun.kategori_id, urun.fiyat, urun.stok, urun.kritik_stok)

    def urun_sil(self, urun_id):
        if self.vt.urunun_satis_sayisi(urun_id) > 0:
            raise ValueError("Bu ürünün satış kaydı olduğu için silinemez.")
        self.vt.urun_sil(urun_id)

    def kritik_stoktaki_urunler(self):
        liste = []
        for urun in self.urunleri_listele():
            if urun.stok_az_mi():
                liste.append(urun)
        return liste
