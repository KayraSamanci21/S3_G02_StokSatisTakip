# Stok ve Satış Takip Sistemi

MBP 207 Görsel Programlama dersi dönem sonu projesi.

- **Section / Grup No:** S3 / G02
- **GitHub Deposu:** https://github.com/KayraSamanci21/S3_G02_StokSatisTakip

## Grup Üyeleri ve Görev Dağılımı

| Ad Soyad | GitHub Kullanıcı Adı | Sorumlu Olduğu Dosyalar / Sınıflar |
|---|---|---|
| Kayra Samancı | KayraSamanci21 | `kayit.py` (Kayit), `kategori.py` (Kategori), `urun.py` (Urun), `satis.py` (Satis), `stok_yonetici.py` (StokYonetici), `tablo.py` (Tablo), `kategori_ekrani.py` (KategoriEkrani), `urun_ekrani.py` (UrunEkrani), `veritabani.sql` |
| Mehmet Tezel | Metel4422 | `veritabani.py` (VeriTabani), `satis_yonetici.py` (SatisYonetici), `satis_ekrani.py` (SatisEkrani), `rapor.py` (SatisRaporu), `rapor_ekrani.py` (RaporEkrani) |

`main.py` ve `ana_pencere.py` grup üyeleri tarafından ortak geliştirilmiştir.

### Geliştirme Adımları

1. Uygulama taslağı - Kayra Samancı
2. Veri tabanı sınıfı - Mehmet Tezel
3. Model sınıfları - Kayra Samancı
4. Ürün ve kategori ekranları - Kayra Samancı
5. Satış işlemleri - Mehmet Tezel
6. Stok takibi ve raporlar - Mehmet Tezel
7. Hata yönetimi ve dokümantasyon - Kayra Samancı

## Projenin Amacı

İşletmelerin ürün stoklarını ve satış işlemlerini yönetmesini, stok seviyelerini takip etmesini ve satış raporlarını görüntülemesini sağlayan bir masaüstü uygulamasıdır.

Uygulama ile:

- Kategori ve ürün eklenebilir, listelenebilir, güncellenebilir ve silinebilir.
- Satış yapıldığında ürünün stoğu otomatik olarak düşer, satış iptal edilirse stoğa geri eklenir.
- Stoğu kritik seviyeye düşen ürünler kırmızı renkle gösterilir ve satış sonrasında uyarı verilir.
- Seçilen döneme göre (Tümü, Bugün, Son 7 Gün, Bu Ay) toplam ciro, satış sayısı, en çok satan ürünler ve kritik stoktaki ürünler raporlanır.

## Kullanılan Teknolojiler

