# Öder Mimarlık — SEO / AEO / GEO / CRO Uygulama Notu

## Bu sürümde uygulananlar

- İngilizce, Bulgarca, Romence, Sırpça, Arnavutça, Yunanca, Boşnakça, Hırvatça, Makedonca, Slovence ve Karadağca rotalarına JavaScript beklemeden görünen yerel SEO giriş metni ve üç özgün soru-cevap eklendi.
- Her yerel rota için `WebPage` ve yerel `FAQPage` JSON-LD üretildi; `WebSite.inLanguage` ve Open Graph locale değerleri düzeltildi.
- Karşılıklı hreflang seti ülke bölge kodlarıyla güncellendi: `tr-TR`, `bg-BG`, `ro-RO`, `sr-RS`, `sr-ME`, `sq-AL`, `el-GR`, `bs-BA`, `hr-HR`, `mk-MK`, `sl-SI` ve `x-default`.
- Ticari niyetli landing sayfaları eklendi: ölçüye özel mobilya, showroom/mağaza, oturma odası/salon, çocuk odası ve ekstrem özel projeler.
- Yeni landing sayfalarının Service ve BreadcrumbList schema kayıtları, canonical ve OG bilgileri route’a özel hale getirildi.
- Dönüşüm olayları `dataLayer` ve mevcutsa `gtag` ile uyumlu olacak şekilde hazırlandı: `hero_cta_click`, `whatsapp_click`, `phone_click`, `email_click`, `form_start`, `generate_lead` (başarılı Formspree gönderimi), `form_error`, `cta_click`, `calculator_complete`, `calculator_add_to_project`, `language_select`, `country_select`, `project_gallery_open`.
- `prefers-reduced-motion` ve `Save-Data` durumunda autoplay hero video durduruluyor; poster görseli korunuyor.
- Görsel ve içerik blokları için mobil responsive stil eklendi.

## Harici hesap gerektiren kalan işlemler

- Google Search Console domain doğrulaması ve URL Inspection isteği.
- Bing Webmaster Tools doğrulaması ve sitemap gönderimi.
- Google Business Profile, Apple Business Connect, Armut.com ve Sahibinden.com hesaplarında NAP bilgisi/ilan yayınlama.
- ~~Formun `mailto` taslağı yerine gerçek endpointe geçirilmesi~~ — 12 Kasım 2026'da Formspree'ye bağlandı.
- Gerçek Analytics ölçümü için GA4/GTM ölçüm kimliği eklenmesi.

Bu maddeler, hesap girişi, doğrulama veya işletme adına veri işleme onayı gerektirdiği için statik GitHub Pages paketi içinde otomatik olarak uydurulmamıştır.

## 18 Kasım 2026 — Otomasyon turu 1

- Dil sayfalarındaki yanlış "e-posta taslağı" notu ve iç not kaldırıldı; BiH/HR/ME başlıkları ayrıştırıldı.
- `llms.txt`, sitemap `lastmod`, özel `404.html` eklendi.
- 11 hizmet sayfasına telefon CTA'sı, ilgili hizmetler bloğu, çalışma saatli alt bilgi ve olay takibi (`phone_click`, `whatsapp_click`, `email_click`, `cta_click`; `page_type=service`) eklendi.
- İşletme şemasına Instagram `sameAs` ve yazım varyantları eklendi.
- Dil sayfalarında KVKK onayı forma iletilmiyordu; düzeltildi. Ayrıntı: `OTOMASYON-DURUM.md`.

## 18 Kasım 2026 — Otomasyon turu 2 (zamanlanmış)

- 11 hizmet sayfasına sayfaya özgü "Hizmet ayrıntısı", "Teklif için" bölümleri, fayda satırı, +2 SSS ve FAQPage şeması eklendi (294–305 → 464–508 kelime).
- Dil sayfalarında Türkçe dışı tarayıcıda içerik İngilizceye dönüyordu; `script.js` otomatik dil geçişi yalnız `lang="tr"` sayfada çalışacak şekilde sınırlandı.
- Dil sayfalarında menü, hero CTA, 3 H2 ve 6 kart başlığı çevrildi; /me/ `lang` → `sr-ME`; adres tek biçime getirildi (posta kodu 34746). Ayrıntı: `OTOMASYON-DURUM.md`.

## 18 Kasım 2026 — Otomasyon turu 3 (elle başlatılan sınama)

- 68 büyük görsel için WebP kopyası; sayfa, galeri ve poster referansları WebP (orijinaller duruyor).
- Dil sayfalarında yanlış gizlilik notu düzeltildi; form, iletişim metni, 10 H2 ve sabit çubuk çevrildi.
- Hizmet sayfalarına sabit "Ara / WhatsApp" çubuğu eklendi. Ayrıntı: `OTOMASYON-DURUM.md`.

