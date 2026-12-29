# LINGOOF Instagram botu

Plandaki (`posts.json`) reels ve carousel'leri Türkiye saatiyle, takvimdeki saatinde Instagram'ın resmi API'siyle paylaşır. GitHub'ın sunucularında ücretsiz çalışır, bilgisayarın açık olması gerekmez.

- Medya dosyaları `media/` klasöründe durur ve deponun GitHub Pages sayfasından yayınlanır; Instagram dosyayı oradan çeker. Paylaşılan gönderinin dosyaları depodan otomatik silinir.
- Bot kendi çalar saatini kurar ("Uyandırma" iş akışı, `uyandir.py`): saatinden önce uyanır, bekler, tam saatinde paylaşır. Bunun için **Settings › Environments** altında "Wait timer" süreleri adlarıyla aynı iki ortam gerekir: `bekle-360` ve `bekle-60`.
- Aynı gönderi iki kez gitmez. Saati 6 saatten fazla geçen gönderi atlanır ve `state.json` içindeki `missed` listesine yazılır, sonra takvime yeniden yerleştirilir.
- Bir gönderi 3 kez hata verirse atlanır. Her hata GitHub'da kırmızı uyarı olarak görünür ve sana e-posta gelir.
- Token üç günde bir otomatik yenilenir.
- **İçerik:** `ICERIK_STANDARDI.md` bağlayıcıdır. 29 Kasım–31 Aralık planı (`studio/plans/guncel.py`, 32 Reels + 14 carousel) klasik örnekler yerine 2026'nın gerçek İngilizcesini, Work & Travel 2027 ve Erasmus 2027–28 süreçlerini, online ders/iş İngilizcesini ve Türkçeden gelen modern hataları anlatır; eski Aralık gönderileri (#103–148) `hold` durumunda.

## Kurulum (bir kerelik)

**1. Depo ve GitHub Pages.** Depo herkese açık olmalı. **Settings › Pages** altında *Source: Deploy from a branch*, *Branch: main* ve */ (root)* seç, **Save**'e bas. Birkaç dakika sonra `https://mbvkfhzc2f-eng.github.io/lingoof-instagram-bot/` açılır.

**2. Instagram hesabı.** Hesap profesyonel hesap (İşletme ya da İçerik Üreticisi) olmalı: Instagram › Ayarlar › Hesap türü ve araçları.

**3. Meta'da Instagram erişimi.** developers.facebook.com › My Apps › lingoof.app:
1. **Dashboard**'da *Manage messaging and content on Instagram* kullanım durumu yoksa **Use cases › Add use case** ile ekle. Meta bu uygulamaya eklemeye izin vermezse aynı kullanım durumuyla yeni bir uygulama aç.
2. Kullanım durumunu aç (**Customize**) › **API setup with Instagram login**.
3. **Permissions and features** altında `instagram_business_basic`, `instagram_business_content_publish` ve `instagram_business_manage_insights` izinlerini ekle.
4. **Generate access tokens** bölümünde **Add account**'a bas, açılan pencerede lingoof Instagram hesabıyla giriş yap ve izin ver.
5. Hesabın yanındaki **Generate token**'a bas. Çıkan uzun kod 60 gün geçerli bir token.

**4. Token'ı depoya ekle.** Deponun **Settings › Secrets and variables › Actions › New repository secret** sayfasında adı `IG_TOKEN` yap, değer olarak token'ı yapıştır. Token şifre gibidir, kimseyle paylaşma.

**5. Dene.** **Actions › Instagram paylaşımı › Run workflow**:
- `dry`: hesabı ve sıradaki gönderileri gösterir, hiçbir şey göndermez.
- `validate`: Instagram'da deneme dosyaları için hazırlık kaydı açar ama **yayınlamaz**. "DOĞRULANDI" yazıyorsa Instagram dosyaları kabul ediyor demektir.

**6. Geçmişi tara.** **Actions › Instagram geçmişini tara › Run workflow**. Hesaptaki tüm gönderiler `history.md` dosyasına yazılır; hangi hazır videonun daha önce paylaşıldığı buradan çıkarılır.

## Token'ların canlı kalması
**Actions › Instagram token yenileme** üç günde bir çalışır. Meta her yenilemede yeni bir Instagram token'ı (60 gün) verir;
`token_store.py` onu IG_TOKEN secret'ından türetilen anahtarla AES-256 ile şifreleyip GitHub Actions önbelleğine yazar.
Paylaşım, istatistik ve geçmiş iş akışları güncel token'ı oradan açar; önbellekte yoksa ya da açılamazsa IG_TOKEN secret'ı
kullanılır. Token'lar günlüklerde görünmez, şifreli dosya depoya girmez. GH_PAT gerekmez; eklenirse secret da güncellenir.

