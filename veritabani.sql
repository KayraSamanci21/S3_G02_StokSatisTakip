PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS kategoriler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL UNIQUE,
    aciklama TEXT
);

CREATE TABLE IF NOT EXISTS urunler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL,
    kategori_id INTEGER NOT NULL,
    fiyat REAL NOT NULL CHECK (fiyat > 0),
    stok INTEGER NOT NULL DEFAULT 0 CHECK (stok >= 0),
    kritik_stok INTEGER NOT NULL DEFAULT 5,
    FOREIGN KEY (kategori_id) REFERENCES kategoriler(id)
);

CREATE TABLE IF NOT EXISTS satislar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    urun_id INTEGER NOT NULL,
    adet INTEGER NOT NULL CHECK (adet > 0),
    birim_fiyat REAL NOT NULL,
    tarih TEXT NOT NULL,
    FOREIGN KEY (urun_id) REFERENCES urunler(id)
);


INSERT INTO kategoriler (ad, aciklama) VALUES ('Gıda', 'Temel gıda ürünleri');
INSERT INTO kategoriler (ad, aciklama) VALUES ('İçecek', 'Soğuk ve sıcak içecekler');
INSERT INTO kategoriler (ad, aciklama) VALUES ('Temizlik', 'Ev temizlik ürünleri');
INSERT INTO kategoriler (ad, aciklama) VALUES ('Kırtasiye', 'Ofis ve okul malzemeleri');

INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Makarna 500g', 1, 18.50, 42, 10);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Pirinç 1kg', 1, 64.90, 8, 10);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Ayçiçek Yağı 1L', 1, 89.00, 15, 5);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Kola 1L', 2, 35.00, 3, 5);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Maden Suyu 6''lı', 2, 48.00, 20, 6);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Çay 1kg', 2, 185.00, 12, 4);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Bulaşık Deterjanı', 3, 72.50, 9, 5);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Çamaşır Suyu', 3, 39.90, 2, 4);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('A4 Kağıt 500''lü', 4, 155.00, 11, 3);
INSERT INTO urunler (ad, kategori_id, fiyat, stok, kritik_stok) VALUES ('Tükenmez Kalem', 4, 12.00, 60, 15);

INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (1, 5, 18.50, '2026-11-24 10:15');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (4, 6, 35.00, '2026-11-28 16:40');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (6, 2, 185.00, '2026-12-02 11:05');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (2, 4, 64.90, '2026-12-05 14:20');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (10, 15, 12.00, '2026-12-08 09:30');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (5, 3, 48.00, '2026-12-11 13:10');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (8, 3, 39.90, '2026-12-13 17:45');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (4, 5, 35.00, '2026-12-14 12:00');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (1, 8, 18.50, '2026-12-15 10:50');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (9, 2, 155.00, '2026-12-16 15:25');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (3, 3, 89.00, '2026-12-17 11:35');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (7, 2, 72.50, '2026-12-18 18:05');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (4, 4, 35.00, '2026-12-19 09:40');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (2, 2, 64.90, '2026-12-19 11:15');
INSERT INTO satislar (urun_id, adet, birim_fiyat, tarih) VALUES (1, 3, 18.50, '2026-12-19 12:30');


SELECT id, ad, aciklama FROM kategoriler ORDER BY ad;

SELECT u.id, u.ad, u.kategori_id, k.ad, u.fiyat, u.stok, u.kritik_stok
FROM urunler u
JOIN kategoriler k ON u.kategori_id = k.id
ORDER BY u.ad;

SELECT COUNT(*) FROM urunler WHERE kategori_id = 1;

SELECT COUNT(*) FROM satislar WHERE urun_id = 1;

SELECT s.id, s.urun_id, u.ad, s.adet, s.birim_fiyat, s.tarih
FROM satislar s
JOIN urunler u ON s.urun_id = u.id
ORDER BY s.tarih DESC, s.id DESC;

SELECT u.ad, k.ad, u.stok, u.kritik_stok
FROM urunler u
JOIN kategoriler k ON u.kategori_id = k.id
WHERE u.stok <= u.kritik_stok;

SELECT COUNT(*), IFNULL(SUM(adet), 0), IFNULL(SUM(adet * birim_fiyat), 0)
FROM satislar
WHERE tarih >= '2026-12-01';

SELECT u.ad, SUM(s.adet), SUM(s.adet * s.birim_fiyat)
FROM satislar s
JOIN urunler u ON s.urun_id = u.id
WHERE s.tarih >= '2026-12-01'
GROUP BY s.urun_id
ORDER BY SUM(s.adet) DESC
LIMIT 10;
