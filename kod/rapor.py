from datetime import datetime, timedelta


class SatisRaporu:
    DONEMLER = ["Tümü", "Bugün", "Son 7 Gün", "Bu Ay"]

    def __init__(self, vt, stok_yonetici):
        self.vt = vt
        self.stok_yonetici = stok_yonetici
        self._donem = "Tümü"

    @property
    def donem(self):
        return self._donem

    @donem.setter
    def donem(self, deger):
        if deger not in SatisRaporu.DONEMLER:
            raise ValueError("Geçersiz rapor dönemi.")
        self._donem = deger

    def baslangic_tarihi(self):
        bugun = datetime.now()
        if self._donem == "Bugün":
            return bugun.strftime("%Y-%m-%d")
        elif self._donem == "Son 7 Gün":
            return (bugun - timedelta(days=6)).strftime("%Y-%m-%d")
        elif self._donem == "Bu Ay":
            return bugun.strftime("%Y-%m-01")
        return "0000-00-00"

    def ozet(self):
        satir = self.vt.rapor_ozeti(self.baslangic_tarihi())
        return {"satis_sayisi": satir[0], "urun_adedi": satir[1], "ciro": satir[2]}

    def en_cok_satanlar(self, kac_tane=10):
        return self.vt.en_cok_satanlar(self.baslangic_tarihi(), kac_tane)

    def kritik_stoklar(self):
        return self.stok_yonetici.kritik_stoktaki_urunler()
