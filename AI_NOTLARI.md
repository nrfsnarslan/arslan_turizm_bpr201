# BPR201 Final Projesi — Yapay Zekâ Kullanım Notları

Bu proje boyunca Copilot SDK in VS Code, istenen kapsamı uygulama dosyalarına dönüştürmek, mevcut kodla uyumu kontrol etmek ve test sonuçlarını belgelemek için kullanıldı. Aşağıda kullanıcı istemleri tam metinleriyle, tarihleri ve çalışma amaçlarıyla kaydedilmiştir. Kod ve son kararlar teslimden önce proje sahibi tarafından gözden geçirilmelidir.

## Kullanılan istemler

### 1. Proje kapsamı ve başlangıç iskeleti

- **Tarih:** 21.12.2026 11:58 UTC
- **Araç:** Copilot SDK in VS Code; workspace dosya okuma, `apply_patch` ve Bash.
- **Amaç:** Proje kapsamını, dosya yapısını, ortak navigasyonu ve kabul ölçütlerini oluşturmak.
- **Tam metin:**

```text
BPR201 Final Projesi için "Arslan Turizm" temalı, Flask + SQLite tabanlı web uygulaması planı çıkar.
Kapsam dışına çıkma. Yalnızca şu 10 güzergâh olsun:
Bartın - Ankara, Bartın - İstanbul, Bartın - Çanakkale, Bartın - İzmir, Bartın - Muğla,
Bartın - Antalya, Bartın - Gaziantep, Bartın - Mardin, Bartın - Samsun, Bartın - Trabzon.
Tüm turlarda kontenjan 15-50 kişi, yaş sınırı 18-55 olsun. Ücretler her il için 1300-5000 TL
aralığında farklı olsun; öğrenciye %35 indirim uygulansın ve normal bireysel ücret de genel
piyasa fiyatlarının biraz altında (tercih sebebi olacak şekilde) tanımlansın.
Şu dosya yapısını kur: app.py, schema.sql, seed.py, templates/ (base.html, index.html,
icerikler.html, ekle.html, hakkinda.html), static/ (style.css, script.js), screenshots/,
README.md, AI_NOTLARI.md, TEST_NOTLARI.md. Ortak menü tüm sayfalarda aynı olsun:
Ana Sayfa, İçerikler, Ekle, Hakkında. Her aşama için kabul ölçütlerini yaz.
```

- **Yanıt özeti:** Flask/SQLite başlangıç uygulaması, 10 turluk seed verisi, dört sayfa, ortak menü ve proje dokümantasyonu hazırlandı.
- **Kabul/değişiklik gerekçesi:** 10 güzergâh, fiyat aralığı ve gezinme yapısı ana şartnameyi karşılıyor. Piyasa fiyatı ifadesi doğrulanmış piyasa verisi gibi sunulmadı; README'de proje varsayımı olduğu ve güncel araştırmayla teyit edilmesi gerektiği açıklandı.

### 2. SQLite şeması ve API

- **Tarih:** 21.12.2026 12:02 UTC
- **Araç:** Copilot SDK in VS Code; `view`, `apply_patch` ve Flask test client.
- **Amaç:** İçerikleri SQLite'ta tutmak, tur fiyat metadatasını modellemek ve JSON API eklemek.
- **Tam metin:**

```text
Arslan Turizm BPR201 Final Projesi için schema.sql, seed.py ve app.py dosyalarını üret.
İçerikler HTML'e gömülmesin; SQLite veritabanından okunsun ve yazılsın.
Tabloda id, baslik, aciklama, bilgi, olusturma alanları bulunsun (gerekiyorsa tur meta
alanlarını bilgi/açıklama veya ek sütunlarla tutarlı biçimde destekle).
seed.py çalıştırıldığında 10 Bartın çıkışlı turun tamamını (15-50 kontenjan, 18-55 yaş,
1300-5000 TL arası il bazlı baz/piyasa fiyatı, %35 indirimli öğrenci fiyatı ve biraz
daha düşük bireysel kampanya fiyatı) idempotent şekilde eklesin.
API uçları:
- GET /api/icerikler -> JSON liste
- POST /api/icerikler -> SQLite'a kayıt ekler; başlık boş/eksikse HTTP 400 döndürür.
Sunucu yeniden başlatıldığında ve sayfa yenilendiğinde tüm kayıtlar korunsun.
```

