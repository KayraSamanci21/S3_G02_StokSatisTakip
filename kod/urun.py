from kayit import Kayit


class Urun(Kayit):
    def __init__(self, ad, kategori_id, fiyat, stok, kritik_stok=5, id=None, kategori_adi=""):
        super().__init__(id)
        self.ad = ad
        self.kategori_id = kategori_id
        self.fiyat = fiyat
        self.stok = stok
        self.kritik_stok = kritik_stok
        self.kategori_adi = kategori_adi

    @property
    def ad(self):
        return self._ad

    @ad.setter
    def ad(self, deger):
        deger = str(deger).strip()
        if deger == "":
            raise ValueError("Ürün adı boş bırakılamaz.")
        self._ad = deger

    @property
    def fiyat(self):
        return self._fiyat

    @fiyat.setter
    def fiyat(self, deger):
        try:
            deger = float(str(deger).replace(",", "."))
        except ValueError:
            raise ValueError("Fiyat sayı olmalıdır.")
        if deger <= 0:
            raise ValueError("Fiyat 0'dan büyük olmalıdır.")
        self._fiyat = deger

    @property
    def stok(self):
        return self._stok

    @stok.setter
    def stok(self, deger):
        try:
            deger = int(deger)
        except ValueError:
            raise ValueError("Stok miktarı tam sayı olmalıdır.")
        if deger < 0:
            raise ValueError("Stok miktarı negatif olamaz.")
        self._stok = deger

    @property
    def kritik_stok(self):
        return self._kritik_stok

    @kritik_stok.setter
    def kritik_stok(self, deger):
        try:
            deger = int(deger)
        except ValueError:
            raise ValueError("Kritik stok seviyesi tam sayı olmalıdır.")
        if deger < 0:
            raise ValueError("Kritik stok seviyesi negatif olamaz.")
        self._kritik_stok = deger

    def stok_az_mi(self):
        return self._stok <= self._kritik_stok

    def stok_dus(self, adet):
        if adet > self._stok:
            raise ValueError(f"Yeterli stok yok! Mevcut stok: {self._stok}")
        self._stok = self._stok - adet

    def tablo_satiri(self):
        if self.stok_az_mi():
            durum = "Kritik"
        else:
            durum = "Yeterli"
        return (self.id, self._ad, self.kategori_adi, f"{self._fiyat:.2f} TL", self._stok, self._kritik_stok, durum)

    def __str__(self):
        return f"{self.id} - {self._ad}"
