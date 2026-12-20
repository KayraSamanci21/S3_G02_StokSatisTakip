from satis import Satis


class SatisYonetici:
    def __init__(self, vt, stok_yonetici):
        self.vt = vt
        self.stok_yonetici = stok_yonetici

    def satis_yap(self, urun_id, adet):
        urun = self.stok_yonetici.urun_bul(urun_id)
        if urun is None:
            raise ValueError("Ürün bulunamadı.")
        satis = Satis(urun.id, adet, urun.fiyat, urun_adi=urun.ad)
        urun.stok_dus(satis.adet)
        self.vt.satis_kaydet(satis.urun_id, satis.adet, satis.birim_fiyat, satis.tarih)
        return satis, urun

    def satislari_listele(self):
        liste = []
        for satir in self.vt.satislari_getir():
            liste.append(Satis(satir[1], satir[3], satir[4], satir[5], satir[0], satir[2]))
        return liste

    def satis_iptal(self, satis_id):
        if not self.vt.satis_sil(satis_id):
            raise ValueError("Satış kaydı bulunamadı.")
