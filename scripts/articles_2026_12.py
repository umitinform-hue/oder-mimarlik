# -*- coding: utf-8 -*-
"""23 Aralık 2026 rehber ve blog yazıları (içerik verisi).
Güncel tarih ve kurallar resmî kaynaklardan doğrulanmıştır; her yazının sonunda kaynak listesi vardır."""

DATE = "2026-12-23"
DATE_TR = "23 Aralık 2026"

ARTICLES = [
{
 "section": "rehber", "slug": "avrupa-fuar-standi-kurallari", "alternates": [("tr", "rehber/avrupa-fuar-standi-kurallari/"), ("en", "en/guides/exhibition-stand-rules-in-europe/"), ("bg", "bg/rakovodstva/pravila-za-izlozhbeni-shtandove-v-evropa/"), ("ro", "ro/ghiduri/reguli-standuri-expozitionale-europa/"), ("sr", "sr/vodici/pravila-za-sajamske-standove-u-evropi/"), ("hr", "hr/vodici/pravila-za-sajamske-standove-u-europi/"), ("x-default", "en/guides/exhibition-stand-rules-in-europe/")],
 "title": "Avrupa'da Fuar Standı Kuralları: Yangın Sınıfı, Yükseklik ve Onay",
 "seo_title": "Avrupa Fuar Standı Kuralları: Yangın Sınıfı | Öder Mimarlık",
 "desc": "Avrupa fuarlarında stand malzemesi yangın sınıfı (B1, EN 13501-1), yükseklik sınırı ve stand onayı. Türk katılımcılar için kontrol listesi.",
 "image": "assets/rehber/avrupa-fuar-standi-kurallari.webp", "image_alt": "Özel üretim fuar standı uygulaması",
 "answer": "Avrupa'da, özellikle Almanya'daki fuarlarda stand malzemeleri en az \"zor alev alan\" sınıfında olmalı (DIN 4102-1 B1 veya EN 13501-1'e göre belirli sınıflar), belirli yüksekliği aşan, iki katlı veya üstü kapalı standlar önceden onaya sunulmalıdır. Kurallar her fuar alanının teknik şartnamesinde yazar; tasarım bu şartnameye göre yapılmazsa sahada değişiklik gerekebilir.",
 "sections": [
  ("Neden Avrupa fuarlarında kurallar daha sıkı?", [
   "Frankfurt, Münih, Düsseldorf, Nürnberg ve Stuttgart gibi büyük fuar alanları, katılımcılar ve stand kurucularla yaptıkları sözleşmeye bağlı teknik şartnameler (Technical Guidelines) yayımlar. Bu şartnameler yangın güvenliği, kaçış yolları, yükseklik ve statik güvenlik konularında bağlayıcıdır.",
   "Türkiye'den giden bir stand, İstanbul'da sorunsuz kurulan malzemeyle hazırlansa bile malzemenin yangın sınıfı belgelenemezse fuar alanında kullanılamayabilir. Bu yüzden hazırlık, fuarın teknik şartnamesi indirilerek başlamalıdır."]),
  ("Malzeme yangın sınıfı: B1 ve EN 13501-1", [
   "Alman fuarlarında stand ve dekorasyon malzemeleri genellikle DIN 4102-1'e göre en az B1 (zor alev alan) ya da Avrupa normu EN 13501-1'e göre eşdeğer sınıfta istenir. Messe Frankfurt'un yanıcı malzeme bilgi notunda bu şart, B1 veya EN 13501-1'e göre en az B/C s2 d2 olarak tanımlanır; yanarken damlamayan ve zehirli gaz çıkarmayan malzeme beklenir.",
   "Tavan ve üst örtülerde şart daha sıkıdır: Messe Frankfurt'un stand örtüsü bilgi notu kumaş örtüler için B1 ve düşük duman veya EN 13501-1'e göre en az B (s1, d0) ister. Messe München dekorasyon malzemeleri için B1 (damlamasız, sınırlı duman) veya EN 13501-1'e göre C-s2, d0 şartını ve laboratuvar belgesini arar.",
   "Pratikte bu, kullanılan MDF, kumaş, branda, yapay bitki ve halının yangın sınıfı sertifikasının sahada hazır bulundurulması demektir."],
   ["Panel ve kaplama malzemelerinin yangın sınıfı belgesi", "Kumaş, branda ve gergi baskıların B1 veya EN 13501-1 belgesi", "Zemin kaplaması için ayrı sınıf (ör. Cfl-s1)", "Yapay bitki ve dekorların zor alev alan belgesi"]),
  ("Yükseklik sınırı ve onay gerektiren standlar", [
   "Her salonun standart bir yapı yüksekliği vardır; bu yükseklik aşılacaksa başvuru gerekir ve her zaman onaylanmaz. Komşu standa bitişik yüksek duvarlar için ayrıca uzlaşma istenebilir.",
   "İki katlı standlar, belirli yüksekliği aşan yapılar, asma elemanlar, üstü kapalı alanlar ve hareketli parçalar genellikle stand onayına (stand construction approval) tabidir. Messe Frankfurt bu başvuruları ayrı bir onay kanalıyla alır ve bazı kontrolleri ücretlendirir; 2026 bilgi notunda, statik kontrol gerektirmeyen ve en fazla 4 m yüksekliğe kadar yapılar için muayene başına 170 € ücret yer alır."]),
  ("Kapalı tavan, kaçış yolu ve yangın söndürücü", [
   "Üstü kapalı alanlar sprinkler sistemini engelleyebileceği için ayrıca izne tabidir. Stand içindeki kapalı odalar, depolar ve toplantı alanları kaçış yolu mesafesi ve işaretleme kurallarına uygun planlanmalıdır.",
   "Bazı fuar alanları stantta bulundurulacak yangın söndürücünün tipini ve kapasitesini de şartnamede belirtir. Bu ayrıntı küçük görünür ama kurulum günü denetimde sorun çıkarabilir."]),
  ("Türk katılımcılar için zamanlama", [
   "Avrupa'da onay ve belge süreci zaman aldığı için tasarım, teknik şartname gelir gelmez başlamalı; onay gerektiren elemanlar için başvuru, fuarın bildirdiği son tarihten önce yapılmalıdır. Üretim, nakliye ve gümrük süresi de takvime eklenmelidir.",
   "Öder Mimarlık olarak standı İstanbul'da üretip Balkanlar ve Avrupa'daki fuarlar için planlarken malzeme seçimini en baştan fuar şartnamesine göre yaparız."]),
 ],
 "checklist_title": "Avrupa fuarı için stand kontrol listesi",
 "checklist": ["Fuar alanının güncel teknik şartnamesi (Technical Guidelines)", "Salonun standart yapı yüksekliği ve izin sınırı", "Onay gerektiren elemanlar: iki kat, yüksek yapı, örtü, asma eleman", "Tüm malzemelerin yangın sınıfı belgeleri (B1 / EN 13501-1)", "Kurulum ve söküm takvimi, nakliye ve gümrük süresi"],
 "faq": [
  ("B1 ile EN 13501-1 arasındaki fark nedir?", "B1, Alman DIN 4102-1 normundaki \"zor alev alan\" sınıfıdır. EN 13501-1 ise Avrupa genelindeki yangın sınıflandırmasıdır ve A1'den F'ye sınıflar ile duman (s) ve damlama (d) değerlerini içerir. Fuarlar çoğunlukla ikisinden birini kabul eder."),
  ("Türkiye'de kullandığımız stand malzemesini Avrupa'da kullanabilir miyiz?", "Malzemenin istenen yangın sınıfında olduğunu gösteren geçerli bir test belgesi varsa genellikle evet. Belge yoksa fuar alanı malzemeyi kabul etmeyebilir."),
  ("Stand onayı ne zaman gerekir?", "İki katlı standlar, salonun standart yüksekliğini aşan yapılar, üstü kapalı alanlar ve asma elemanlar gibi özel yapılar için. Kesin sınırlar her fuarın teknik şartnamesinde yazar."),
 ],
 "sources": [
  ("Messe Frankfurt – Yanıcı stand malzemeleri bilgi notu", "https://eurobike.com/content/dam/messefrankfurt-fairnamic/downloads/exhibitor-guidelines/de/Factsheet-brennbare-Standbaumaterialien.pdf"),
  ("Messe Frankfurt – Stand örtüsü bilgi notu", "https://techtextil.messefrankfurt.com/content/dam/messefrankfurt-redaktion/corporate/documents/en/services/technical-information/factsheet-stand-covered-areas.pdf"),
  ("Messe Frankfurt – Stand onayı bilgi notu 2026", "https://iffa.messefrankfurt.com/content/dam/messefrankfurt-redaktion/corporate/documents/en/services/technical-information/factsheet-stand-construction-authorisation-2026.pdf"),
  ("Messe München – Teknik katılımcı hizmeti", "https://messe-muenchen.de/en/services/trade-fair-participation/technical-exhibitor-service/"),
 ],
 "links": [("../../hizmetler/fuar-standi-tasarimi/", "Fuar standı tasarımı"), ("../../en/exhibition-stand-design-istanbul/", "Exhibition stand design (EN)"), ("../../rehber/fuar-standi-hazirlik/", "Fuar Standı Hazırlık Rehberi")],
},
{
 "section": "rehber", "slug": "showroom-projelendirme-maliyet-kalemleri",
 "title": "Showroom Projelendirme Maliyetini Belirleyen 8 Kalem",
 "seo_title": "Showroom Projelendirme Maliyet Kalemleri | Öder Mimarlık",
 "desc": "Showroom ve mağaza projesinin bütçesini belirleyen kalemler: alan, yerleşim, teşhir üniteleri, malzeme, aydınlatma, tesisat, AVM şartları ve kurulum takvimi.",
 "image": "assets/optimized/portfolio/serkan-061-960.webp", "image_alt": "Showroom iç mekân 3D tasarımı",
 "answer": "Showroom bütçesini en çok teşhir ünitelerinin sayısı ve malzemesi, aydınlatma, zemin ve tavan işleri, tesisat değişiklikleri ve kurulum takvimi belirler. Metrekare tek başına yeterli bir ölçü değildir; aynı alanda sade bir raf sistemi ile ışıklı cam vitrinler arasında büyük fark olur.",
 "sections": [
  ("1. Alan ve mevcut durum", ["Mekânın ölçüsü, tavan yüksekliği, mevcut zemin ve duvarların durumu ilk maliyet kalemidir. Boş bir kabuk mekân ile yıkım ve söküm gerektiren eski bir mağaza farklı iş kalemleri doğurur."]),
  ("2. Yerleşim planı ve 3D tasarım", ["Dolaşım, teşhir, kasa ve depo alanlarının planlanması ile 3D görseller, üretime geçmeden önce kararları netleştirir. Bu aşama sahadaki değişiklikleri azaltarak toplam maliyeti düşürür."]),
  ("3. Teşhir ve raf üniteleri", ["Ünite sayısı, ölçüsü ve tipi bütçenin en büyük kalemidir. Duvar rafları, orta adalar, cam vitrinler, kilitli dolaplar ve ürün tipine özel aparatlar farklı işçilik ister."], ["Sabit duvar rafları", "Hareketli veya modüler orta adalar", "Işıklı cam vitrin ve teşhir dolapları", "Kasa ve karşılama bankosu"]),
  ("4. Malzeme ve yüzey", ["Lake, ahşap kaplama, laminat, metal profil, cam ve taş yüzeyler hem maliyeti hem dayanıklılığı belirler. Yoğun kullanılan alanlarda dayanıklı yüzey seçmek uzun vadede tasarruf sağlar."]),
  ("5. Aydınlatma", ["Ürünü doğru gösteren aydınlatma, raf içi LED, spot ve genel aydınlatmanın birlikte planlanmasını gerektirir. Raf içi aydınlatma, kablo yollarının üretim aşamasında hazırlanmasını ister."]),
  ("6. Elektrik, iklimlendirme ve tesisat", ["Priz ve aydınlatma hatlarının taşınması, klima ve havalandırma ağızlarının yerleşime uyarlanması ayrı iş kalemleridir. Mevcut tesisatın durumu keşifte görülmeden net fiyat verilemez."]),
  ("7. AVM veya bina şartları", ["AVM'deki mağazalarda yönetimin teknik şartnamesi, proje onayı, çalışma saatleri (çoğu zaman gece) ve malzeme giriş kuralları takvimi ve maliyeti etkiler."]),
  ("8. Kurulum takvimi", ["Açılış tarihine kalan süre kısa ise üretim ve kurulum ekipleri paralel çalışmak zorunda kalır. Erken planlanan projelerde iş sırası daha verimli kurulur."]),
 ],
 "checklist_title": "Teklif için hazırlanacak bilgiler",
 "checklist": ["Mekânın adresi, ölçüsü ve varsa planı", "Mevcut durumun fotoğrafları", "Sergilenecek ürün grupları ve stok mantığı", "Marka kimliği ve beğenilen örnekler", "Hedef açılış tarihi ve varsa AVM şartnamesi"],
 "faq": [
  ("Showroom maliyeti metrekareye göre hesaplanır mı?", "Metrekare bir başlangıç ölçüsüdür ama tek başına yeterli değildir. Teşhir ünitelerinin tipi, malzeme ve aydınlatma kararları aynı alanda farklı bütçeler doğurur."),
  ("Bütçeyi düşürmek için ne yapılabilir?", "Yerleşimi ve 3D tasarımı üretimden önce netleştirmek, modüler ünitelerle tekrar eden ölçüler kullanmak ve sahada değişikliği azaltmak bütçeyi korur."),
  ("Net fiyat için keşif gerekir mi?", "Evet. Mevcut zemin, duvar ve tesisatın durumu görülmeden net fiyat verilemez; ilk değerlendirme plan ve fotoğraflarla yapılabilir."),
 ],
 "sources": [],
 "links": [("../../hizmetler/showroom-tasarimi/", "Showroom tasarımı ve projelendirme"), ("../../rehber/magaza-showroom-teshir-planlama/", "Mağaza ve Showroom Teşhir Planlama Rehberi"), ("../../hizmetler/olcuye-ozel-mobilya/", "Ölçüye özel mobilya")],
},
{
 "section": "rehber", "slug": "avm-magaza-tadilati-sureci",
 "title": "AVM'de Mağaza Tadilatı: Proje Onayından Açılışa Süreç",
 "seo_title": "AVM'de Mağaza Tadilatı Süreci | Öder Mimarlık",
 "desc": "AVM'de mağaza tadilatı ve yeni mağaza kurulumunda teknik şartname, proje onayı, gece çalışması, malzeme girişi, güvenlik ve teslim adımları.",
 "image": "assets/optimized/portfolio/serkan-065-960.webp", "image_alt": "Mağaza cephesi ve cam vitrin 3D tasarımı",
 "answer": "AVM'de mağaza tadilatı; AVM yönetiminin teknik şartnamesine göre proje hazırlanması, projenin onaya sunulması, çalışma saatleri ve malzeme giriş kurallarına göre iş programı yapılması ve teslimde kontrolden geçilmesiyle ilerler. Süreci uzatan en yaygın neden, şartnameye uymayan bir projeyle başlamaktır.",
 "sections": [
  ("1. Teknik şartnameyi alın", ["Her AVM'nin vitrin yüksekliği, tabela, cephe malzemesi, zemin kotu, elektrik gücü, yangın algılama ve sprinkler gibi konularda kendi kuralları vardır. Tasarıma başlamadan önce güncel teknik şartname ve mağaza teslim planı alınmalıdır."]),
  ("2. Proje ve onay", ["Mimari yerleşim, cephe görünüşü, tavan planı, elektrik ve mekanik projeler AVM yönetiminin onayına sunulur. Onay gelmeden üretime ve sahaya geçmek, değişiklik riski doğurur."], ["Yerleşim ve cephe projesi", "Tavan, aydınlatma ve elektrik projesi", "İklimlendirme ve yangın sistemine bağlantı detayları", "Kullanılacak malzemelerin listesi ve gerekiyorsa belgeleri"]),
  ("3. İş programı ve gece çalışması", ["AVM'lerde gürültülü ve tozlu işler çoğunlukla mağazalar kapandıktan sonra yapılır. Malzeme girişi belirli saatlerde ve yük asansörü üzerinden olur. İş programı bu saatlere göre kurulmalıdır."]),
  ("4. Atölyede üretim, sahada montaj", ["AVM'deki çalışma süresi kısıtlı olduğu için teşhir üniteleri, banko ve kaplamalar atölyede ölçülü üretilip sahada hızlıca monte edilir. Sahada kesim ve boya ne kadar azsa iş o kadar temiz ve hızlı biter."]),
  ("5. Güvenlik ve temizlik", ["Çalışma alanının kapatılması, yangın güvenliği, ekipman ve atık yönetimi AVM'nin kurallarına göre yapılır. Ortak alanların korunması ve günlük temizlik teslim kontrolünde önem taşır."]),
  ("6. Teslim ve açılış", ["Teslimde AVM teknik ekibi cephe, yangın sistemi bağlantıları ve elektrik tesisatını kontrol eder. Eksiklerin açılıştan önce kapatılması için teslim tarihine pay bırakılmalıdır."]),
 ],
 "checklist_title": "Başlamadan önce sorulacaklar",
 "checklist": ["Güncel teknik şartname ve mağaza teslim planı", "Proje onayı için gereken çizimler ve süre", "Çalışma saatleri ve malzeme giriş kuralları", "Elektrik gücü ve iklimlendirme bağlantı noktaları", "Açılış tarihi ve teslim kontrolü takvimi"],
 "faq": [
  ("AVM'de tadilat için proje onayı şart mı?", "Genellikle evet. AVM yönetimi, mağazanın cephe, tavan, elektrik ve mekanik projelerini kendi şartnamesine göre onaylamadan sahada çalışmaya izin vermez."),
  ("AVM'de çalışma neden gece yapılır?", "Gürültü, toz ve malzeme taşıma, açık saatlerde ziyaretçileri ve diğer mağazaları etkilediği için çoğu AVM bu işleri kapanış sonrasına alır."),
  ("Süreyi kısaltmak için ne yapılabilir?", "Projeyi baştan şartnameye uygun hazırlamak ve üniteleri atölyede ölçülü üretmek sahadaki süreyi kısaltır."),
 ],
 "sources": [],
 "links": [("../../hizmetler/showroom-tasarimi/", "Showroom ve mağaza tasarımı"), ("../../rehber/showroom-projelendirme-maliyet-kalemleri/", "Showroom projelendirme maliyet kalemleri"), ("../../hizmetler/ic-mimarlik/", "İç mimarlık")],
},
{
 "section": "blog", "slug": "ab-bina-enerji-direktifi-epbd-tadilat",
 "title": "AB Bina Enerji Performansı Direktifi (EPBD): Avrupa'da Tadilatı Ne Bekliyor?",
 "seo_title": "AB EPBD Direktifi ve Avrupa'da Tadilat | Öder Mimarlık",
 "desc": "AB Bina Enerji Performansı Direktifi (EU) 2024/1275: 29 Mayıs 2026 uyum tarihi, ticari binalarda asgari standartlar ve iç mimari tadilata etkisi.",
 "image": "assets/optimized/portfolio/serkan-010-960.webp", "image_alt": "Gizli aydınlatmalı salon tadilatı",
 "answer": "Yenilenen AB Bina Enerji Performansı Direktifi (EU) 2024/1275, 28 Mayıs 2024'te yürürlüğe girdi ve üye ülkelerin 29 Mayıs 2026'ya kadar kendi mevzuatlarına aktarması gerekiyordu. Direktif, ticari binalarda en kötü enerji performanslı stok için asgari standartlar ve renovasyon pasaportu getiriyor; bu da Avrupa'da tadilat ve iç mimari projelerinde enerji kararlarını daha erken aşamaya taşıyor.",
 "sections": [
  ("Direktif nedir, ne zaman uygulanıyor?", [
   "Avrupa Komisyonu'na göre yenilenen direktif 28 Mayıs 2024'te yürürlüğe girdi ve üye ülkelerin 29 Mayıs 2026'ya kadar ulusal mevzuata aktarması gerekiyordu. Üye ülkeler nihai ulusal bina renovasyon planlarını 31 Aralık 2026'ya kadar sunacak.",
   "Komisyon, 15 Temmuz 2026'da aktarımı tam bildirmeyen 27 üye ülkenin tamamına resmî bildirim mektubu gönderdi. Yani kurallar ülkeden ülkeye farklı hızda uygulamaya giriyor."]),
  ("Ticari binalar için asgari enerji standartları", [
   "Direktif, konut dışı binalar için asgari enerji performansı standartları (MEPS) getiriyor. Avrupa Parlamentosu özetine göre bu standartlar, tüm konut dışı binaların 2030'dan itibaren yüzde 16'lık, 2033'ten itibaren yüzde 26'lık en kötü performans eşiğinin altında kalmasını sağlamalı.",
   "Bu, en verimsiz ofis, mağaza ve showroom binalarının sahipleri için önümüzdeki yıllarda yenileme baskısı anlamına geliyor. Kiracı olarak yapılan iç mimari tadilatlarda da aydınlatma, iklimlendirme ve yalıtım kararları bu çerçevede değerlendirilecek."]),
  ("Renovasyon pasaportu", [
   "Üye ülkelerin 29 Mayıs 2026'ya kadar bina renovasyon pasaportu sistemi kurması gerekiyor. Pasaport; binanın mevcut enerji performansını, aşamalı bir yenileme yol haritasını ve tahmini enerji tasarrufunu içeren teknik bir belge.",
   "İç mimari açıdan önemli olan, tadilatın tek seferlik değil aşamalı planlanmasıdır: bugün yapılan tavan, aydınlatma ve mobilya kararları, ileride yapılacak cephe veya tesisat yenilemesini zorlaştırmamalıdır."]),
  ("İç mimari tadilata pratik etkileri", ["Direktif doğrudan mobilya veya dekorasyon kuralı koymaz; ancak enerji performansını etkileyen kararlar tadilatın merkezine yerleşir."],
   ["Aydınlatmada verimli LED ve gün ışığından yararlanan yerleşim", "Asma tavan ve kaplamalarda tesisat ve yalıtıma erişimin korunması", "İklimlendirme ağızlarının mobilya ve teşhir ünitelerince kapatılmaması", "Malzeme seçiminde dayanıklılık ve yeniden kullanılabilirlik"]),
  ("Balkanlar ve Türkiye açısından", [
   "Bulgaristan, Romanya, Yunanistan, Hırvatistan ve Slovenya AB üyesidir ve direktifi uygulamakla yükümlüdür. AB üyesi olmayan Balkan ülkeleri ve Türkiye için direktif doğrudan bağlayıcı değildir; ancak Avrupa'daki zincir mağazalar ve yatırımcılar benzer enerji şartlarını projelerine ekleyebilir.",
   "Öder Mimarlık olarak Avrupa'daki projelerde aydınlatma ve teşhir tasarımını, binanın enerji gereksinimleriyle birlikte ele alırız."]),
 ],
 "faq": [
  ("EPBD Türkiye'deki projeler için bağlayıcı mı?", "Hayır. Direktif AB üye ülkeleri için bağlayıcıdır. Türkiye'de kendi enerji performansı mevzuatı uygulanır; ancak Avrupa'ya yatırım yapan firmalar benzer kriterleri isteyebilir."),
  ("Direktif mağaza ve showroom tadilatını etkiler mi?", "Dolaylı olarak evet. Konut dışı binalar için asgari enerji standartları getirildiği için aydınlatma, iklimlendirme ve yalıtım kararları tadilatın önemli parçası olur."),
  ("Renovasyon pasaportu zorunlu mu?", "Direktif üye ülkelerin bir pasaport sistemi kurmasını şart koşar; mülk sahipleri için zorunlu olup olmadığına her ülke kendi mevzuatında karar verir."),
 ],
 "sources": [
  ("Avrupa Komisyonu – Bina Enerji Performansı Direktifi", "https://energy.ec.europa.eu/topics/energy-efficiency/energy-performance-buildings/energy-performance-buildings-directive_en"),
  ("Avrupa Parlamentosu – Direktif (EU) 2024/1275 özeti", "https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1784741"),
  ("Avrupa Komisyonu – Renovasyon pasaportu rehberi", "https://build-up.ec.europa.eu/es/node/68621"),
  ("Avrupa Komisyonu – Üye ülkelere resmî bildirim (Temmuz 2026)", "https://transition-pathways.europa.eu/construction/news/commission-urges-eu-countries-implement-reinforced-building-energy-rules"),
  ("EUR-Lex – Direktif (EU) 2024/1275", "https://eur-lex.europa.eu/eli/dir/2024/1275"),
 ],
 "links": [("../../hizmetler/ic-mimarlik/", "İç mimarlık"), ("../../hizmetler/showroom-tasarimi/", "Showroom tasarımı"), ("../../blog/eudr-ahsap-mobilya-ihracati/", "EUDR ve ahşap mobilya ihracatı")],
},
{
 "section": "blog", "slug": "eudr-ahsap-mobilya-ihracati",
 "title": "EUDR: AB'ye Ahşap Mobilya Satarken 30 Aralık 2026'ya Hazır mısınız?",
 "seo_title": "EUDR ve Ahşap Mobilya İhracatı | Öder Mimarlık",
 "desc": "AB Ormansızlaşma Yönetmeliği (EUDR): büyük işletmeler için 30 Aralık 2026, küçükler için 30 Haziran 2027. Ahşap mobilya için ne değişiyor?",
 "image": "assets/optimized/portfolio/serkan-018-960.webp", "image_alt": "Ahşap çıtalı TV duvarı ve ölçüye özel ünite",
 "answer": "AB Ormansızlaşma Yönetmeliği (EUDR), Yönetmelik (EU) 2025/2650 ile bir yıl daha ertelendi: büyük ve orta işletmeler ana yükümlülüklere 30 Aralık 2026'dan, mikro ve küçük işletmeler 30 Haziran 2027'den itibaren uymak zorunda. Ahşap ürünler kapsamda olduğu için AB pazarına ahşap mobilya veya dekorasyon ürünü sunan firmalar ahşabın kaynağını belgeleyebilmelidir.",
 "sections": [
  ("EUDR nedir?", [
   "Yönetmelik (EU) 2023/1115; sığır, kakao, kahve, palm yağı, kauçuk, soya ve ahşaptan elde edilen belirli ürünlerin, yasal üretildikleri ve yakın tarihli ormansızlaşmayla bağlantılı olmadıkları kanıtlanmadan AB pazarına sunulmasını ya da AB'den ihraç edilmesini yasaklar."]),
  ("Yeni tarihler", [
   "AB Komisyonu'nun ticaret portalına göre Aralık 2025'te yayımlanan Yönetmelik (EU) 2025/2650 uygulamayı 2026 sonuna erteledi: büyük işletmeler 30 Aralık 2026'dan, gerçek kişiler ile mikro ve küçük işletmeler 30 Haziran 2027'den itibaren ana yükümlülüklere tabi.",
   "Komisyondan ayrıca 30 Nisan 2026'ya kadar bir sadeleştirme incelemesi istendi; bu inceleme yeni değişikliklere yol açabilir. Bu yüzden ihracat yapan firmaların uygulamadaki son durumu yakından izlemesi gerekir."]),
  ("Mobilya ve iç mimari açısından ne değişiyor?", ["Ahşap mobilya, kaplama, parke ve ahşap dekorasyon ürünlerini AB pazarına sunan firmalar, kullanılan ahşabın nereden geldiğini gösterebilmelidir. Bu, tedarikçiden alınacak belgelerin ve kayıtların önem kazanması demektir."],
   ["Ahşap ve levha tedarikçisinden kaynak bilgisi", "Hasat bölgesi ve yasal üretim belgeleri", "Ürün ve sevkiyat kayıtlarının saklanması", "AB'deki alıcı veya ithalatçıyla bilgi paylaşımı"]),
  ("Türkiye'den AB'ye proje yapan firmalar için", [
   "Avrupa'da mağaza, showroom veya fuar standı için Türkiye'de üretilen ahşap teşhir ünitelerinin AB'ye götürülmesi durumunda, malzemenin hangi ürün grubunda değerlendirileceği ve kimin \"operatör\" sayılacağı önemlidir. Bu konuda gümrük müşaviri ve AB'deki ithalatçıyla önceden görüşmek gerekir.",
   "Öder Mimarlık, Avrupa'ya gidecek projelerde levha ve kaplama tedarikçilerinden kaynak bilgisini proje dosyasına ekler. Bu yazı genel bilgilendirme amaçlıdır; hukuki danışmanlık yerine geçmez."]),
 ],
 "faq": [
  ("EUDR ne zaman uygulanıyor?", "Büyük ve orta işletmeler için 30 Aralık 2026, mikro ve küçük işletmeler için 30 Haziran 2027 (Yönetmelik (EU) 2025/2650 ile değişen takvim)."),
  ("Ahşap mobilya EUDR kapsamında mı?", "Ahşaptan elde edilen ürünler yönetmeliğin kapsamındadır. Hangi ürün kodlarının kapsamda olduğu yönetmeliğin ekinde listelenir; ürününüz için gümrük müşavirinizle kontrol edin."),
  ("Tarih yeniden değişebilir mi?", "Komisyondan 30 Nisan 2026'ya kadar bir sadeleştirme incelemesi istendi. Güncel durumu AB Komisyonu'nun resmî sayfalarından takip etmek gerekir."),
 ],
 "sources": [
  ("AB Komisyonu Access2Markets – EUDR Aralık 2026 ertelemesi", "https://trade.ec.europa.eu/access-to-markets/en/news/delay-until-december-2026-and-other-developments-implementation-eudr-regulation"),
  ("EY – EUDR uygulaması 30 Aralık 2026'ya ertelendi", "https://taxnews.ey.com/news/2026-0237-eu-deforestation-regulation-application-postponed-to-30-december-2026"),
  ("Baker McKenzie – EUDR bir yıllık erteleme anlaşması", "https://www.bakermckenzie.com/en/insight/publications/alerts/2025/12/european-union-provisional-agreement-on-eudr-one-year-postponement"),
 ],
 "links": [("../../hizmetler/olcuye-ozel-mobilya/", "Ölçüye özel mobilya"), ("../../rehber/avrupa-fuar-standi-kurallari/", "Avrupa'da fuar standı kuralları"), ("../../blog/ab-genel-urun-guvenligi-gpsr-mobilya/", "GPSR ve mobilya")],
},
{
 "section": "blog", "slug": "ab-genel-urun-guvenligi-gpsr-mobilya",
 "title": "AB Genel Ürün Güvenliği Yönetmeliği (GPSR): Mobilya Üreticileri İçin Özet",
 "seo_title": "GPSR: AB'ye Mobilya Satışında Ürün Güvenliği | Öder Mimarlık",
 "desc": "AB Genel Ürün Güvenliği Yönetmeliği (EU) 2023/988, 13 Aralık 2024'ten beri geçerli. AB'ye mobilya satanlar için risk analizi ve teknik dosya.",
 "image": "assets/optimized/portfolio/serkan-012-960.webp", "image_alt": "Ölçüye özel mutfak ve dolap uygulaması",
 "answer": "AB Genel Ürün Güvenliği Yönetmeliği (GPSR, (EU) 2023/988) 13 Aralık 2024'ten beri doğrudan uygulanıyor ve mobilya gibi kendine özgü AB mevzuatı olmayan tüketici ürünleri için temel güvenlik çerçevesini oluşturuyor. Üreticiler ürünü piyasaya sunmadan önce risk analizi yapmalı ve teknik dosya hazırlamalıdır.",
 "sections": [
  ("GPSR nedir?", [
   "Avrupa İş Sağlığı ve Güvenliği Ajansı'na göre yönetmelik 13 Aralık 2024'ten beri uygulanıyor ve bir yönetmelik olduğu için üye ülkelerde ayrıca mevzuata aktarılmadan doğrudan geçerli. 2001 tarihli Genel Ürün Güvenliği Direktifi'nin yerini aldı.",
   "Fransız Ekonomi Bakanlığı'nın mobilya notuna göre ev, ofis ve bahçe mobilyaları, mutfak mobilyası ve monte edilecek mobilyalar, özel bir düzenleme yoksa genel güvenlik kurallarına, yani GPSR'ye tabidir."]),
  ("Üreticinin temel yükümlülükleri", [
   "Yönetmelik, ekonomik operatörlerin yalnızca güvenli ürünleri piyasaya sunmasını ister. Üreticiler ürünü piyasaya sunmadan önce risk analizi yapmak ve teknik dosya hazırlamakla yükümlüdür."],
   ["Ürün için risk analizi (devrilme, sıkışma, kırılma, keskin kenar vb.)", "Teknik dosya ve test kayıtları", "Ürün üzerinde veya ambalajında üretici bilgisi ve tanımlama", "Montaj, kullanım ve güvenlik talimatları"]),
  ("Online satış ve pazaryerleri", [
   "GPSR online satılan ürünleri de kapsar ve online pazaryeri sağlayıcılarına yeni görevler verir; bu sağlayıcıların Safety Gate sistemine kaydolması ve tek bir irtibat noktası belirlemesi gerekir. AB'deki pazaryerlerinde mobilya satan firmalar, ürün sayfalarında üretici ve güvenlik bilgilerinin eksiksiz olmasına dikkat etmelidir."]),
  ("Profesyonel ürünler de kapsamda olabilir", [
   "AB Komisyonu'na göre yalnızca profesyonel kullanım için tasarlanmış ama sonradan tüketici pazarına ulaşan ürünler de GPSR'ye uymalıdır. Örneğin bir showroom için üretilen teşhir mobilyasının daha sonra tüketiciye satılması bu kapsama girebilir."]),
  ("Öder Mimarlık'ın yaklaşımı", [
   "Avrupa'daki mağaza, showroom ve ev projeleri için ürettiğimiz ölçüye özel mobilyalarda montaj detaylarını, duvara sabitleme gerektiren üniteleri ve kullanım talimatlarını proje dosyasına ekleriz. Bu yazı genel bilgilendirme amaçlıdır; ürününüz için uyum değerlendirmesini bir uzmanla yapın."]),
 ],
 "faq": [
  ("GPSR ne zamandan beri geçerli?", "13 Aralık 2024'ten beri. Yönetmelik olduğu için tüm AB üye ülkelerinde doğrudan uygulanır."),
  ("Mobilya için CE işareti gerekir mi?", "Mobilya genellikle CE işaretli ürün grubunda değildir; ancak elektrikli veya elektronik parça içeren mobilyalar başka AB mevzuatına girebilir. Kendine özgü kuralı olmayan mobilyalar GPSR'nin genel güvenlik şartlarına tabidir."),
  ("Türkiye'den AB'ye satış yapan küçük firmalar da kapsamda mı?", "AB pazarına tüketici ürünü sunan her ekonomik operatör kapsamdadır. AB'deki satış kanalı ve sorumlu kişi konusunu alıcınız veya bir uzmanla netleştirin."),
 ],
 "sources": [
  ("EU-OSHA – Yönetmelik (EU) 2023/988 Genel Ürün Güvenliği", "https://osha.europa.eu/cs/legislation/directive/regulation-2023988eu-general-product-safety"),
  ("AB Komisyonu Access2Markets – GPSR", "https://trade.ec.europa.eu/access-to-markets/en/news/eus-general-product-safety-regulation-gpsr-new-era-consumer-protection"),
  ("Fransa Ekonomi Bakanlığı – Mobilya ve serbest dolaşım notu", "https://www.entreprises.gouv.fr/files/files/DGE/information-free-movement-goods/Furniture.pdf"),
  ("FIRA – Mobilya sektörü için GPSR rehberi", "https://fira.co.uk/technical-information/regulations/eu-general-product-safety-regulation-guide-for-the-furniture-industry"),
 ],
 "links": [("../../hizmetler/olcuye-ozel-mobilya/", "Ölçüye özel mobilya"), ("../../blog/eudr-ahsap-mobilya-ihracati/", "EUDR ve ahşap mobilya"), ("../../blog/olcuye-ozel-mobilya-mi-hazir-mobilya-mi/", "Ölçüye özel mi, hazır mobilya mı?")],
},
]
