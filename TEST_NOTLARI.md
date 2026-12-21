# BPR201 Final Projesi — Test Notları

Test tarihi: **21.12.2026**  
Test ortamı: Flask test client, geçici SQLite veritabanı ve Node.js mock DOM.  
Ekran görüntüsü notu: Bu çalışma ortamında gerçek tarayıcı bulunmadığından aşağıdaki ekran görüntüleri henüz alınmadı. Dosya adları, testler tarayıcıda tekrarlandığında kullanılacak adlardır; mevcut değillermiş gibi raporlanmamalıdır.

## T1 — Başlık araması

- **Girdi:** İçerikler sayfasına 10 tur kaydı yüklendikten sonra arama alanına `Mardin` yaz.
- **Beklenen:** Yalnızca başlığında “Mardin” bulunan tur kartı görünür ve sayaç 1 eşleşme gösterir.
- **Gerçekleşen:** Node.js mock DOM testi başlık eşleşmesini çalıştırdı; tek kart, “Bartın - Mardin” başlığıyla görüntülendi.
- **Durum:** Geçti
- **Ekran görüntüsü:** `screenshots/T1-baslik-arama.png` — henüz alınmadı.

## T2 — Büyük/küçük harf ve baş/son boşluk

- **Girdi:** Arama alanına `  bARTIN - İZMİR  ` yaz.
- **Beklenen:** Baş/son boşluklar yok sayılır, harf duyarsız eşleşmeyle “Bartın - İzmir” kartı bulunur.
- **Gerçekleşen:** Node.js mock DOM testi tek İzmir kartını buldu.
- **Durum:** Geçti
- **Ekran görüntüsü:** `screenshots/T2-harf-bosluk.png` — henüz alınmadı.

## T3 — Boş arama sonucu

- **Girdi:** Arama alanına `bu başlık yok` yaz.
- **Beklenen:** Hiçbir kart görünmez; boş sonuç mesajı ve sıfır sonuç sayacı gösterilir.
- **Gerçekleşen:** Node.js mock DOM testi kart listesini boşalttı ve boş sonuç durumunu görünür yaptı.
- **Durum:** Geçti
- **Ekran görüntüsü:** `screenshots/T3-bos-sonuc.png` — henüz alınmadı.

## T4 — Temizle ve yalnızca boşluk

- **Girdi:** Önce arama alanına üç boşluk gir; sonra bir arama yapıp **Temizle** butonuna bas.
- **Beklenen:** Yalnızca boşluk girildiğinde tüm kayıtlar görünür. Temizle alanı sıfırlar, tüm kartları geri getirir ve odağı arama alanına taşır.
- **Gerçekleşen:** Node.js mock DOM testi boşlukta 10 kartı gösterdi; Temizle alanı boşalttı, 10 kartı geri yükledi ve arama alanına odaklandı.
- **Durum:** Geçti
- **Ekran görüntüsü:** `screenshots/T4-temizle-bosluk.png` — henüz alınmadı.

## T5 — Ortak menü

- **Girdi:** `/`, `/icerikler`, `/ekle` ve `/hakkinda` sayfalarını Flask test client ile aç.
- **Beklenen:** Her sayfa HTTP 200 döndürür ve aynı sırada **Ana Sayfa, İçerikler, Ekle, Hakkında** menüsünü içerir.
- **Gerçekleşen:** Dört sayfanın yanıtı ve menü sırası Flask test client ile doğrulandı.
- **Durum:** Geçti
- **Ekran görüntüsü:** `screenshots/T5-ortak-menu.png` — henüz alınmadı.

## T6 — 390 px, Tab ve taşma

- **Girdi:** Gerçek tarayıcıda pencere genişliğini 390 px yap; Tab ile menü, arama alanı, Temizle ve form kontrolleri arasında ilerle.
- **Beklenen:** Yatay kaydırma/taşma olmaz; tüm kontroller Tab ile erişilebilir ve odak halkası görünür.
- **Gerçekleşen:** Gerçek tarayıcı bu ortamda bulunmadığı için 390 px ölçümü ve klavye gezinmesi çalıştırılamadı. CSS'te 420 px mobil kuralı ve `:focus-visible` stili mevcut; bu, gerçek viewport testinin yerine geçmez.
- **Durum:** Kaldı — tarayıcıda doğrulama bekliyor.
- **Ekran görüntüsü:** `screenshots/T6-390px-tab-odak.png` — henüz alınmadı.

## T7 — Ekle ve yenileme sonrası kalıcılık

- **Girdi:** Ekle formuna `Kullanıcı eklemesi`, `Açıklama`, `Bilgi` girip gönder; ardından içerik listesini yeniden yükle.
- **Beklenen:** Form `POST /api/icerikler` çağrısı yapar; başarı mesajı görünür ve kayıt API listesindeki sonuçlarda kalır.
- **Gerçekleşen:** Node.js mock DOM form gönderiminin JSON POST gövdesini doğruladı. Flask test client POST'u SQLite'a ekledi ve sonraki GET listesinde kaydı döndürdü (10 tur + 1 yeni içerik).
- **Durum:** Geçti
- **Ekran görüntüsü:** `screenshots/T7-ekle-yenileme.png` — henüz alınmadı.

## T8 — Sunucu yeniden başlatma

- **Girdi:** Geçici SQLite dosyasına yeni içerik ekle; aynı dosya yoluyla ikinci bir Flask uygulama örneği oluştur.
- **Beklenen:** Seed tekrarı turları çoğaltmaz; kullanıcı içeriği ve başlangıç turları veritabanında korunur.
- **Gerçekleşen:** İkinci uygulama örneğinin API yanıtında aynı kullanıcı kaydı ve toplam 11 kayıt (10 tur + 1 içerik) bulundu.
- **Durum:** Geçti
- **Ekran görüntüsü:** `screenshots/T8-restart-kalici-veri.png` — henüz alınmadı.

## T9 — Boş başlık ve HTTP 400

- **Girdi:** Başlık alanını boş veya yalnızca boşluk yapıp Ekle formunu gönder; ayrıca `{ "baslik": "   " }` gövdesiyle API'yi çağır.
- **Beklenen:** Form açık bir hata mesajı gösterir; `POST /api/icerikler` HTTP 400 ve JSON hata mesajı döndürür; kayıt oluşmaz.
- **Gerçekleşen:** Node.js mock DOM formda “Başlık boş bırakılamaz.” mesajını doğruladı. Flask test client boş başlık isteğinin HTTP 400 ve `error` alanı döndürdüğünü doğruladı.
- **Durum:** Geçti
- **Ekran görüntüsü:** `screenshots/T9-bos-baslik-400.png` — henüz alınmadı.