- **Yanıt özeti:** `icerikler` tablosuna temel içerik alanları ve nullable tur metadatası eklendi; seed tekrar çalıştırıldığında turlar çoğalmıyor. GET/POST API uçları ve başlık doğrulaması hazırlandı.
- **Kabul/değişiklik gerekçesi:** SQLite kalıcılığı, API yanıtları ve HTTP 400 şartı test edildi. Genel içerik kayıtlarının tur metadata alanları boş kalabildiği, 10 başlangıç turunun ise bütün tur alanlarını taşıdığı model korundu.

### 3. Sayfalar ve istemci davranışları

- **Tarih:** 21.12.2026 12:04 UTC
- **Araç:** Copilot SDK in VS Code; `view`, `apply_patch`, Flask test client ve Node.js.
- **Amaç:** Ortak şablon, DB tabanlı tur kartları, arama ve içerik ekleme formu oluşturmak.
- **Tam metin:**

```text
templates/ altındaki base.html, index.html, icerikler.html, ekle.html, hakkinda.html ve
static/script.js dosyalarını BPR201 Final Projesi kurallarına göre yaz.
- Ortak menü: Ana Sayfa, İçerikler, Ekle, Hakkında.
- Ana Sayfa: Arslan Turizm adı, tek cümle hedef kitle, kısa tanıtım, veritabanındaki toplam
  tur sayısı, İçerikler bağlantısı.
- İçerikler: API'den veriyi sayfa açılışında bir kez çek; en az 10 tur kartı göster
  (başlık, açıklama, güzergâh/kontenjan/yaş/ücret/öğrenci %35/bireysel kampanya bilgisi).
  Label'lı arama kutusu, sonuç sayacı, boş sonuç mesajı ve Temizle butonu ekle.
  Arama yalnızca başlığı filtrelesin, büyük/küçük harf duyarsız olsun, baş/son boşlukları
  kırpsın, yazdıkça çalışsın; Temizle veya sadece boşluk girildiğinde tüm kartları göstersin.
- Ekle: Başlık, açıklama, bilgi formu; POST /api/icerikler ile kaydetsin, boş başlıkta hata
  göstersin, yenileme sonrası kalıcı olsun.
- Hakkında: Konu seçme gerekçesi ve ziyaretçiye katkısı.
```

- **Yanıt özeti:** Ortak menülü sayfalar, bir defalık içerik GET isteği, başlığa göre filtre, Temizle davranışı ve JSON POST formu eklendi.
- **Kabul/değişiklik gerekçesi:** Arama ve form akışları mevcut API şekliyle eşleştirildi. Arama yalnızca `baslik` alanını kullanıyor; oluşturulan içerik veritabanında kalıyor.

### 4. Ortak responsive tasarım

- **Tarih:** 21.12.2026 12:10 UTC
- **Araç:** Copilot SDK in VS Code; şablon/CSS incelemesi ve `apply_patch`.
- **Amaç:** Ortak tasarım sistemi, mobil taşma önlemleri, görünür label ve klavye odak stilleri.
- **Tam metin:**

```text
static/style.css dosyasını ortak tasarım sistemiyle yaz.
- 390 px genişlikte yatay taşma (overflow-x) kesinlikle olmasın.
- Tüm form ve arama alanlarında görünür label ve klavye Tab gezintisinde net :focus-visible
  odak halkası bulunsun.
- Kartlarda güzergâh, kontenjan (15-50), yaş sınırı (18-55), standart/bireysel indirimli
  ücret ve %35 öğrenci indirimi okunaklı hiyerarşiyle görünsün.
```

