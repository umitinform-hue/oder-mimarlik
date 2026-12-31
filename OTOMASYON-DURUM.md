# Öder Mimarlık — Otomasyon Durumu (SEO / AIO / CRO)

Son doğrulama tarihi: 31 Aralık 2026 (tur 12, zamanlanmış görev)
Kaynak depo: umitinform-hue/oder-mimarlik (yayın: GitHub Pages, `main`)

## Durum

| Alan | 16 Kas | 18 Kas | 18 Kas (tur 2) | Not |
|---|---|---|---|---|
| SEO teknik | İyi | İyi | İyi | Dil sayfalarının İngilizceye dönmesi düzeltildi; lang sr-ME; NAP tek biçim |
| SEO içerik-otorite | Zayıf | Zayıf | Orta− | Hizmet sayfaları 294–305 → 464–508 kelime; dış profil/yorum yok |
| AIO | Orta | Orta+ | Orta+ | 11 FAQPage; adreste posta kodu; GBP/yorum yok |
| CRO | Orta | Orta+ | Orta+ | Hizmet sayfalarında fayda satırı ve ikinci CTA; mobil sabit CTA yok |

Tur 3 (18 Kas 19:22): SEO teknik İyi; içerik Orta−; AIO Orta+; CRO İyi− (hizmet sayfalarında sabit CTA, dil sayfası formu kendi dilinde).

Tur 4 (18 Kas 23:30): SEO teknik İyi; içerik Orta (hizmet sayfaları ayrıştı, 11 dil sayfası çevrildi); AIO İyi− (tüm FAQPage = görünür SSS); CRO İyi−. Açık KRİTİK: 0.

Tur 5 (19 Kas, zamanlanmış): SEO teknik İyi; içerik Orta; AIO İyi− → İyi− (bireysel ev sayfası FAQPage eşlendi); CRO İyi−. Açık KRİTİK: 0. Regresyon: 0. PR #5 (kullanıcı kararları; script.js, i18n, 12 ana/dil sayfası, iş akışı) açık; bu tur o dosyalara dokunmadı.

Tur 6 (26 Kas, zamanlanmış): SEO teknik İyi; içerik Orta; AIO İyi− → İyi (dil sayfalarında tek FAQPage); CRO İyi−. Açık KRİTİK: 0. Regresyon: 0 (24 URL, canonical/sitemap/H1/JSON-LD/NAP/FAQ eşleşmesi). Açık otomasyon/ PR'ı #8 (sadeleştirme, kullanıcı tasarım kararı) olduğu için yeni PR açılmadı; düzeltmeler #8 dalına eklendi. #8 başka oturumun commit'lerini içerdiği ve TASARIM KURALI kullanıcı değerlendirmesi istediği için otomasyon birleştirmedi.

Tur 7 (3 Ara, zamanlanmış): SEO teknik İyi; içerik Orta; AIO İyi; CRO İyi− → İyi (ülke sayfalarında sabit CTA). Açık KRİTİK: 0. Regresyon: 0 (44 sayfa; canonical, sitemap, H1, JSON-LD, NAP, FAQ eşleşmesi, hreflang, kvkk_consent 12/12, Formspree 1, GTM 23/23, kaldırılan bölümler geri gelmedi). PR #14 (tasarım v2) birleşmiş ve yayında (deploy 302e8d5 başarılı). Açık PR #15 (otomasyon/video-kirpma-2026-12-03, başka oturum; SEO-ACTION-LOG.md + video-sitemap.xml + video) bu turun işi değil: o dosyalara dokunulmadı, PR'a commit eklenmedi; bu turun kaydı yalnız bu dosyada. Canlı içerik WebFetch izni verilmediği için DOĞRULANAMADI.

Tur 8 (10 Ara, zamanlanmış): SEO teknik İyi; içerik Orta; AIO İyi; CRO İyi−. Açık KRİTİK: 0. Regresyon: 0 (57 sayfa; canonical, sitemap 57/57, H1, JSON-LD, NAP, FAQ eşleşmesi, hreflang karşılıklılığı, GTM 57/57, kvkk_consent 12/12 ana/dil sayfası). 3–9 Ara arasında başka oturumların PR #15–#24'ü birleşti (11 dilde fuar standı sayfası, /hizmetler/, GA4 tek olay yolu vb.); açık PR yoktu. Bu turun dalı: `otomasyon/seo-aio-cro-2026-12-10`.

Tur 9 (17 Ara, zamanlanmış): SEO teknik İyi; içerik Orta; AIO İyi; CRO İyi−. Açık KRİTİK: 0. Regresyon: 0 (57 sayfa main'de; canonical, sitemap 57/57, H1, title/description uzunluk ve tekillik, JSON-LD 220 blok, NAP, FAQ eşleşmesi 54 FAQPage, hreflang karşılıklılığı + sitemap alternatifleri, GTM 57/57, kvkk_consent 12/12, Formspree script.js'te 1, llms.txt 57/57, kırık iç link 0, 150 KB+ görsel referansı 0; Balkan: 11/11 ülke sayfası dil ana sayfasından bağlı + Service areaServed). PR #25 10 Ara'da birleşti, deploy 8c5cbda success. Açık PR yoktu. Bu turun dalı: `otomasyon/seo-aio-cro-2026-12-17`.

Tur 10 (24 Ara, zamanlanmış): SEO teknik İyi; içerik Orta → Orta+ (17–23 Ara arasında başka oturumların PR #27–#32'si: showroom projelendirme, 6 rehber/blog, 2 Balkan/Avrupa yazısı, 2 fuar/ATA rehberi, /en/guides/ + 4 EN rehber; sitemap 58 → 73); AIO İyi; CRO İyi−. Açık KRİTİK: 0. Regresyon (eski bulgu geri gelmedi): 0 — 73 sayfa main'de; canonical, sitemap 73/73, H1, JSON-LD, NAP, FAQ eşleşmesi, GTM 73/73, kvkk_consent (12 ana/dil + 12 fuar + showroom), Formspree script.js'te 1, llms.txt 73/73, kırık iç link 0, aynı title/description 0. Yeni sayfalardan gelen UYARI'lar (hreflang/x-default/sitemap alternatifi/description) bu turda düzeltildi. Açık PR yoktu. Bu turun dalı: `otomasyon/seo-aio-cro-2026-12-24`.

Tur 11 (26 Ara, zamanlanmış; elle tetiklendi): SEO teknik İyi; içerik Orta+; AIO İyi; CRO İyi−. Açık KRİTİK: 0. Regresyon: 0 — 74 sayfa main'de (sitemap 74/74, canonical, H1, title/description uzunluk ve tekillik, JSON-LD, NAP, FAQ eşleşmesi, hreflang karşılıklılığı + HTML↔sitemap alternatifleri, x-default, GTM 74/74, Formspree script.js'te 1, llms.txt 74/74, kırık iç link 0, alt eksik 0, 150 KB+ img referansı 0). PR #33 24 Ara'da birleşti (deploy c5a87c7); /sr/ çeviri sayfası canlıda WebFetch ile doğrulandı (H1, telefon, WhatsApp, 3 SSS). Açık PR yoktu. Bu turun dalı: `otomasyon/seo-aio-cro-2026-12-26`.

