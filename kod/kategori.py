from kayit import Kayit


class Kategori(Kayit):
    def __init__(self, ad, aciklama="", id=None):
        super().__init__(id)
        self.ad = ad
        self.aciklama = aciklama

    @property
    def ad(self):
        return self._ad

    @ad.setter
    def ad(self, deger):
        deger = str(deger).strip()
        if deger == "":
            raise ValueError("Kategori adı boş bırakılamaz.")
        if len(deger) > 40:
            raise ValueError("Kategori adı en fazla 40 karakter olabilir.")
        self._ad = deger

    @property
    def aciklama(self):
        return self._aciklama

    @aciklama.setter
    def aciklama(self, deger):
        if deger is None:
            deger = ""
        self._aciklama = str(deger).strip()

    def tablo_satiri(self):
        return (self.id, self._ad, self._aciklama)

    def __str__(self):
        return self._ad