- Python 3
- GUI modülü: **CustomTkinter** (tablolar için tkinter'ın `ttk.Treeview` bileşeni de kullanılmıştır)
- Veri tabanı: **SQLite** (`sqlite3` modülü, ek kurulum gerektirmez)

## Kurulum ve Çalıştırma

1. Proje klasörü PyCharm ile açılır.
2. PyCharm'ın gösterdiği **Install requirements** uyarısı kabul edilir ya da terminalde şu komut çalıştırılır:
   ```
   pip install -r kod/requirements.txt
   ```
3. `kod/main.py` dosyası çalıştırılır.

Veri tabanı dosyası (`kod/stok.db`) uygulama ilk açıldığında otomatik olarak oluşturulur. Örnek verilerle dolu `stok.db` dosyası teslim zip'inin içinde yer almaktadır. Aynı örnek veriler `veritabani.sql` dosyasında da bulunmaktadır.

## Dosya Yapısı

```
kod/
  main.py              Uygulamanın başlangıç dosyası
  ana_pencere.py       Ana pencere ve sekmeler (GUI)
  urun_ekrani.py       Ürünler ekranı (GUI)
  kategori_ekrani.py   Kategoriler ekranı (GUI)
  satis_ekrani.py      Satışlar ekranı (GUI)
  rapor_ekrani.py      Raporlar ekranı (GUI)
  tablo.py             Ekranlarda kullanılan ortak tablo bileşeni (GUI)
  kayit.py             Kayit sınıfı (ebeveyn sınıf)
  kategori.py          Kategori sınıfı (Kayit'tan türetilir)
  urun.py              Urun sınıfı (Kayit'tan türetilir)
  satis.py             Satis sınıfı (Kayit'tan türetilir)
  stok_yonetici.py     Ürün ve kategori iş kuralları
  satis_yonetici.py    Satış iş kuralları
  rapor.py             Satış raporu hesaplamaları
  veritabani.py        Tüm SQL işlemlerini yapan VeriTabani sınıfı
  requirements.txt
veritabani.sql         Tablolar, örnek veriler ve temel sorgular
sinif_diyagrami.png    UML sınıf diyagramı
ekran_goruntuleri.pdf  Ekran görüntüleri ve açıklamaları
```

## Sınıflar

| Sınıf | Dosya | Görevi |
|---|---|---|
| Kayit | kayit.py | Tüm kayıtların ortak ebeveyn sınıfı, `id` bilgisini tutar |
| Kategori | kategori.py | Kategori bilgisi, ad doğrulaması (@property) |
| Urun | urun.py | Ürün bilgisi, fiyat ve stok doğrulaması (@property), kritik stok kontrolü |
| Satis | satis.py | Satış bilgisi, adet doğrulaması (@property), toplam tutar hesabı |
| StokYonetici | stok_yonetici.py | Kategori ve ürün işlemlerinin iş kuralları |
| SatisYonetici | satis_yonetici.py | Satış yapma ve iptal etme iş kuralları |
| SatisRaporu | rapor.py | Döneme göre rapor hesaplamaları |
| VeriTabani | veritabani.py | Tüm SQL işlemleri (parametreli sorgular) |

Kalıtım: `Kategori`, `Urun` ve `Satis` sınıfları `Kayit` sınıfından türetilmiştir ve `tablo_satiri()` metodunu kendilerine göre yeniden tanımlarlar.

## Veri Tabanı

Veri tabanında 3 tablo bulunmaktadır:

- **kategoriler** (id, ad, aciklama)
- **urunler** (id, ad, kategori_id, fiyat, stok, kritik_stok) → `kategori_id` alanı `kategoriler.id` alanına bağlıdır (FOREIGN KEY)
- **satislar** (id, urun_id, adet, birim_fiyat, tarih) → `urun_id` alanı `urunler.id` alanına bağlıdır (FOREIGN KEY)

Tablo oluşturma komutları, örnek veriler ve uygulamanın kullandığı sorgular `veritabani.sql` dosyasındadır.

## Hata Yönetimi

- Boş alanlar, sayı olmayan fiyat/stok/adet değerleri ve negatif değerler sınıfların `@property` setter metotlarında kontrol edilir, kullanıcıya anlamlı hata mesajı gösterilir.
- Aynı isimde kategori eklenmesi, içinde ürün olan kategorinin silinmesi, satışı olan ürünün silinmesi ve stoktan fazla satış yapılması engellenir.
- Silme ve satış iptal işlemlerinden önce kullanıcıdan onay alınır.
- Satış ve satış iptali işlemlerinde veri tabanı hatası olursa işlem geri alınır (rollback).

## Yapay Zekâ Kullanım Beyanı

Projede yapay zekâ aracı olarak **Claude (Anthropic)** kullanılmıştır.

| Dosya / İş | Kullanım |
|---|---|
| Tüm `.py` dosyaları (arayüz, sınıflar, veri tabanı sınıfı) | Kod, yapay zekâ ve grup üyeleri birlikte çalışarak geliştirildi; grup üyeleri tarafından incelendi ve test edildi |
| `veritabani.sql` | Tablo tasarımı, örnek veriler ve sorgular yapay zekâ desteğiyle hazırlandı |
| `sinif_diyagrami.png`, `ekran_goruntuleri.pdf` | Yapay zekâ desteğiyle oluşturuldu |
| `README.md` | Yapay zekâ desteğiyle yazıldı |

Grup üyelerinin projedeki katkıları:

- Proje konusu, uygulamada olması gereken özellikler ve ekranlar grup tarafından belirlendi.
- Projenin adımlara bölünmesi ve üyeler arasındaki görev dağılımı grup tarafından yapıldı.
- Her üye sorumlu olduğu dosyaları inceledi, kodun ne yaptığını anlayarak uygulamayı kendi bilgisayarında çalıştırdı ve denedi.
- Ekleme, güncelleme, silme, satış, satış iptali ve rapor işlemleri arayüz üzerinden denendi; hatalı girişlerde (boş alan, harf girilen fiyat, yetersiz stok gibi) uygulamanın verdiği uyarılar kontrol edildi.
- Her adım, sorumlu üye tarafından kendi GitHub hesabından commit'lendi.
