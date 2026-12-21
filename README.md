# Arslan Turizm — BPR201 Final Projesi

GitHub: [nrfsnarslan/arslan_turizm_bpr201](https://github.com/nrfsnarslan/arslan_turizm_bpr201)

## Proje amacı

Arslan Turizm, Bartın çıkışlı tur bilgilerini SQLite veritabanında saklayan ve Flask arayüzü ile sunan bir BPR201 final projesidir. Ziyaretçiler güzergâh ve fiyat seçeneklerini inceleyebilir, tur başlıklarını arayabilir ve yeni içerikleri form üzerinden veritabanına ekleyebilir.

Ortak menü tüm sayfalarda **Ana Sayfa, İçerikler, Ekle, Hakkında** bağlantılarını gösterir.

## 10 tur kuralı ve fiyatlar

Seed verisi aşağıdaki 10 Bartın çıkışlı turu oluşturur; başlangıç tur kapsamı bununla sınırlıdır:

1. Bartın - Ankara
2. Bartın - İstanbul
3. Bartın - Çanakkale
4. Bartın - İzmir
5. Bartın - Muğla
6. Bartın - Antalya
7. Bartın - Gaziantep
8. Bartın - Mardin
9. Bartın - Samsun
10. Bartın - Trabzon

Her turun kontenjanı 15-50 kişi, yaş aralığı 18-55'tir. Baz/piyasa fiyatı her güzergâhta farklı ve 1.300-5.000 TL aralığındadır. Öğrenci fiyatı baz fiyatın %35 indirimlisidir; bireysel kampanya fiyatı baz fiyattan biraz düşüktür. Fiyatlar proje varsayımlarıdır ve gerçek ticari kullanım öncesinde piyasa araştırmasıyla doğrulanmalıdır. API üzerinden eklenen genel içerikler bu 10 başlangıç turuna yeni güzergâh eklemez.

## Veritabanı ve API

- `schema.sql`, `icerikler` tablosunu (`id`, `baslik`, `aciklama`, `bilgi`, `olusturma`) ve tur kayıtları için `tur_yeri`, `baz_fiyat`, `ogrenci_fiyati`, `kampanya_fiyati`, `kontenjan`, `min_yas`, `max_yas` sütunlarını tanımlar. Katılımcılar `icerik_katilimcilari` tablosunda tutulur.
- `seed.py`, şemayı kurar ve 10 başlangıç turunu idempotent biçimde ekler.
- `GET /api/icerikler`, içerik ve tur metadatasını JSON liste olarak döndürür.
- `POST /api/icerikler`, JSON içindeki `baslik`, `aciklama`, `bilgi` alanlarıyla kayıt ekler. Başlık eksik veya boşsa `400 Bad Request` ve JSON `error` alanı döner; başarı `201 Created` döndürür.

Örnek POST gövdesi:

```json
{
  "baslik": "Yeni gezi içeriği",
  "aciklama": "Kısa açıklama",
  "bilgi": "Ek bilgiler"
}
```

Ekle sayfası bu API'ye POST gönderir. İçerikler sayfası açıldığında API listesini bir kez alır ve aramayı tarayıcıda başlık alanına uygular.

## Sıfırdan kurulum ve çalıştırma

Gereksinimler: Python 3.10+ ve Python ile gelen SQLite desteği.

```bash
git clone https://github.com/nrfsnarslan/arslan_turizm_bpr201.git
cd arslan_turizm_bpr201
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Flask
python seed.py
python app.py
```

Uygulamayı `http://127.0.0.1:5000` adresinde açın. `python seed.py` adımı güvenle tekrarlanabilir; uygulama ilk açılışta da şemayı ve seed verisini hazırlar. Windows PowerShell'de ortamı etkinleştirmek için `.venv\Scripts\Activate.ps1` kullanın.

## Veritabanı saklama ve seed

Varsayılan veritabanı `instance/arslan_turizm.sqlite3` konumundadır. `DATABASE_PATH` ortam değişkeniyle farklı bir dosya yolu verilebilir. Uygulama yeniden başlatıldığında veya sayfa yenilendiğinde kullanıcı tarafından eklenen içerikler SQLite dosyasında kalır. Seed mevcut tur güzergâhını tekrar eklemez; özel içerikleri silmez. Veritabanı dosyasını silmek tüm kullanıcı verilerini sıfırlar; sonraki çalıştırma yeni veritabanı ve 10 başlangıç turu oluşturur.

Geliştirme sunucusunu yalnızca yerel geliştirme için kullanın. Gerçek yayımlamada debug modunu kapatıp uygun WSGI sunucusu ve güvenli `SECRET_KEY` tanımlayın.

## Test ve teslim notları

- T1-T9 test girdileri, beklenen/gerçekleşen sonuçlar ve ekran görüntüsü adları: [TEST_NOTLARI.md](./TEST_NOTLARI.md)
- Kullanılan istemlerin kaydı ve istemci arama mantığı açıklaması: [AI_NOTLARI.md](./AI_NOTLARI.md)
- Ekran görüntüleri için ayrılan klasör: `screenshots/`. Tarayıcı ekran görüntüleri henüz alınmadı; T6 için gerçek tarayıcı testi bekliyor.