## 18 Kasım 2026 — Tur 4 (proje sohbetinden elle)

- Hizmet sayfalarında ortak KAPSAM ve ilk 3 SSS sayfaya özgü yazıldı; mobilya-dekorasyon sayfasının odağı ayrıştırıldı.
- 11 dil sayfasında kalan Türkçe (statik + betikle üretilen) çevrildi; `i18n/<dil>.js` eklendi; ana ve dil sayfalarında FAQPage görünür SSS ile eşlendi.
- Türkçe ana sayfanın Türkçe olmayan tarayıcıda İngilizceye dönmesi kaldırıldı. Ayrıntı: `OTOMASYON-DURUM.md`.

## 2026-11-19 — Kullanıcı kararları

- Müşteri adı tüm yayın içeriğinden kaldırıldı; video başlığı "Tekstil fuarı standı — ev tekstili ve perde teşhiri" oldu (videos.js, hizmet sayfası, VideoObject, video-sitemap.xml, i18n ×11).
- B2B bölümündeki Bauhaus/IKEA cümlesi 12 sayfadan kaldırıldı.
- İletişim formu: telefon zorunlu, e-posta isteğe bağlı (12 sayfa); e-posta boşsa mailto yedeğinde "Belirtilmedi" yazılıyor.
- GA4 rapor iş akışının pazartesi zamanlaması kapatıldı; workflow_dispatch korunuyor.

## 2026-11-26 — Görsel ve kurumsal görünüm düzeltmeleri (kullanıcı geri bildirimi)

