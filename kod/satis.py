from datetime import datetime

from kayit import Kayit


class Satis(Kayit):
    def __init__(self, urun_id, adet, birim_fiyat, tarih=None, id=None, urun_adi=""):
        super().__init__(id)
        self.urun_id = urun_id
        self.adet = adet
        self.birim_fiyat = float(birim_fiyat)
        if tarih is None:
            tarih = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.tarih = tarih
        self.urun_adi = urun_adi

    @property
    def adet(self):
        return self._adet

    @adet.setter
    def adet(self, deger):
        try:
            deger = int(deger)
        except ValueError:
            raise ValueError("Adet tam sayı olmalıdır.")
        if deger <= 0:
            raise ValueError("Adet 0'dan büyük olmalıdır.")
        self._adet = deger

    def toplam_tutar(self):
        return self._adet * self.birim_fiyat

    def tablo_satiri(self):
        return (self.id, self.tarih, self.urun_adi, self._adet, f"{self.birim_fiyat:.2f} TL", f"{self.toplam_tutar():.2f} TL")