- **Yanıt özeti:** Renk ve tipografi token'ları, akışkan kart ızgaraları, 420 px altı kurallar, form kontrolleri ve `:focus-visible` stilleri yazıldı.
- **Kabul/değişiklik gerekçesi:** CSS statik olarak gözden geçirildi; ortamda tarayıcı olmadığı için gerçek 390 px ölçümü ve Tab testi yapılamadı. Bu eksik T6'da açıkça işaretlendi, başarılıymış gibi raporlanmadı.

### 5. Teslim dokümantasyonu

- **Tarih:** 21.12.2026 12:11 UTC
- **Araç:** Copilot SDK in VS Code; kaynak inceleme, Flask test client, Node.js mock DOM ve `apply_patch`.
- **Amaç:** Test sonuçlarını, AI kullanım kayıtlarını ve sıfırdan kurulum bilgisini teslim edilebilir dokümanlara yazmak.
- **Tam metin:**

```text
Arslan Turizm projesi için şu üç dosyayı şartnameye tam uygun hazırla:
1. TEST_NOTLARI.md: T1'den T9'a kadar tüm testler (başlık araması, harf/boşluk T2, boş
   sonuç T3, Temizle/boşluk T4, menü T5, 390px Tab/taşma T6, Ekle+yenileme T7, restart T8,
   boş başlık 400/hata T9) için girdi, beklenen, gerçekleşen, Geçti/Kaldı ve ekran görüntüsü adı.
2. AI_NOTLARI.md: En az 5 promptun tarih, araç, amaç, tam metin, yanıt özeti, kabul/değişiklik
   gerekçesi + kendi sözlerimle yazılmış event listener ve filtreleme koşulu açıklamaları.
3. README.md: Proje amacı, 10 tur kuralı, şema/API özeti, sıfırdan kurulum ve çalıştırma
   komutları, GitHub bağlantısı, veritabanı saklama/seed notu.
```

- **Yanıt özeti:** T1–T5 ve T7–T9 için çalıştırılan kontroller, T6'nın tarayıcı eksikliği nedeniyle doğrulanamaması, beş istem ve proje kurulum/API bilgisi dokümante edildi.
- **Kabul/değişiklik gerekçesi:** Gerçek tarayıcı ekran görüntüsü alınmadı; dosya adları planlanan çekim adları olarak işaretlendi. Test sonuçları simüle edilen istemci davranışıyla gerçek Flask/SQLite kontrollerini birbirinden ayırıyor.

## Event listener ve filtreleme mantığı — kendi sözlerimle

İçerikler sayfasında `input` olayı dinleniyor. Kullanıcı her harf eklediğinde veya sildiğinde aynı çizim fonksiyonu çalışıyor; yeniden API isteği gönderilmiyor. **Temizle** tıklanınca arama alanı boşaltılıyor, kartlar yeniden çiziliyor ve klavye odağı arama alanına dönüyor. Ekle formunun `submit` olayı da tarayıcının normal sayfa geçişini durdurup JSON POST gönderiyor; boş başlıkta istek atmadan hata mesajı gösteriyor.

Filtre önce arama metninin başındaki ve sonundaki boşlukları `trim()` ile kaldırıyor, sonra Türkçe yerel kurallarına göre küçük harfe çeviriyor. Aynı işlem yalnızca her kaydın `baslik` alanına uygulanıyor ve eşleşme `includes()` ile aranıyor; açıklama, bilgi veya ücret alanları aramaya katılmıyor. Arama boş ya da yalnızca boşluklardan oluşuyorsa boş metin her başlığın içinde bulunduğundan bütün kayıtlar görünür. Filtreleme mevcut API sonucunu bellekte kullanır; kullanıcı yazdıkça yeni GET çağrısı yapmaz.

