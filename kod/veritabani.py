import sqlite3
import os


class VeriTabani:
    def __init__(self, dosya_adi="stok.db"):
        klasor = os.path.dirname(os.path.abspath(__file__))
        self.dosya_yolu = os.path.join(klasor, dosya_adi)
        self.baglanti = sqlite3.connect(self.dosya_yolu)
        self.baglanti.execute("PRAGMA foreign_keys = ON")
        self.imlec = self.baglanti.cursor()
        self.tablolari_olustur()

    def tablolari_olustur(self):
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS kategoriler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT NOT NULL UNIQUE,
                aciklama TEXT
            )
        """)
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS urunler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT NOT NULL,
                kategori_id INTEGER NOT NULL,
                fiyat REAL NOT NULL CHECK (fiyat > 0),
                stok INTEGER NOT NULL DEFAULT 0 CHECK (stok >= 0),
                kritik_stok INTEGER NOT NULL DEFAULT 5,
                FOREIGN KEY (kategori_id) REFERENCES kategoriler(id)
            )
        """)
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS satislar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                urun_id INTEGER NOT NULL,
                adet INTEGER NOT NULL CHECK (adet > 0),
                birim_fiyat REAL NOT NULL,
                tarih TEXT NOT NULL,
                FOREIGN KEY (urun_id) REFERENCES urunler(id)
            )
        """)
        self.baglanti.commit()

    def kategori_ekle(self, ad, aciklama):
        self.imlec.execute("INSERT INTO kategoriler (ad, aciklama) VALUES (?, ?)", (ad, aciklama))
        self.baglanti.commit()

    def kategorileri_getir(self):
        self.imlec.execute("SELECT id, ad, aciklama FROM kategoriler ORDER BY ad")
        return self.imlec.fetchall()

    def kategori_guncelle(self, kategori_id, ad, aciklama):
        self.imlec.execute("UPDATE kategoriler SET ad = ?, aciklama = ? WHERE id = ?", (ad, aciklama, kategori_id))
        self.baglanti.commit()

    def kategori_sil(self, kategori_id):
        self.imlec.execute("DELETE FROM kategoriler WHERE id = ?", (kategori_id,))
        self.baglanti.commit()

    def kategorideki_urun_sayisi(self, kategori_id):
        self.imlec.execute("SELECT COUNT(*) FROM urunler WHERE kategori_id = ?", (kategori_id,))
        return self.imlec.fetchone()[0]

    def urun_ekle(self, ad, kategori_id, fiyat, stok, kritik_stok):
        self.imlec.execute(
            "INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES (?, ?, ?, ?, ?)",
            (ad, kategori_id, fiyat, stok, kritik_stok)
        )
        self.baglanti.commit()

    def urunleri_getir(self):
        self.imlec.execute("""
            SELECT u.id, u.ad, u.kategori_id, k.ad, u.fiyat, u.stok, u.kritik_stok
            FROM urunler u
            JOIN kategoriler k ON u.kategori_id = k.id
            ORDER BY u.ad
        """)
        return self.imlec.fetchall()

    def urun_getir(self, urun_id):
        self.imlec.execute("""
            SELECT u.id, u.ad, u.kategori_id, k.ad, u.fiyat, u.stok, u.kritik_stok
            FROM urunler u
            JOIN kategoriler k ON u.kategori_id = k.id
            WHERE u.id = ?
        """, (urun_id,))
        return self.imlec.fetchone()

    def urun_guncelle(self, urun_id, ad, kategori_id, fiyat, stok, kritik_stok):
        self.imlec.execute(
            "UPDATE urunler SET ad = ?, kategori_id = ?, fiyat = ?, stok = ?, kritik_stok = ? WHERE id = ?",
            (ad, kategori_id, fiyat, stok, kritik_stok, urun_id)
        )
        self.baglanti.commit()

    def urun_sil(self, urun_id):
        self.imlec.execute("DELETE FROM urunler WHERE id = ?", (urun_id,))
        self.baglanti.commit()

    def urunun_satis_sayisi(self, urun_id):
        self.imlec.execute("SELECT COUNT(*) FROM satislar WHERE urun_id = ?", (urun_id,))
        return self.imlec.fetchone()[0]

    def satis_kaydet(self, urun_id, adet, birim_fiyat, tarih):
        try:
            self.imlec.execute(
                "INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (?, ?, ?, ?)",
                (urun_id, adet, birim_fiyat, tarih)
            )
            self.imlec.execute("UPDATE urunler SET stok = stok - ? WHERE id = ?", (adet, urun_id))
            self.baglanti.commit()
        except sqlite3.Error:
            self.baglanti.rollback()
            raise

    def satislari_getir(self):
        self.imlec.execute("""
            SELECT s.id, s.urun_id, u.ad, s.adet, s.birim_fiyat, s.tarih
            FROM satislar s
            JOIN urunler u ON s.urun_id = u.id
            ORDER BY s.tarih DESC, s.id DESC
        """)
        return self.imlec.fetchall()

    def satis_sil(self, satis_id):
        self.imlec.execute("SELECT urun_id, adet FROM satislar WHERE id = ?", (satis_id,))
        satir = self.imlec.fetchone()
        if satir is None:
            return False
        try:
            self.imlec.execute("DELETE FROM satislar WHERE id = ?", (satis_id,))
            self.imlec.execute("UPDATE urunler SET stok = stok + ? WHERE id = ?", (satir[1], satir[0]))
            self.baglanti.commit()
        except sqlite3.Error:
            self.baglanti.rollback()
            raise
        return True

    def rapor_ozeti(self, baslangic):
        self.imlec.execute("""
            SELECT COUNT(*), IFNULL(SUM(adet), 0), IFNULL(SUM(adet * birim_fiyat), 0)
            FROM satislar
            WHERE tarih >= ?
        """, (baslangic,))
        return self.imlec.fetchone()

    def en_cok_satanlar(self, baslangic, limit):
        self.imlec.execute("""
            SELECT u.ad, SUM(s.adet), SUM(s.adet * s.birim_fiyat)
            FROM satislar s
            JOIN urunler u ON s.urun_id = u.id
            WHERE s.tarih >= ?
            GROUP BY s.urun_id
            ORDER BY SUM(s.adet) DESC
            LIMIT ?
        """, (baslangic, limit))
        return self.imlec.fetchall()

    def kapat(self):
        self.baglanti.close()