Tur 12 (31 Ara, zamanlanmış): SEO teknik İyi; içerik Orta+; AIO İyi; CRO İyi−. Açık KRİTİK: 1 bulundu ve bu turda düzeltildi (bölge görseli srcset'inde olmayan `serkan-025-960.webp`; 8 Ara PR #21'den beri 12 ana/dil sayfasında masaüstü/yüksek DPR'de kırık görsel — önceki turların kırık link testi srcset'i taramıyordu). Eski bulguların regresyonu: 0 — 84 sayfa main'de (sitemap 84/84, canonical, H1, JSON-LD 292 blok, NAP, FAQ eşleşmesi 76 FAQPage, hreflang karşılıklılığı, GTM 84/84, Formspree script.js'te 1, llms.txt 84/84, alt eksik 0, 150 KB+ img 0). 26–30 Ara arasında başka oturumların PR #36 (fuar kuralları rehberi bg/ro/sr/hr + 4 hub), #37 (IndexNow GitHub Actions), #39 (/hu/ Macarca sayfa) birleşti; bunlardan gelen UYARI'lar (4 hub'da og yok, hr↔sr aynı title, ro description 166, 6 URL sitemap alternatifi eksik, /hu/ görünür iç linksiz) bu turda düzeltildi. Açık PR yoktu. Bu turun dalı: `otomasyon/seo-aio-cro-2026-12-31`.

## TAMAMLANDI

| # | Bulgu | Tur / dal | Önce → sonra |
|---|---|---|---|
| 1 | Dil sayfalarında "Form gönderimi e-posta taslağı açar" yanlış notu | 18 Kas, `otomasyon/seo-aio-cro-2026-11-18` | 11 → 0 geçiş |
| 1b | /en/ ve diğer dil sayfalarında "Mustafa klasöründeki…" iç notu | aynı | 11 → 0 geçiş |
| 2 | /llms.txt yok | aynı | 404 → dosya var |
| 3 | sitemap.xml lastmod yok | aynı | 0/24 → 24/24 |
| 4a | Hizmet sayfalarında tel: bağlantısı yok | aynı | 11 sayfada 0 → 3 |
| 4b | Hizmet sayfaları arası iç link yok | aynı | 0 → 5 (+ev sayfalarında bireysel ev) |
| 4c | Hizmet sayfalarında dönüşüm olayı yok | aynı | 0 → phone/whatsapp/email/cta_click |
| 5a | sameAs yok | aynı | 0 → 25 şema bloğu (Instagram) |
| 5b | Görünür çalışma saati yok | aynı | 0 → 24 sayfa (13 ana/dil/ev + 11 hizmet) |
| 7 | /bs/, /hr/, /me/ aynı title | aynı | 3 aynı → 3 farklı |
| 8 | SEO-ACTION-LOG.md `form_submit` diyordu, kod `generate_lead` | aynı | belge koda uyduruldu |
| 10a | Özel 404 sayfası yok | aynı | eklendi (noindex) |
| — | Dil sayfalarında KVKK onay kutusunun name alanı yoktu; Formspree'ye `kvkk_consent=not_accepted` gidiyordu | aynı | 1/12 → 12/12 sayfa |
| — | Formspree hatasında olmayan "e-posta taslağı"na yönlendiren mesaj | aynı | düzeltildi + `form_error` olayı |

| 9 | İnce hizmet sayfaları | 18 Kas tur 2, `otomasyon/seo-aio-cro-2026-11-18b` | 294–305 → 464–508 kelime; SSS 3 → 5; FAQPage 0 → 11; fayda satırı 0 → 11 |
| — | "teşhir/depoma" yazım hatası | aynı | 11 → 0 |
| — | Dil sayfalarında Türkçe dışı tarayıcıda (Googlebot dahil) hero İngilizceye dönüyor, `lang="en"` oluyordu (script.js otomatik dil geçişi) | aynı | 11 sayfa → 0 (Playwright, en-US) |
| 2 (kısmi) | Dil sayfalarında Türkçe menü, hero CTA, 3 H2, 6 kart başlığı | aynı | 11 × 16 = 176 öğe çevrildi (locale-content.js değerleri) |
| 5 | /me/ `lang="me"` | aynı | 13 → 0 (`sr-ME`) |
| — | Adres iki farklı biçimde, posta kodu yok | aynı | görünür 12 + şema 25 + .md 2 tek biçime; postalCode 0 → 25 |

| 3 | 150 KB üstü görseller | 18 Kas tur 3, `otomasyon/seo-aio-cro-2026-11-18c` | 68 WebP kopyası; 14735 → 6351 KB; img src 168 + galeri 65 + poster 23 referans WebP; ana sayfa görsel aktarımı (390 px, kaydırmalı) 3075 → 1882 KB; hizmet sayfası 251 → 133 KB |
| — | photos.js alt alanında iç not "Serkan klasöründen…" | aynı | 65 → 0 |
| — | Dil sayfalarında yanlış gizlilik notu ("e-posta taslağı… yayına almadan önce doğrulanmalıdır") — 18 Kas tur 1'de kaçmıştı | aynı | 11 → 0 |
| 2 (kısmi) | Dil sayfalarında form, iletişim metni, 10 H2, sabit çubuk | aynı | 11 × 26 = 286 öğe; Türkçe görünür parça (bg) 228 → 201 |
| 4 | Hizmet sayfalarında mobil sabit CTA yok | aynı | 0 → 11 |