Facebook tarafında FB_TOKEN bir kullanıcı token'ıdır. Aynı iş akışı ondan LinGoof sayfasının süresiz sayfa token'ını türetir ve
şifreli önbelleğe yazar; bot önce onu kullanır (lisanslı müzik dahil). FB_TOKEN'ın geçerliliği ve veri erişimi süresi her çalışmada
yazılır, 14 günden az kalınca uyarı çıkar. Facebook tarafı tamamen düşse de paylaşım Instagram token'ıyla sürer; o zaman yalnızca
lisanslı müzik eklenemez (kendi fon müziğimizle olan sürüm gider).

Önbellek 7 gün hiç kullanılmazsa GitHub siler; bot her 15 dakikada okuduğu için bu ancak tüm iş akışları uzun süre kapalı
kalırsa olur. O zaman README'deki adımla yeni token üretip IG_TOKEN'ı güncellemek yeterli.

## Durdurmak
**Actions › Instagram paylaşımı › ⋯ › Disable workflow**. Tekrar açınca plan kaldığı yerden devam eder; saati 6 saatten fazla geçenler atlanır.

## posts.json biçimi
```json
{"n": 1, "date": "2026-11-17", "time": "19:30", "kind": "reels", "title": "Hatayı Bul",
 "media": "2026-11-17/reels.mp4", "cover": "2026-11-17/kapak.jpg", "caption": "…"}
{"n": 2, "date": "2026-11-17", "time": "12:30", "kind": "carousel", "title": "YDS son hafta",
 "media": ["2026-11-17/01.jpg", "2026-11-17/02.jpg"], "caption": "…"}
```
İsteğe bağlı reels alanları:
- `"trial": "SS_PERFORMANCE"` deneme reels olarak paylaşır: önce takipçi olmayanlara gösterilir, iyi giderse Instagram otomatik olarak takipçilere de açar. `"MANUAL"` dersen açma kararını uygulamadan sen verirsin.
- `"audio_name": "Goof · Birebir çeviri"` videonun orijinal sesine ad verir; başkaları bu sesi kullanırsa adı görünür. Bir kez verilebilir.

Reels: tek MP4 (H.264, AAC), 9:16, 3–90 saniye. Carousel: 2–10 JPEG, 1080×1350. Açıklama en fazla 2.200 karakter ve 30 hashtag.

## Gönderi alanları (posts.json)

- `hold: true`: gönderi beklemede; paylaşılmaz, atlanmış da sayılmaz (yeniden render ya da sonraki dönem için).
- `trial`: `SS_PERFORMANCE` ya da `MANUAL`. Deneme reels önce takipçi olmayanlara gider; deneme reels'ten Story yapılmaz.
- `collaborators`: en fazla 3 kullanıcı adı, ör. `["yurtdisibileti"]`. Davet edilen hesap uygulamadan kabul edince gönderi iki profilde de görünür.
- `alt_texts` (carousel): her görsel için açıklama listesi; `alt_text` tek açıklama. `location_id`: Instagram konum kimliği.
- `story: false`: bu reels'i Story'ye koyma. Varsayılan `config.json` içindeki `story_after_reel`.
- `duration_s`: video süresi; istatistiklerde izlenme oranı için kullanılır.
- Açıklamada en fazla 5 hashtag olabilir (Instagram kuralı); fazlası plan hatası verir.
- `music_id`, `music_title`, `music_volume`: Instagram'ın lisanslı parçası ve sesi (0–100). Konuşmasız yeni Reels için 70.
  Parça eklenemezse ya da hiç parça yoksa `media_fallback` (kendi fon müziğimizle olan sürüm) paylaşılır.
- `src_id`, `replaces`: gönderinin stüdyodaki içerik kimliği ve yerini aldığı eski gönderi.

## İçerik üretimi (stüdyo)

28 Kasım'dan itibaren gönderiler `studio/` ile üretiliyor (`media/v2/<id>/`). Altı Reels şablonu (Hata Avı, 3 Saniye Testi,
POV, Nasıl denir, Türk usulü vs native, Uygulamada böyle) ve carousel; üretim kılavuzunun güvenli alan, yazı boyu, renk, ses
ve kodlama kurallarını bir kalite kapısı denetler. Ayrıntı: `studio/README.md`.

## Takvim

Haftada 7 ana gönderi: Pzt, Çar, Cum, Paz 19:30 reels; Sal, Per, Cmt 12:30 carousel. **Her gün 20:30'da deneme reels** (29 Kasım kararı: her gün en az bir deneme; pazartesi, çarşamba, cuma, pazar ve 30–31 Aralık denemeleri `studio/plans/deneme.py`). Deneme reels önce takip etmeyenlere gider; hangi biçimin tuttuğu `insights.md`'deki deneme sütunuyla izlenir.

## İstatistikler

**Actions › Instagram istatistikleri** her 6 saatte bir çalışır ve hiçbir şey paylaşmaz. `insights.md` okunabilir tabloyu,
`insights_latest.json` son değerleri, `insights.jsonl` her gönderinin 24 saat, 72 saat ve 7 gündeki kalıcı ölçümünü tutar.