- Logo yazısı: amblem + ince altın ayraç + geniş aralıklı "ÖDER" + tek satır "MİMARLIK VE MOBİLYA TASARIM" (ana sayfa ve 11 dil).
- Bireysel ev dekorasyonu ve 11 hizmet sayfasında yalnız yazı olan logo yerine aynı amblemli logo.
- Hizmetler bölümü: 6 kart → 11 hizmetin tamamı + görüşme kartı; her kart kendi hizmet sayfasına gidiyor. Yeni 4:5 kart görselleri (assets/portfolio/cards/), TV ekranlı görsel ve telefon filigranları çıkarıldı.
- Dil sayfalarında mevcut 6 hizmet kartının görselleri yenilendi (dil sayfalarına ait hizmet sayfası olmadığı için kartlar #iletisim'e gitmeye devam ediyor).
- Menü: "Mobilya Tasarım" artık Hizmetler ile aynı yere değil, mobilya detayları bölümüne gidiyor.
- Menüden bölüme geçişte başlığın üstündeki ~108 px boşluk ~40 px'e indirildi.
- "Tüm saha fotoğraflarını gör" küçük satırdan büyük, görselli, turuncu düğmeli çağrı alanına çevrildi.

## 2026-11-26 (2) — Sadeleştirme ve logo

- "Anında fiyat tahmini" (#maliyet) ve "Fotoğrafınızı yükleyin" (#foto-tasarim) bölümleri ana sayfa ve 11 dil sayfasından kaldırıldı (kullanıcı kararı). Laboratuvar çalışıyordu ama yalnız yüklenen fotoğrafı hazır bir metin ve 3 renkle gösteriyordu; gerçek tasarım üretmediği için kaldırıldı.
- İlgili SSS sorusu görünür SSS'den ve FAQPage şemasından birlikte çıkarıldı (5 soru, eşleşme korunuyor). llms.txt güncellendi.
- Menüde "Tasarım laboratuvarı" yerine "İletişim" (11 dilde çevrili).
- Logo yazısı: önceki stil daha baskın eski bir kurala takıldığı için canlıda değişmemişti; Cormorant Garamond serif, geniş harf aralığı, altın çizgili alt yazı ile yeniden yapıldı.
- script.js: fiyat hesaplayıcı kodu eleman yoksa çalışmayacak şekilde korumaya alındı.

## 2026-11-26 (3) — Haftalık otomasyon turu 6 (PR #8 dalına eklendi)

- Saha fotoğraf galerisi altyazı, alt ve aria metinleri 11 dilde çevrildi (`tx()` + `i18n/<dil>.js`, 101 anahtar); dil sayfalarında Türkçe altyazı 65 → 0.
- 11 dil sayfasında iki FAQPage bloğu tek blokta birleştirildi (22 → 11).
- /bs/ ve /me/ meta description ayrıştırıldı.
- script.js ve i18n sürüm parametreleri yenilendi (önbellek).

## 2026-11-26 (4) — Kurumsal logo, B2B bölümü, rehber/blog, hız (kullanıcı talebi)

- Logo: ÖDER GROUP kılavuzundaki İnşaat & Mimarlık alt marka logosu, yatay WebP (18 KB); 24 sayfada 36 yer. Şemaya `logo` eklendi (24 blok).
- B2B (#kurumsal, 12 sayfa): metin 12 → 18 px, maddeler görselden metne taşındı, 4 tıklanabilir görsel (b2b/kurumsal-1..4.webp, 39–54 KB), dönen "Kurumsal teklif" rozeti (forma gider, `data-b2b-cta`).
- /rehber/ (3) ve /blog/ (3) + iki ana sayfa: Article/BlogPosting, FAQPage, BreadcrumbList, "Kısa cevap" kutusu, içindekiler; sitemap 24 → 32; llms.txt; 11 hizmet sayfasından ve ana sayfa menüsünden iç link.
- Hız: Google Fonts CSS'i render'ı bloklamıyor (13 sayfa), hizmet sayfalarında kullanılmayan font kaldırıldı (11), kullanılmayan video preload kaldırıldı (12), Manrope ailesi kaldırıldı.
- Bing: IndexNow anahtar dosyası köke eklendi.

## 2026-11-27 — Balkan görünürlük altyapısı

- 11 ülke/dil hizmet sayfası (yerel H1/title/description, Service+FAQPage+BreadcrumbList, karşılıklı hreflang + x-default).
- 11 dil ana sayfası: title/description anahtar kelime + ülke; ülke sayfasına bağlantı.
- areaServed: 12 sayfada Country nesneleri (14 ülke).
- sitemap.xml: 32 → 43 URL; 288 hreflang alternatifi; llms.txt ülke sayfaları.
- Haftalık Balkan modülü OTOMASYON-DURUM.md'ye eklendi.

## 2026-12-02 — Logo ve video kapağı

- Yeni logo assets/logo/oder-yapi-mimarlik-mobilya-v2.webp (ÖDER | YAPI & MİMARLIK, altında & MOBİLYA; amblem korunarak) 43 dosyada (tüm HTML başlık/altbilgi + şema logo adresi, 11 ülke sayfası dahil). Küçük ekranlarda logo yüksekliği 42/36 px.
- Tekstil fuarı videosu: müşteri logosu görünen ilk kare yerine logosuz kapak (thumbs/magaza-bankosu-teshir-alani-kapak.jpg); ana sayfa galerisinde poster desteği (videos.js poster alanı), hizmet sayfası poster, VideoObject ve video-sitemap küçük resmi güncellendi.

## 2026-12-02 — Projeler/galeri fotoğraf temizliği

- 21 saha fotoğrafında telefon filigranı ("Galaxy A24", 1 adet "Redmi") alttan %12 kırpılarak kaldırıldı (serkan-004…023, 026; orijinaller originals/ altında korunuyor; galeride "büyük görsel" artık temiz sürümü açıyor).
- serkan-024: siyah ekran kenarları kırpıldı. serkan-060 (telefon ekran görüntüsü, tarayıcı arayüzü görünüyor) galeri listesinden çıkarıldı (dosya silinmedi). Galeri 65 → 64 fotoğraf.
- Projeler bölümü 2. kart: işçi montaj görseli yerine gerçek mutfak dolabı fotoğrafı (serkan-012), 12 sayfa.
- 2026-12-03: Tekstil fuarı videosu (magaza-bankosu-teshir-alani.mp4) müşteri logosu görünen bölümler çıkarılarak 71 sn → 24 sn kırpıldı; video-sitemap süresi güncellendi.
- 2026-12-07: Chrome lookalike uyarısı için /.well-known/assetlinks.json (lookalikes/allowlist) ve .nojekyll eklendi.
- 2026-12-08: Dil menüsüne translate="no" eklendi (Chrome çevirisi BG etiketini EN'ye çeviriyordu).
- 2026-12-08: track() artık gtag çağırmıyor; oder_* olayları yalnız GTM etiketiyle GA4'e (G-0W7TC2R0W5) gidiyor (çift sayım giderildi).
- 2026-12-08: Hız + erişilebilirlik: video galerisi preload="none" + kapak; LCP görseli preload; galeri/proje fotoğrafları 480/960 webp srcset (65 foto 5,9 MB → 1,2 MB); turuncu #a9532f (beyaz 5,3:1); dokunma hedefleri ≥44 px; /hizmetler/ liste sayfası (ItemList + Breadcrumb) ve sitemap; 31 alt sayfada doğrudan gtag çağrısı kaldırıldı.
- 2026-12-09: Fuar standı görünürlüğü: TR fuar sayfası başlık "…İstanbul", açıklama 150+ karakter, hreflang kümesi (tr + 11 dil), "İstanbul'daki fuarlar için özel üretim stand" bölümü, sayfa içi teklif formu (Formspree), logosuz fuar görseli. 11 dilde yeni fuar standı sayfası (en/bg/ro/sr/sq/el/bs/hr/mk/sl/me; Service+FAQ+Breadcrumb+VideoObject şeması, form, WhatsApp). Dil ana sayfalarındaki fuar kartı yerel sayfaya, dil iç mimarlık sayfalarına bağlantı. Ana sayfa başlığı "Öder Mimarlık | İç Mimarlık, Özel Mobilya ve Fuar Standı"; marka alternateName genişletildi. 7 hizmet sayfasında meta açıklama 140–159 karaktere çıkarıldı. IndexNow anahtar dosyası eklendi.
- 2026-12-09: Ana sayfa fuar standı ve tekstil fuarı kartlarındaki müşteri logolu görseller (Arslanlı, D&C) logosuz görsellerle değiştirildi (Ümit onayı 9 Ara 17:13).
- 2026-12-03 (otomasyon tur 7): Dil sayfalarında VideoObject yerel dile çevrildi; ülke sayfası title/description uzunlukları; 11 ülke sayfasına mobil sabit CTA; Balkan 1. hafta /bg/ blog çevirisi.
- 2026-12-10 (otomasyon tur 8): Balkan 2. hafta /el/epipla-kata-paraggelia-i-etoima-epipla/ (tr ↔ bg ↔ el hreflang); bs/hr/me fuar sayfalarında ayrışan title/description; TR ve sl fuar açıklaması ≤160; 404 meta description; llms.txt'ye 11 dil fuar sayfası (sitemap kapsaması 57/57).
- 2026-12-17 (otomasyon tur 9): Regresyon 0 (57 sayfa). Balkan 3. hafta /ro/ghid-alegerea-dulapurilor-de-bucatarie/ (/rehber/mutfak-dolabi-secimi/ çevirisi; tr ↔ ro hreflang; ro ülke + dil ana sayfasından iç link; sitemap 58; llms.txt 58/58).
- 2026-12-18: Fuar standı formlarında yanıt süresi sözü (TR "24 saat", 11 dilde "bir iş günü") süre içermeyen cümleyle değiştirildi (12 sayfa + scripts/stand_i18n.py); form alanları kullanıcı kararıyla aynı kaldı (e-posta zorunlu, telefon isteğe bağlı).
- 2026-12-18: 12 fuar standı formuna zorunlu KVKK onay kutusu (`kvkk_consent=accepted`, ana sayfa formlarındaki onaylı metin; scripts/build_stand_pages.py da güncellendi).
- 2026-12-24 (otomasyon tur 10): Regresyon 0 (73 sayfa). /rehber/ ↔ /en/guides/ hreflang karşılıklı; 7 TR↔EN rehberde x-default (build_articles.py da ekliyor); 9 URL'ye sitemap hreflang alternatifi (TR fuar standı kümesi dahil); 3 EN description ≤160; Balkan 4. hafta /sr/vodic-za-pripremu-sajamskog-standa/ (tr ↔ sr; sitemap 74; llms.txt 74/74).
- 2026-12-26 (otomasyon tur 11): Regresyon 0 (74 sayfa). Balkan 5. hafta /hr/odabir-podnih-obloga/ (/blog/zemin-kaplamasi-secimi/ çevirisi; tr ↔ hr hreflang; hr ülke + dil ana sayfasından iç link; sitemap 75; llms.txt 75/75).
- 2026-12-31 (otomasyon tur 12): Regresyon 0 (84 sayfa). KRİTİK düzeltildi: 12 ana/dil sayfasında srcset'te olmayan serkan-025-960.webp (→ mevcut 736w WebP). 11 dil ana sayfasında WhatsApp hazır mesajı yerel dile (Türkçe 22 → 0). bg/ro/sr/hr rehber hub'larına Open Graph ve ayırt edici title; ro rehber description 149; fuar kuralları kümesinde 6 URL sitemap alternatifi (build_articles.py da yazıyor); /hu/ sayfasına EN ülke sayfasından bağlantı. Balkan 6. hafta /sl/dekoracija-majhnega-doma/ (/blog/kucuk-ev-dekorasyonu/ çevirisi; tr ↔ sl hreflang; sitemap 85; llms.txt 85/85).