| — | Hizmet sayfalarında ortak KAPSAM bölümü ve ilk 3 SSS | 18 Kas tur 4, `otomasyon/seo-aio-cro-2026-11-18d` | KAPSAM 1 ortak → 11 benzersiz; ilk 3 SSS 11 aynı → 33 benzersiz soru; FAQPage görünürden yeniden üretildi |
| — | "Ölçüye özel mobilya" ↔ "mobilya ve dekorasyon" anahtar kelime çakışması | aynı | /hizmetler/mobilya-dekorasyon/ title/H1/description/keywords/şema "Mobilya ve Dekorasyon Tasarımı"; eski ad 9 geçiş → 0 |
| 1 | Dil sayfalarında kalan Türkçe (statik) | aynı | sayfa başına 259–260 parça → 0 (11 dil); ülke adları ICU; korunanlar: logo, dil adları, adres, marka, B2B cümlesi |
| — | Dil sayfalarında betiğin ürettiği Türkçe (ilham kartları, videolar, hesaplayıcı notu, form mesajları, menü) | aynı | açılışta görünen Türkçe satır 27 → 0 (Playwright bg/el/me/en); yeni `i18n/<dil>.js` |
| — | Dil sayfalarında FAQPage Türkçe 3 soru, görünürde 6 | aynı | 11 sayfa → görünür 6 SSS ile birebir, inLanguage sayfa dili |
| — | Ana sayfa FAQPage 3 soru, görünürde 6 farklı | aynı | görünür 6 SSS ile birebir |
| — | **Türkçe ana sayfa Türkçe olmayan tarayıcıda (Googlebot dahil) İngilizceye dönüyordu** | aynı | en-US/de-DE'de lang=en → lang=tr (Playwright); menüden seçim çalışıyor |
| — | Video `uploadDate` saat dilimi (Search Console 26 Eki uyarısı) | doğrulandı, değişiklik gerekmedi | 18 blok `+03:00` ile |
| — | /bireysel-ev-dekorasyonu/ FAQPage görünür SSS ile uyuşmuyordu; ince içerik; hizmet sayfalarına iç link yok; adres kısaltılmış | 19 Kas tur 5, `otomasyon/seo-aio-cro-2026-11-19` | FAQPage = görünür 2/4 → 5/5; kelime (BS4, main) 373 → 468; hizmet iç linki 0 → 6; fayda satırı 0 → 1; tam adres 0 → 1 |
| — | BEKLEYEN 1: saha fotoğraf galerisi altyazı/alt/aria metinleri dil sayfalarında Türkçe | 26 Kas tur 6, PR #8 dalı (`otomasyon/sade-ana-sayfa-2026-11-26`) | Playwright (en-US): Türkçe altyazı 65 → 0, alt 65 → 0, aria 65 → 0 (11 dil); 101 anahtar × 11 `i18n/<dil>.js`; Türkçe sayfa değişmedi |
| — | 11 dil sayfasında iki FAQPage bloğu (`data-source="localized-faq"`) | aynı | blok 22 → 11; sorular görünür SSS'de 7–8/7–8 |
| — | /bs/ ve /me/ aynı meta description | aynı | aynı açıklama 2 → 0 |
| — | BEKLEYEN 6: dil sayfalarında VideoObject `name`/`description` Türkçe | 3 Ara tur 7, `otomasyon/seo-aio-cro-2026-12-03` | Türkçe 11/11 → 0/11; `inLanguage` 0 → 11 |
| — | Ülke sayfalarında title >75 (bs, el, sq) ve description >160 (bs, el, hr, ro, sq, en ülke, /en/) | aynı | title 76–78 → 69–75; description 167–196 → 146–160; aynı açıklama 0 (ülke ↔ dil ana sayfası ayrıştı) |
| — | 11 ülke/dil hizmet sayfasında mobil sabit CTA yok | aynı | 0 → 11 (ara + yerel WhatsApp mesajı; Playwright 390 px fixed, taşma yok, JS hatası 0) |
| — | Balkan modülü 1. hafta (bg) | aynı | /bg/mebeli-po-porachka-ili-gotovi-mebeli/ (blog asıl yazısının çevirisi); sitemap 43 → 44; hreflang tr-TR ↔ bg-BG + x-default; bg ülke ve dil ana sayfasından iç link 0 → 2; llms.txt |
| — | BEKLEYEN 5 (hizmet sayfası video etiketleri) | 19 Kas tur 5, kare çıkarımıyla kontrol | 3 videodan 6 kare: ışıklı ahşap raf/niş/gardırop; etiketler videos.js kataloğuyla uyumlu; videonun sayfa konusuyla ilgisi içerik kararı, değişiklik yapılmadı |

| — | Balkan modülü 2. hafta (el) | 10 Ara tur 8, `otomasyon/seo-aio-cro-2026-12-10` | /el/epipla-kata-paraggelia-i-etoima-epipla/ (blog asıl yazısının çevirisi); sitemap 56 → 57; hreflang kümesi tr ↔ bg ↔ el + x-default (3 sayfa karşılıklı); el ülke ve dil ana sayfasından iç link 0 → 2; llms.txt |
| — | bs/hr/me fuar sayfalarında aynı title ve description | aynı | aynı title 3 → 0, aynı description 3 → 0 (ülke adı eklendi: BiH / Hrvatska / Crna Gora); title 64–70 |
| — | description >160: TR fuar (169), sl fuar (165) | aynı | 158 ve 141 |
| — | BEKLEYEN 7: 404.html meta description yok | aynı | 0 → 1 |
| — | llms.txt sitemap kapsaması (11 dil fuar sayfası tek satırda adressiz) | aynı | 46/56 → 57/57 URL |
| — | BEKLEYEN 8: SEO-ACTION-LOG.md tur 7–8 kaydı (PR #15 5 Ara'da birleşti) | aynı | eklendi |
| — | BEKLEYEN 10: fuar formlarında yanıt süresi sözü ("24 saat", "bir iş günü") | 18 Ara, `otomasyon/fuar-form-yanit-suresi-2026-12-18` | süre iddiası 12 → 0 sayfa; üretici betikte 11 → 0 |
| — | Fuar standı formlarında KVKK onay kutusu yok | 18 Ara, `otomasyon/fuar-form-kvkk-2026-12-18` | kvkk_consent 0/12 → 12/12 form; Playwright 24/24 (390 + 1366 px): işaretsiz gönderilemiyor, işaretliyken `accepted` gidiyor, taşma yok, JS hatası 0 |
| — | /rehber/ ↔ /en/guides/ hreflang karşılıklı değildi; 7 TR↔EN rehber sayfasında x-default yoktu (PR #31–#32 ile gelmişti) | 24 Ara tur 10, `otomasyon/seo-aio-cro-2026-12-24` | karşılıksız 1 → 0; x-default eksik 7 → 0; scripts/build_articles.py artık x-default ekliyor (üretici çıktısı = dosyalar) |
| — | HTML hreflang'ı olup sitemap'te xhtml:link alternatifi olmayan URL (TR fuar standı 9 Ara'dan beri + 8 yeni rehber URL'si) | aynı | 9 → 0 |
| — | /en/guides/ ve 2 EN rehberde description >160 | aynı | 164–168 → 143–154 (sayfa, og, Article, hub kartı, llms.txt, üretici veri) |
| — | Balkan modülü 4. hafta (sr) | aynı | /sr/vodic-za-pripremu-sajamskog-standa/ (/rehber/fuar-standi-hazirlik/ çevirisi); sitemap 73 → 74; hreflang tr-TR ↔ sr-RS + x-default (TR rehberde 0 → 3); sr ülke ve dil ana sayfasından iç link 0 → 2; llms.txt 74/74 |
| — | Balkan modülü 5. hafta (hr) | 26 Ara tur 11, `otomasyon/seo-aio-cro-2026-12-26` | /hr/odabir-podnih-obloga/ (/blog/zemin-kaplamasi-secimi/ çevirisi); sitemap 74 → 75; hreflang tr-TR ↔ hr-HR + x-default (TR blogda 0 → 3); hr ülke ve dil ana sayfasından iç link 0 → 2; llms.txt 75/75 |
| — | KRİTİK: bölge görseli srcset'inde olmayan 960w dosyası (serkan-025-960.webp, kaynak 736 px) | 31 Ara tur 12, `otomasyon/seo-aio-cro-2026-12-31` | referans 12 → 0 (mevcut 736w WebP); Playwright 1366 px DPR2: main BROKEN + 2×404 → dal yüklendi, 404 0 |
| — | 11 dil ana sayfasında WhatsApp hazır mesajı Türkçe | aynı | Türkçe hazır mesaj 22 → 0 (her dilde yerel mesaj) |
| — | bg/ro/sr/hr rehber hub'larında Open Graph yok; hr ↔ sr aynı title | aynı | og eksik 4 → 0; aynı title 2 → 0 |
| — | ro fuar kuralları rehberi description 166 | aynı | 149 (sayfa, hub kartı, llms.txt, üretici veri) |
| — | 7 dilli fuar kuralları kümesinde sitemap alternatifi HTML ile uyuşmuyor | aynı | 6 → 0; build_articles.py yeni girdilere alternatif yazıyor (geçici kopyada doğrulandı) |
| — | /hu/ görünür iç bağlantısız (yalnız hreflang) | aynı | 0 → 1 (EN ülke sayfası altbilgisi) |
| — | Balkan modülü 6. hafta (sl) | aynı | /sl/dekoracija-majhnega-doma/ (/blog/kucuk-ev-dekorasyonu/ çevirisi); sitemap 84 → 85; hreflang tr-TR ↔ sl-SI + x-default (TR blogda 0 → 3); sl ülke ve dil ana sayfasından iç link 0 → 2; llms.txt 85/85 |
| — | Balkan modülü 3. hafta (ro) | 17 Ara tur 9, `otomasyon/seo-aio-cro-2026-12-17` | /ro/ghid-alegerea-dulapurilor-de-bucatarie/ (/rehber/mutfak-dolabi-secimi/ çevirisi); sitemap 57 → 58; hreflang tr-TR ↔ ro-RO + x-default (TR rehberde hreflang 0 → 3); ro ülke ve dil ana sayfasından iç link 0 → 2; llms.txt 57/57 → 58/58 |

## BALKAN GÖRÜNÜRLÜK PLANI (27.11.2026, Ümit'in talebi: "sitenin ilgili dilleri olan Balkan ülkelerinde görünmesini sağlayacak sistem")

Kurulan altyapı (otomasyon/balkan-gorunurluk-2026-11-27):
- 11 ülke/dil hizmet sayfası: /en/interior-design-furniture/, /bg/interioren-dizain-mebeli/, /ro/design-interior-mobilier/, /sr/enterijer-namestaj/, /sq/dizajn-interieri-mobilje/, /el/esoteriki-diakosmisi-epipla/, /bs/enterijer-namjestaj/, /hr/dizajn-interijera-namjestaj/, /mk/enterier-mebel/, /sl/notranje-oblikovanje-pohistvo/, /me/enterijer-namjestaj/ — yerel dilde H1/title/description ülke adıyla; Service (areaServed ülke) + FAQPage + BreadcrumbList; aralarında karşılıklı hreflang + x-default (en).
- 11 dil ana sayfasında title/description anahtar kelime + ülke; hizmetler bölümünden ülke sayfasına bağlantı.
- Şemada areaServed: Türkçe düz metin → İngilizce Country nesneleri (14 ülke).
- sitemap.xml: dil ana sayfaları ve ülke sayfaları için xhtml:link hreflang alternatifleri.
- llms.txt: ülke sayfaları listesi.
- İçerik kaynakları: yalnız sitede zaten olan iddialar (Türkiye ve Avrupa talepleri değerlendirilir; çalışma biçimi ilk görüşmede netleşir). Ülkede ofis, ekip, montaj garantisi, süre, fiyat YAZILMAZ.

Haftalık Balkan modülü (zamanlanmış görev her turda uygular):
1. Regresyon: 11 ülke sayfası + 11 dil ana sayfası — hreflang karşılıklılığı, canonical, title/description dilinde ve ülke adı içeriyor, sitemap alternatifleri, ülke sayfası bağlantısı ana sayfada.
2. Haftanın dili (sıra: bg → el → ro → sr → hr → sl → sq → mk → bs → me → en, sonra başa dön): o dile bir rehber/blog yazısının çevirisini ekle (/<dil>/<yerel-slug>/; Türkçe asıl yazıyla karşılıklı hreflang; Article + FAQPage; ülke sayfasından ve dil ana sayfasından iç link; sitemap + llms.txt). Çeviri asıl metne sadık; yeni iddia yok.
3. Görünürlük gözlemi: WebSearch ile haftanın dilinde 2 sorgu (ör. "интериорен дизайн мебели по поръчка", "εσωτερική αρχιτεκτονική έπιπλα κατά παραγγελία"); odermimarlik.com çıktı mı not et (arama aracının ABD tabanlı olduğunu belirt).
4. Search Console / Bing: otomasyon işi (aşağıdaki "Search Console ve IndexNow" bölümü). Kullanıcıdan yalnız ülkelerde gerçek iş ortağı/proje/yorum varsa bilgi.

Yayınlananlar: bg (3 Ara, /bg/mebeli-po-porachka-ili-gotovi-mebeli/); el (10 Ara, /el/epipla-kata-paraggelia-i-etoima-epipla/); ro (17 Ara, /ro/ghid-alegerea-dulapurilor-de-bucatarie/); sr (24 Ara, /sr/vodic-za-pripremu-sajamskog-standa/); hr (26 Ara, /hr/odabir-podnih-obloga/); sl (31 Ara, /sl/dekoracija-majhnega-doma/).

Sıradaki yayın: 7. hafta sq (öneri: /blog/olcuye-ozel-mobilya-mi-hazir-mobilya-mi/ veya /rehber/magaza-showroom-teshir-planlama/ çevirisi; sq-AL).

Not: /hu/ (Macarca, 30 Ara, başka oturum) planın 11 dil sırasında yok; regresyon sayımına dahil, haftalık çeviri sırasına eklenmedi (kullanıcı isterse eklenir).

## Search Console ve IndexNow (26.12.2026, Ümit: "bunların hepsini sen yapacaksın")

- Mülk VAR: `https://odermimarlik.com/` URL ön eki mülkü 25 Eki 2026'da umitoder@odergroup.com.tr hesabında HTML dosyasıyla doğrulandı; sitemap.xml (o gün 23 sayfa) ve video-sitemap.xml "Başarılı" (INTEGRATION-PERFORMANCE-AUDIT-2026-10-25.md). Yeni mülk açılmaz; kullanıcıdan "mülk açın" istenmez.
- Riskli olan Search Console değil, Öder Mimarlık için ayrı Google İşletme Profili açmaktır (mükerrer profil; GBP-ODER-MIMARLIK-BAGIMSIZ-MARKA-PLANI.md). Ayrı profil açılmaz; paylaşımlar ÖDER GROUP profilinden (kullanıcı kararı).
- Her turun işi (otomasyon yapar): araç varsa (Search Console bağlantısı veya kullanıcının Google oturumu açık tarayıcı) sitemap.xml ve video-sitemap.xml yeniden gönderilir; "Sayfalar" raporundan dizine eklenen / eklenmeyen sayısı ve nedenleri okunup rapora yazılır; yeni sayfalar için URL denetimi. Yalnız okuma ve sitemap gönderimi; mülk ayarı, kullanıcı/izin, kaldırma isteği değiştirilmez.
- IndexNow (Bing/Yandex): anahtar dosyası kökte (`4ef9e5406a671a56bb9318b1c82d6195.txt`). Sitemap'teki tüm URL'ler (ve değişenler) api.indexnow.org'a POST edilir. 26 Ara: oturumun ağ ayarı api.indexnow.org'u engelledi (HTTP 403, connect_rejected) → yapılamadı.
- 31 Ara: IndexNow GitHub Actions iş akışı (PR #37) çalışıyor: 26 Ara ve 30 Ara yayınlarında 2/2 başarılı; 30 Ara günlüğü "IndexNow: 12 adres gönderildi, HTTP 200". Otomasyon oturumunun ağ engeli artık önemli değil.
- 26 Ara durumu: zamanlanmış görev bulutta, tarayıcı ve Search Console bağlantısı yok → sitemap yeniden gönderimi ve dizin kontrolü DOĞRULANAMADI. Engeli kaldıracak tek kullanıcı adımı raporda yazılır (bkz. Sizden gereken).

## TASARIM KURALI (26.11.2026, kullanıcı kararı)

Gerekirse site tasarımı komple değiştirilebilir; ancak Google görünürlüğü korunacak:
- Sayfa adresleri (URL) değişmez; değişmesi zorunluysa 301 yönlendirmesi olmadan yayına alınmaz.
- Görünür metin, H1/H2 başlıkları, SSS ve hizmet metinleri silinmez (yalnız iyileştirilir).
- title, meta description, canonical, hreflang, JSON-LD, sitemap, robots.txt, GTM ve Formspree korunur.
- Yeni tasarım daha yavaş olamaz; mobil uyum ve JavaScript'siz okunabilirlik korunur.
- Sıra: PR #7 birleşir → kullanıcı canlıda değerlendirir → gerekirse önce ana sayfa taslağı, kullanıcı onayı, sonra yayın. Her adımda test.py + tarayıcı kontrolü.

## BEKLEYEN (öncelik sırasıyla)

1. **ÇÖZÜLDÜ (26.11.2026, PR #8 dalında; birleşme bekliyor) – Saha fotoğraf galerisi çevirisi.** Konsept panosu (fotoğraf laboratuvarı) PR #8 ile kaldırılıyor; birleşmezse panonun ara mesajları yeniden BEKLEYEN olur.
6. **ÇÖZÜLDÜ (03.12.2026) – Dil sayfalarında VideoObject açıklaması Türkçe.**
7. **ÇÖZÜLDÜ (10.12.2026) – 404.html meta description.** (og yok; noindex, gerek görülmedi)
8. **ÇÖZÜLDÜ (10.12.2026) – SEO-ACTION-LOG.md tur 7–8 kaydı.**
9. **ÇÖZÜLDÜ (18.12.2026) – 12 fuar standı formu:** Ümit: "telefon isteğe bağlı, e-posta zorunlu" (formlar böyle kaldı) ve "kutu eklensin" → KVKK onay kutusu (`kvkk_consent`, zorunlu) 12/12 forma eklendi; metin her dilin ana sayfa formundaki onaylı metin, bağlantı ana sayfadaki #gizlilik notuna.
10. **ÇÖZÜLDÜ (18.12.2026) – Fuar formlarında yanıt süresi iddiası:** Ümit kararı otomasyona bıraktı; süre içermeyen cümleye çevrildi ("size e-posta veya telefonla dönüş yapılır" ve 11 dilde karşılığı). 12/12 sayfa + scripts/stand_i18n.py.
2. **ÇÖZÜLDÜ (19.11.2026) – Formlar**: telefon zorunlu, e-posta isteğe bağlı (kullanıcı kararı; ana sayfa + 11 dil).
3. **UYARI – Büyük kaynak logolar** (assets/logo/*-source.png, 1,7–1,9 MB) hiçbir sayfada kullanılmıyor; silme yasak, dokunulmadı.
4. **BİLGİ – `locale-content.js` hiçbir sayfada yüklenmiyor** (ölü dosya). Silme yasak olduğundan dokunulmadı.
11. **BİLGİ – 2027 fuar tarihleri** (/rehber/avrupa-ve-balkan-mobilya-fuarlari-2027/ ve EN eşi; başka oturumun yazısı, kaynak bağlantılı) otomasyon tarafından DOĞRULANAMADI (24 Ara arama sonuçları tarih göstermedi); fuar organizatörü tarih değiştirirse yazı güncellenmeli.
12. **UYARI – Büyük JPG'ler bilinçli kullanımda:** og:image (oder-mutfak-montaj-saha.jpg, 251 KB) ve "büyük görseli aç" bağlantıları (originals/serkan-018.jpeg, serkan-061.jpg); sayfa içi img'ler WebP. Değiştirilmedi.
13. **UYARI – Telif yılı (bekliyor: 2 tur; 7 Oca turunda ZORUNLU):** 72 görünür geçişte (31 Ara sayımı; 26 Ara'da 61) sabit "© 2026" (13 sayfada yıl betikle yazılıyor). 2027'ye girince ilk turda tek Python betiğiyle "© 2027" yapılacak (üretici betiklerdeki yıl da); 26 Ara ve 31 Ara'da hâlâ doğru olduğu için değiştirilmedi; 1–6 Ocak arası sitede "© 2026" kalır.
5. **BİLGİ – Hizmet sayfası KAPSAM video açıklamaları** (ör. çocuk odası sayfasında "Ahşap sergileme nişleri ve raflar") sayfa konusuyla uyuşmuyor; video dosyası doğrulanmadan değiştirilmedi.

## KULLANICI KARARI BEKLEYEN

- Öder Mimarlık'a ait Google İşletme Profili bağlantısı (varsa) — bilgi bekleniyor.
- Diğer sosyal profiller (Instagram dışında) — bilgi bekleniyor.
- Gerçek müşteri yorumları / adı verilebilir referanslar (onaylı metin olarak) — bilgi bekleniyor.
- Çalışma günleri (şemaya `openingHoursSpecification` için) — bilgi bekleniyor.
- Ofis koordinatı (şemaya `geo` için) — bilgi bekleniyor.
- odermimarlik.com.tr için sunucu tarafı 301 — kullanıcı işi (alan adı sağlayıcısı/Cloudflare).

## Kullanıcının verdiği bilgiler
- 18.12.2026: Fuar standı formlarında telefon isteğe bağlı, e-posta zorunlu (ana formdan farklı, bilinçli). Yanıt süresi sözü için kararı otomasyona bıraktı.
- 18.12.2026: Fuar standı formlarına KVKK onay kutusu eklensin.
- 02.12.2026: Logo "ÖDER | YAPI & MİMARLIK & MOBİLYA" olacak (PR #10'daki "YAPI MİMARLIK / MOBİLYA" yerine); tekstil fuarı videosunun yalnız kapak görseli değişecek (video kalır).
- 26.11.2026 (2): Logo, ÖDER GROUP kurumsal logo kılavuzundaki (Temmuz 2026) "ÖDER GROUP · İNŞAAT & MİMARLIK" alt marka logosu olacak; sitede yatay dizilim (amblem + yazı). B2B bölümünde yazılar büyük ve net, 4 tıklanabilir fotoğraf, "ÖDER MOBİLYA" damgası yerine "Kurumsal teklif" rozeti; "Ürün teşhir rafları ve mağaza mobilyası · saha arşivinden örnek" yazısı kalır. Google için rehber ve blog sayfaları (başlangıç: 3 rehber + 3 blog). Bing'de yer alma. Mobil açılış 2,5 sn'den kısa.
- 26.11.2026: Logo yazısı daha kurumsal olmalı; hizmetlerde tüm hizmetler ve daha çekici görseller (TV ekranlı görsel olmasın); menü tıklamasındaki boşluk giderilmeli; saha fotoğrafları bağlantısı büyük ve dikkat çekici olmalı; bireysel ev sayfasında logo eksik; Mobilya Tasarım ve Hizmetler aynı yere gitmemeli. Hepsi uygulandı (otomasyon/gorsel-duzeltmeler-2026-11-26).
- 19.11.2026: Müşteri adı yayında kalmayacak (video, hizmet sayfası, VideoObject, video sitemap ve 11 dil çevirisinden kaldırıldı). Bauhaus/IKEA cümlesi 12 sayfadan kaldırıldı. Formlarda telefon zorunlu, e-posta isteğe bağlı.
- 19.11.2026: Eski GA4 rapor iş akışının haftalık zamanlaması kapatıldı (secret yok, her pazartesi hata veriyordu); elle çalıştırma açık, betik ve belgeler korunuyor. Haftalık SEO raporu Claude zamanlanmış görevinden geliyor.

- 16 Kas 2026: Instagram kullanıcı adı `odermimarlik` → https://www.instagram.com/odermimarlik/ (profil içeriği otomasyon tarafından DOĞRULANAMADI: instagram.com robots kuralı okumayı engelliyor).

## Onaylı metinler

- "Mobilya iyi, mekân bambaşka." (slogan)

## Bilinçli yapılmayanlar

- Öder Group GitHub'ı (odergroup2023-design hesabındaki depolar) bu iş için kullanılmaz — 17 Kas 2026.
- `openingHoursSpecification` gün bilgisi olmadan eklenmez.
- Hizmet sayfalarına ana sayfaya özgü `script.js` yüklenmez (hesaplayıcı/form öğelerini arar, hata verir); sayfa içi küçük takip betiği kullanılır.

## Görünürlük gözlemi (ABD tabanlı arama aracı; sıralama değil)

| Sorgu | 19 Kas | 26 Kas | 3 Ara | 10 Ara | 17 Ara | 24 Ara | 26 Ara | 31 Ara |
|---|---|---|---|---|---|---|---|---|
| Öder Mimarlık | çıkmadı | çıkmadı (yabancı mimarlık dizinleri) | çıkmadı (yabancı mimarlık dizinleri) | çıkmadı (yabancı mimarlık dizinleri) | çıkmadı (yabancı mimarlık dizinleri) | çıkmadı (yabancı mimarlık dizinleri) | çıkmadı (yabancı mimarlık dizinleri) | çıkmadı (yabancı mimarlık dizinleri, propertyturkey.com) |
| Oder Mimarlık Ataşehir | çıkmadı | çıkmadı (armut.com) | çıkmadı (armut.com, ArchDaily) | çıkmadı (armut.com, ArchDaily) | çıkmadı (armut.com, ArchDaily) | çıkmadı (armut.com, ArchDaily) | çıkmadı (armut.com, ArchDaily) | çıkmadı (armut.com, ArchDaily) |
| odermimarlik.com | — | — | — | — | çıkmadı (site: sorgusu 0 sonuç) | — | — | — |
| ölçüye özel mobilya Ataşehir | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) |
| mutfak dolabı tasarımı İstanbul | çıkmadı (pazar yerleri, armut.com) | çıkmadı (pazar yerleri, armut.com) | çıkmadı (pazar yerleri, armut.com) | çıkmadı (pazar yerleri, armut.com) | çıkmadı (pazar yerleri, armut.com) | çıkmadı (pazar yerleri, armut.com) | çıkmadı (pazar yerleri, armut.com) | çıkmadı (pazar yerleri, armut.com) |
| fuar standı tasarımı İstanbul | çıkmadı (expoassist.net) | çıkmadı (expoassist.net, firmasec.com) | çıkmadı (expoassist.net, firmasec.com) | çıkmadı (expoassist.net, firmasec.com) | çıkmadı (expoassist.net, firmasec.com) | çıkmadı (expoassist.net, behance, maverickframe.com) | çıkmadı (expoassist.net, behance, maverickframe.com) | çıkmadı (expoassist.net, behance, maverickframe.com) |
| iç mimarlık firması Ataşehir | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com) | çıkmadı (armut.com, firmasec.com) | çıkmadı (armut.com, firmasec.com) | çıkmadı (armut.com, firmasec.com) |

Balkan (haftanın dili, ABD tabanlı arama aracı):

| Sorgu | 3 Ara |
|---|---|
| интериорен дизайн мебели по поръчка Турция | çıkmadı (istanbul.com, deal-tr.com) |
| мебели по поръчка интериорен дизайн България Öder Mimarlık | çıkmadı (vagabond.bg, olx.bg) |
| έπιπλα κατά παραγγελία εσωτερική αρχιτεκτονική Κωνσταντινούπολη (10 Ara, el) | çıkmadı (istanbul.com/el, 1stdibs) |
| περίπτερα εκθέσεων Κωνσταντινούπολη σχεδιασμός κατασκευή (10 Ara, el) | çıkmadı (akademik/mimari sayfalar) |
| dulapuri de bucătărie la comandă design interior Istanbul Turcia (17 Ara, ro) | çıkmadı (1stdibs, trendyol.com/ro, houzz) |
| mobilier la comandă design interior România firmă Turcia (17 Ara, ro) | çıkmadı (brig.ro, financiarul.ro, een.ec.europa.eu) |
| dizajn i izrada sajamskog standa Istanbul Turska (24 Ara, sr) | çıkmadı (expoassist.net, blueprintexhibits.com, neventum.com) |
| nameštaj po meri dizajn enterijera Srbija firma iz Turske (24 Ara, sr) | çıkmadı (planplus.rs, biznis.rs, een.ec.europa.eu) |
| odabir podnih obloga parket laminat keramika vinil (26 Ara, hr) | çıkmadı (novilist.hr, kurir.rs, siol.net, merkur.si) |
| dizajn interijera namještaj po mjeri Hrvatska tvrtka iz Turske (26 Ara, hr) | çıkmadı (emajstor.hr, een.ec.europa.eu) |
| dekoracija majhnega doma ideje pohištvo po meri (31 Ara, sl) | çıkmadı (svet24.si, the-slovenia.com) |
| notranje oblikovanje pohištvo po meri Slovenija podjetje iz Turčije (31 Ara, sl) | çıkmadı (een.ec.europa.eu, bizi.si, houzz) |

## Alınan dersler

- 16 Kas: zamanlanmış tur depoya yazamadı → kök neden: Claude GitHub uygulaması depo sahibinin hesabında kurulu değildi (ortak çalışan daveti tek başına yetmiyor) → kural: erişim hatasında gerçek hata mesajını yaz, tahmin etme.
- 18 Kas: `lang` kodunu değiştirmek `locale-content.js` çevirisini bozacaktı → kural: `lang` değişikliğini çeviri anahtarıyla birlikte yap.
- 18 Kas: ana sayfa KVKK kutusu doğruydu, dil sayfaları değil → kural: ana sayfayı kopya sayfalarla aynı varsayma, her dosyayı say.

- 18 Kas (tur 2): `locale-content.js` hiçbir sayfada yüklenmiyordu; durum dosyası aksini varsayıyordu → kural: bir dosyanın etkisini varsaymadan önce hangi sayfaların yüklediğini say.
- 18 Kas (tur 2): Dil sayfaları main'de Türkçe dışı tarayıcıda İngilizceye dönüyordu; yalnız kaynak okuyarak görülmedi, Playwright `locale: en-US` ile görüldü → kural: dil sayfalarını Türkçe dışı yerel ayarla da render et.

- 18 Kas (tur 3): Tur 1 "e-posta taslağı" notunu 11 → 0 saymıştı ama alt bilgideki farklı cümle ("taslak oluşturmak") kaçmıştı → kural: kaldırılan iddiayı tek ifade ile değil anahtar kelime ailesiyle say (taslak, mailto, e-posta uygulaması).
- 18 Kas (tur 3): WebP'ye geçişte video poster'ı JPG kalınca aynı görsel iki kez indi → kural: görsel değişiminde img, srcset, poster ve CSS background referanslarını birlikte say, Playwright aktarım baytıyla doğrula.

- 18 Kas (tur 4): Ana sayfayla metin karşılaştırması iki CTA'yı kaçırdı (ana sayfada farklı yazılmıştı) → kural: çevrilmemiş metni "11 dil sayfasında birebir aynı kalan metin" ölçütüyle de say.
- 18 Kas (tur 4): Kaynakta 0 Türkçe görünürken betik çalışınca 27 Türkçe satır çıktı → kural: dil sayfalarını Playwright'ta render edip `innerText` ile say.
- 18 Kas (tur 4): Tur 2 dil sayfalarında düzelttiği otomatik İngilizce geçişin aynısı ana sayfada da vardı → kural: bir hata bir sayfa grubunda bulunduysa aynı kodu yükleyen tüm sayfalarda ara.
- 19 Kas (tur 5): FAQPage eşleşmesi yalnız hizmet/ana/dil sayfalarında yapılmıştı; /bireysel-ev-dekorasyonu/ kaçmıştı → kural: şema-görünür eşleşmesini sitemap'teki her URL için say.
- 19 Kas (tur 5): Açık PR #5 script.js, i18n ve 12 ana/dil sayfasını değiştiriyordu; aynı dosyalara dokunmak çakışma yaratacaktı → kural: açık PR'ın dosyalarını tur başında çıkar, durum dosyasında o PR'ın satırlarına bitişik satır değiştirme.

- 26 Kas (tur 6): WebFetch ilk okumada /en/ için 18 Kas'ta kaldırılmış "e-posta taslağı" notunu gösterdi; sorgu parametresiyle yeniden okununca güncel sürüm geldi → kural: canlıda regresyon görünürse kaynakla karşılaştır ve önbelleği aşan parametreyle yeniden oku; tek okumaya göre KRİTİK yazma.
- 26 Kas (tur 6): Tur 5'teki FAQ görünürlük sayımı BeautifulSoup `get_text` ile script içeriğini de sayıyordu → kural: görünür metni ölçmeden önce script/style/noscript etiketlerini çıkar.

- 3 Ara (tur 7): Ülke sayfasının description'ını kısaltınca dil ana sayfasının (daha önce kısaltılmış) açıklamasıyla birebir aynı oldu (3 sayfa) → kural: meta metni kısaltırken "aynı description" kontrolünü aynı geçişte çalıştır.
- 3 Ara (tur 7): Test betiği kök-göreli (`/en/`) bağlantıları ve ana sayfadaki `<details>` dışı SSS yapısını hata saydı (212 sahte hata) → kural: testi önce main üzerinde çalıştırıp 0 hata verdiğini gör, sonra dalda çalıştır.
- 3 Ara (tur 7): WebFetch izin isteği zamanlanmış turda yanıtsız kaldı → canlı içerik doğrulaması DOĞRULANAMADI; yayın durumu GitHub deployments API'si ile (sha + başarı) ölçüldü.

- 10 Ara (tur 8): Başka oturumlar 11 dil fuar sayfası eklerken llms.txt'ye tek satır (adressiz) yazdı; sayım ancak "sitemap'teki her URL llms.txt'te mi" ölçütüyle görüldü → kural: llms.txt güncelliğini her turda sitemap URL'leriyle birebir say.
- 10 Ara (tur 8): Şablondan üretilen benzer dil sayfaları (bs/hr/me aynı Latin metin) aynı title/description aldı → kural: yeni sayfa ailesi eklendiğinde "aynı title/description" kontrolünü tüm dillerde çalıştır.

- 17 Ara (tur 9): WebFetch izin isteği zamanlanmış turda yine yanıtsız kaldı (3. tur üst üste) ve arama aracında `site:odermimarlik.com` 0 sonuç verdi (WebSearch'ten alınabilecek site bağlantısı yok) → kural: canlı doğrulamayı GitHub Pages builds/deployments API'si (sha + durum) ile yap, içerik sayımını kaynakta yap ve raporda DOĞRULANAMADI yaz.

- 24 Ara (tur 10): Sitemap alternatif kontrolü yalnız sitemap'te alternatifi olan URL'lerden yapılıyordu; TR fuar standı sayfasının HTML'deki 12 dil hreflang'ı 9 Ara'dan beri sitemap'te yoktu (2 tur kaçtı) → kural: karşılaştırmayı HTML tarafından yap (HTML'de hreflang varsa sitemap'te aynı küme olmalı).
- 24 Ara (tur 10): Başka oturumların üretici betiği (build_articles.py) x-default eklemiyordu → kural: üretilen sayfada düzeltme yapılınca üreticiyi de düzelt ve üreticiyi geçici kopyada çalıştırıp çıktının dosyalarla birebir aynı olduğunu doğrula.

- 26 Ara (tur 11): WebFetch bu turda izin istemeden çalıştı → canlı içerik doğrulaması yeniden mümkün; DOĞRULANAMADI yalnız gerçekten başarısız ölçüme yazılır.
- 26 Ara (tur 11): Sayımda "form sayfası 26 / kvkk_consent 25" farkı /bireysel-ev-dekorasyonu/ formundan geliyor: o form Formspree'ye değil WhatsApp mesajına gider ve zorunlu `consent` kutusu var (tasarım gereği) → kural: bu farkı regresyon sayma; yalnız Formspree'ye giden formlarda `kvkk_consent` ara.

- 31 Ara (tur 12): Kırık link testi `srcset` adaylarını taramıyordu; 960w dosyası hiç üretilmemiş görsel 8 Ara'dan beri 3 turdur kaçtı → kural: img/source `srcset` ve video `poster` dâhil her asset adayını dosya varlığıyla say; Playwright'ı yüksek DPR (2) ve masaüstü genişlikte de çalıştırıp 404 yanıtlarını say.
- 31 Ara (tur 12): Dil ana sayfalarında WhatsApp `?text=` parametresi Türkçe kalmıştı; görünür metin sayımı bunu göremez → kural: wa.me `text` parametresini çözüp sayfa diliyle karşılaştır.
- 31 Ara (tur 12): WebFetch izin isteği yine yanıtsız kaldı (canlı içerik DOĞRULANAMADI); yayın doğrulaması GitHub Pages deployments API'si ile.

## Sonraki turun önceliği

1. 7 Oca: BEKLEYEN 13 telif yılı ZORUNLU (tek Python geçişi; build_articles.py ve diğer üreticilerdeki "© 2026" dahil; 2027'den önce yapılmaz).
2. Bu turun PR durumu: birleştiyse yayın sha'sını ve /sl/dekoracija-majhnega-doma/ sayfasını doğrula; birleşmediyse dalı main ile güncelle.
3. Balkan 7. hafta: sq çevirisi (/sq/<yerel-slug>/).
4. Search Console yeniden gönderimi ve dizin kontrolü (araç varsa); IndexNow Actions günlüğünü oku.
5. Regresyon sayımı (srcset/poster ve wa.me dili dahil) ve görünürlük gözlemi.
