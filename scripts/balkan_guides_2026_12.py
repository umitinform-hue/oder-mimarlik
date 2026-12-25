# -*- coding: utf-8 -*-
"""Avrupa fuar standı kuralları rehberinin Bulgarca, Rumence, Sırpça (Latin) ve Hırvatça sürümleri (26 Aralık 2026).
Kaynaklar İngilizce/Türkçe sürümle aynıdır."""

LANG = "bg"
DATE = "2026-12-26"
DATE_TR = "26.12.2026"
LLMS_HEADING = "## Balkan language guides (December 2026)"

ALT = [("tr", "rehber/avrupa-fuar-standi-kurallari/"), ("en", "en/guides/exhibition-stand-rules-in-europe/"),
       ("bg", "bg/rakovodstva/pravila-za-izlozhbeni-shtandove-v-evropa/"), ("ro", "ro/ghiduri/reguli-standuri-expozitionale-europa/"),
       ("sr", "sr/vodici/pravila-za-sajamske-standove-u-evropi/"), ("hr", "hr/vodici/pravila-za-sajamske-standove-u-europi/"), ("x-default", "en/guides/exhibition-stand-rules-in-europe/")]

SRC = [
 ("Messe Frankfurt – Factsheet: combustible stand materials", "https://eurobike.com/content/dam/messefrankfurt-fairnamic/downloads/exhibitor-guidelines/de/Factsheet-brennbare-Standbaumaterialien.pdf"),
 ("Messe Frankfurt – Factsheet: stand covers", "https://techtextil.messefrankfurt.com/content/dam/messefrankfurt-redaktion/corporate/documents/en/services/technical-information/factsheet-stand-covered-areas.pdf"),
 ("Messe Frankfurt – Factsheet: stand construction approval 2026", "https://iffa.messefrankfurt.com/content/dam/messefrankfurt-redaktion/corporate/documents/en/services/technical-information/factsheet-stand-construction-authorisation-2026.pdf"),
 ("Messe München – Technical exhibitor service", "https://messe-muenchen.de/en/services/trade-fair-participation/technical-exhibitor-service/"),
]
IMG = "assets/rehber/avrupa-fuar-standi-kurallari.webp"

ARTICLES = [
{
 "lang": "bg", "section": "bg/rakovodstva", "slug": "pravila-za-izlozhbeni-shtandove-v-evropa",
 "title": "Правила за изложбени щандове в Европа: клас на горимост, височина и одобрение",
 "seo_title": "Правила за изложбени щандове в Европа | Öder Mimarlık",
 "desc": "Материали за щандове на германски и европейски изложения: клас B1 / EN 13501-1, ограничения на височината и одобрение на щанда. Контролен списък за изложители.",
 "image": IMG, "image_alt": "Изложбен щанд по поръчка",
 "answer": "На изложенията в Германия и в други европейски държави материалите за щанда обикновено трябва да са поне трудногорими (клас B1 по DIN 4102-1 или посочен клас по EN 13501-1). Щандове над стандартната височина, на два етажа или с покрив изискват предварително одобрение. Точните правила са в техническите изисквания на всяко изложбено място, затова проектът трябва да ги следва от самото начало.",
 "sections": [
  ("Клас на горимост на материалите", [
   "Информационният лист на Messe Frankfurt за горими материали изисква строителни материали поне от клас B1 по DIN 4102 или поне B/C s2 d2 по EN 13501-1: трудногорими, без горящи капки и без отделяне на токсични газове.",
   "Над главата изискванията са по-строги. За текстилни покривала Messe Frankfurt изисква B1 с ниско димообразуване или поне клас B (s1, d0) по EN 13501-1. Messe München изисква декоративните материали да отговарят на B1 без горящи капки и с ограничено димообразуване или на EN 13501-1 C-s2, d0, със сертификат от признатa лаборатория."],
   ["Сертификати за клас на горимост на панели и облицовки", "Сертификати за текстил, банери и опънати печати", "Отделен клас за подовата настилка (напр. Cfl-s1)", "Сертификати за изкуствени растения и декорация"]),
  ("Ограничения на височината и одобрение на щанда", [
   "Всяка зала има стандартна височина на конструкцията. За конструкции над нея се изисква одобрение, което не винаги се дава; стени до съседен щанд може да изискват и съгласуване.",
   "Двуетажни щандове, високи конструкции, окачени елементи, покрити зони и подвижни части обикновено изискват одобрение на конструкцията. Messe Frankfurt приема тези заявки по отделен канал; в информационния лист за 2026 г. е посочена такса от 170 € на проверка за конструкции до 4 м без статична проверка."]),
  ("Тавани, евакуационни пътища и пожарогасители", [
   "Затворените тавани могат да пречат на спринклерите и затова изискват разрешение. Затворените стаи и складовете в щанда трябва да спазват разстоянията до евакуационните пътища и маркировката, а някои изложбени места определят и вида на пожарогасителя."]),
  ("Срокове за изложители от чужбина", [
   "Започнете проекта веднага щом получите техническите изисквания и мястото на щанда и подайте заявките за одобрение преди крайния срок на организатора. Добавете време за производство, транспорт и митница; за стоки, които се връщат след изложението, ATA карнетът може да опрости митническите формалности.",
   "Öder Mimarlık изработва щандове в Истанбул за изложения в Турция, на Балканите и в Европа и избира материалите според правилата на изложбеното място още от началото."]),
 ],
 "checklist_title": "Контролен списък за щанд на европейско изложение",
 "checklist": ["Актуални технически изисквания на изложбеното място", "Стандартна височина на залата и граници за одобрение", "Елементи, изискващи одобрение: два етажа, високи конструкции, покрития, окачване", "Сертификати за горимост на всички материали (B1 / EN 13501-1)", "График за монтаж и демонтаж, транспорт и митница"],
 "faq": [
  ("Каква е разликата между B1 и EN 13501-1?", "B1 е класът „трудногорим“ по германския стандарт DIN 4102-1. EN 13501-1 е европейската класификация от A1 до F с допълнителни показатели за дим (s) и капки (d). Изложбените места обикновено приемат едното или другото."),
  ("Нужно ли е одобрение за двуетажен щанд?", "Обикновено да. Двуетажните щандове, конструкциите над стандартната височина, покритите зони и окачените елементи изискват одобрение според техническите изисквания."),
  ("Изработвате ли щандове за изложения в Германия?", "Да. Произвеждаме в Истанбул и монтираме на място в Турция, на Балканите и в Европа, като избираме материали според правилата на изложението."),
 ],
 "sources": SRC, "alternates": ALT,
 "links": [("bg/izlozhbeni-shtandove/", "Изложбени щандове"), ("en/guides/exhibition-stand-rules-in-europe/", "English version"), ("en/guides/ata-carnet-for-trade-fair-goods/", "ATA carnet (EN)")],
},
{
 "lang": "ro", "section": "ro/ghiduri", "slug": "reguli-standuri-expozitionale-europa",
 "title": "Reguli pentru standuri expoziționale în Europa: clasa de reacție la foc, înălțime și aprobare",
 "seo_title": "Reguli pentru standuri expoziționale în Europa | Öder Mimarlık",
 "desc": "Materiale pentru standuri la târgurile din Germania și Europa: clasa B1 / EN 13501-1, limite de înălțime și aprobarea standului. Listă de verificare pentru expozanți.",
 "image": IMG, "image_alt": "Stand expozițional realizat la comandă",
 "answer": "La târgurile din Germania și din alte țări europene, materialele standului trebuie de regulă să fie cel puțin greu inflamabile (clasa B1 conform DIN 4102-1 sau o clasă precizată conform EN 13501-1). Standurile care depășesc înălțimea standard, au două niveluri sau sunt acoperite necesită aprobare prealabilă. Regulile exacte se află în ghidul tehnic al fiecărui centru expozițional, de aceea proiectul trebuie să le respecte de la început.",
 "sections": [
  ("Clasa de reacție la foc a materialelor", [
   "Fișa informativă Messe Frankfurt privind materialele combustibile cere materiale de construcție cel puțin din clasa B1 conform DIN 4102 sau cel puțin B/C s2 d2 conform EN 13501-1: greu inflamabile, fără picături arzânde și fără degajare de gaze toxice.",
   "Deasupra capului cerințele sunt mai stricte. Pentru acoperirile textile, Messe Frankfurt cere B1 cu fum redus sau cel puțin clasa B (s1, d0) conform EN 13501-1. Messe München cere ca materialele decorative să îndeplinească B1, fără picături arzânde și cu fum limitat, sau EN 13501-1 C-s2, d0, cu certificat de la un laborator recunoscut."],
   ["Certificate de reacție la foc pentru panouri și placări", "Certificate pentru textile, bannere și printuri tensionate", "Clasă separată pentru pardoseală (de ex. Cfl-s1)", "Certificate pentru plante artificiale și decor"]),
  ("Limite de înălțime și aprobarea standului", [
   "Fiecare hală are o înălțime standard de construcție. Pentru structurile care o depășesc este necesară aprobare, care nu se acordă întotdeauna; pereții lângă un stand vecin pot necesita și acordul acestuia.",
   "Standurile pe două niveluri, structurile înalte, elementele suspendate, zonele acoperite și piesele mobile necesită de regulă aprobarea construcției. Messe Frankfurt gestionează aceste cereri printr-un canal separat; fișa pentru 2026 menționează o taxă de 170 € per inspecție pentru structuri de până la 4 m fără verificare statică."]),
  ("Tavane, căi de evacuare și stingătoare", [
   "Tavanele închise pot bloca sprinklerele și de aceea necesită permisiune. Camerele închise și depozitele din stand trebuie să respecte distanțele până la căile de evacuare și semnalizarea, iar unele centre stabilesc și tipul stingătorului."]),
  ("Calendar pentru expozanții din străinătate", [
   "Începeți proiectul imediat ce aveți ghidul tehnic și locul standului și trimiteți cererile de aprobare înainte de termenul organizatorului. Adăugați timp pentru producție, transport și vamă; pentru bunurile care revin după târg, carnetul ATA poate simplifica formalitățile vamale.",
   "Öder Mimarlık realizează standuri în Istanbul pentru târguri din Turcia, Balcani și Europa și alege materialele conform regulilor centrului expozițional încă de la început."]),
 ],
 "checklist_title": "Listă de verificare pentru un stand la un târg european",
 "checklist": ["Ghidul tehnic actual al centrului expozițional", "Înălțimea standard a halei și limitele de aprobare", "Elemente care necesită aprobare: două niveluri, structuri înalte, acoperiri, suspendări", "Certificate de reacție la foc pentru toate materialele (B1 / EN 13501-1)", "Calendar de montaj și demontaj, transport și vamă"],
 "faq": [
  ("Care este diferența dintre B1 și EN 13501-1?", "B1 este clasa „greu inflamabil” din standardul german DIN 4102-1. EN 13501-1 este clasificarea europeană de la A1 la F, cu indicatori suplimentari pentru fum (s) și picături (d). Centrele acceptă de obicei una dintre ele."),
  ("Este necesară aprobare pentru un stand pe două niveluri?", "De regulă, da. Standurile pe două niveluri, structurile peste înălțimea standard, zonele acoperite și elementele suspendate necesită aprobare conform ghidului tehnic."),
  ("Realizați standuri pentru târguri din Germania?", "Da. Producem în Istanbul și montăm la fața locului în Turcia, Balcani și Europa, alegând materialele conform regulilor târgului."),
 ],
 "sources": SRC, "alternates": ALT,
 "links": [("ro/standuri-expozitionale/", "Standuri expoziționale"), ("en/guides/exhibition-stand-rules-in-europe/", "English version"), ("en/guides/ata-carnet-for-trade-fair-goods/", "ATA carnet (EN)")],
},
{
 "lang": "sr", "section": "sr/vodici", "slug": "pravila-za-sajamske-standove-u-evropi",
 "title": "Pravila za sajamske standove u Evropi: klasa gorivosti, visina i odobrenje",
 "seo_title": "Pravila za sajamske standove u Evropi | Öder Mimarlık",
 "desc": "Materijali za standove na sajmovima u Nemačkoj i Evropi: klasa B1 / EN 13501-1, ograničenja visine i odobrenje standa. Kontrolna lista za izlagače.",
 "image": IMG, "image_alt": "Sajamski stand izrađen po meri",
 "answer": "Na sajmovima u Nemačkoj i drugim evropskim zemljama materijali za stand obično moraju biti najmanje teško zapaljivi (klasa B1 prema DIN 4102-1 ili navedena klasa prema EN 13501-1). Standovi viši od standardne visine, na dva nivoa ili natkriveni zahtevaju prethodno odobrenje. Tačna pravila nalaze se u tehničkim smernicama svakog sajamskog centra, pa projekat treba da ih prati od početka.",
 "sections": [
  ("Klasa gorivosti materijala", [
   "Informativni list Messe Frankfurt o zapaljivim materijalima zahteva građevinske materijale najmanje klase B1 prema DIN 4102 ili najmanje B/C s2 d2 prema EN 13501-1: teško zapaljive, bez gorućih kapi i bez oslobađanja otrovnih gasova.",
   "Iznad visine glave zahtevi su stroži. Za tekstilne pokrivače Messe Frankfurt traži B1 sa malo dima ili najmanje klasu B (s1, d0) prema EN 13501-1. Messe München zahteva da dekorativni materijali ispunjavaju B1 bez gorućih kapi i sa ograničenim dimom ili EN 13501-1 C-s2, d0, uz sertifikat priznate laboratorije."],
   ["Sertifikati o klasi gorivosti za panele i obloge", "Sertifikati za tekstil, banere i zategnute printove", "Posebna klasa za podnu oblogu (npr. Cfl-s1)", "Sertifikati za veštačke biljke i dekor"]),
  ("Ograničenja visine i odobrenje standa", [
   "Svaka hala ima standardnu visinu konstrukcije. Za konstrukcije iznad nje potrebno je odobrenje, koje se ne daje uvek; zidovi uz susedni stand mogu zahtevati i saglasnost suseda.",
   "Standovi na dva nivoa, visoke konstrukcije, viseći elementi, natkriveni prostori i pokretni delovi obično zahtevaju odobrenje konstrukcije. Messe Frankfurt ove zahteve prima posebnim kanalom; informativni list za 2026. navodi naknadu od 170 € po pregledu za konstrukcije do 4 m bez statičke provere."]),
  ("Plafoni, evakuacioni putevi i protivpožarni aparati", [
   "Zatvoreni plafoni mogu blokirati sprinklere, pa zahtevaju dozvolu. Zatvorene prostorije i magacini u standu moraju poštovati udaljenosti do evakuacionih puteva i oznake, a neki sajmovi propisuju i vrstu protivpožarnog aparata."]),
  ("Rokovi za izlagače iz inostranstva", [
   "Počnite projekat čim dobijete tehničke smernice i lokaciju standa i podnesite zahteve za odobrenje pre roka organizatora. Dodajte vreme za proizvodnju, transport i carinu; za robu koja se vraća posle sajma ATA karnet može pojednostaviti carinske formalnosti.",
   "Öder Mimarlık izrađuje standove u Istanbulu za sajmove u Turskoj, na Balkanu i u Evropi i bira materijale prema pravilima sajma od samog početka."]),
 ],
 "checklist_title": "Kontrolna lista za stand na evropskom sajmu",
 "checklist": ["Aktuelne tehničke smernice sajamskog centra", "Standardna visina hale i granice za odobrenje", "Elementi koji zahtevaju odobrenje: dva nivoa, visoke konstrukcije, pokrivači, vešanje", "Sertifikati o gorivosti za sve materijale (B1 / EN 13501-1)", "Raspored montaže i demontaže, transport i carina"],
 "faq": [
  ("Koja je razlika između B1 i EN 13501-1?", "B1 je klasa „teško zapaljivo“ prema nemačkom standardu DIN 4102-1. EN 13501-1 je evropska klasifikacija od A1 do F, sa dodatnim oznakama za dim (s) i kapi (d). Sajmovi obično prihvataju jednu ili drugu."),
  ("Da li je potrebno odobrenje za stand na dva nivoa?", "Obično da. Standovi na dva nivoa, konstrukcije iznad standardne visine, natkriveni prostori i viseći elementi zahtevaju odobrenje prema tehničkim smernicama."),
  ("Da li izrađujete standove za sajmove u Nemačkoj?", "Da. Proizvodimo u Istanbulu i montiramo na licu mesta u Turskoj, na Balkanu i u Evropi, birajući materijale prema pravilima sajma."),
 ],
 "sources": SRC, "alternates": ALT,
 "links": [("sr/sajamski-standovi/", "Sajamski standovi"), ("en/guides/exhibition-stand-rules-in-europe/", "English version"), ("en/guides/ata-carnet-for-trade-fair-goods/", "ATA carnet (EN)")],
},
{
 "lang": "hr", "section": "hr/vodici", "slug": "pravila-za-sajamske-standove-u-europi",
 "title": "Pravila za sajamske štandove u Europi: razred gorivosti, visina i odobrenje",
 "seo_title": "Pravila za sajamske štandove u Europi | Öder Mimarlık",
 "desc": "Materijali za štandove na sajmovima u Njemačkoj i Europi: razred B1 / EN 13501-1, ograničenja visine i odobrenje štanda. Kontrolni popis za izlagače.",
 "image": IMG, "image_alt": "Sajamski štand izrađen po mjeri",
 "answer": "Na sajmovima u Njemačkoj i drugim europskim zemljama materijali za štand obično moraju biti barem teško zapaljivi (razred B1 prema DIN 4102-1 ili navedeni razred prema EN 13501-1). Štandovi viši od standardne visine, na dvije etaže ili natkriveni zahtijevaju prethodno odobrenje. Točna pravila nalaze se u tehničkim smjernicama svakog sajmišta, pa projekt treba od početka slijediti ta pravila.",
 "sections": [
  ("Razred gorivosti materijala", [
   "Informativni list Messe Frankfurt o zapaljivim materijalima zahtijeva građevne materijale barem razreda B1 prema DIN 4102 ili barem B/C s2 d2 prema EN 13501-1: teško zapaljive, bez gorućih kapljica i bez oslobađanja otrovnih plinova.",
   "Iznad visine glave zahtjevi su stroži. Za tekstilne pokrove Messe Frankfurt traži B1 s malo dima ili barem razred B (s1, d0) prema EN 13501-1. Messe München zahtijeva da dekorativni materijali ispunjavaju B1 bez gorućih kapljica i s ograničenim dimom ili EN 13501-1 C-s2, d0, uz certifikat priznatog laboratorija."],
   ["Certifikati o razredu gorivosti za panele i obloge", "Certifikati za tekstil, bannere i napete printove", "Poseban razred za podnu oblogu (npr. Cfl-s1)", "Certifikati za umjetne biljke i dekor"]),
  ("Ograničenja visine i odobrenje štanda", [
   "Svaka hala ima standardnu visinu konstrukcije. Za konstrukcije iznad nje potrebno je odobrenje, koje se ne daje uvijek; zidovi uz susjedni štand mogu zahtijevati i suglasnost susjeda.",
   "Štandovi na dvije etaže, visoke konstrukcije, ovješeni elementi, natkriveni prostori i pokretni dijelovi obično zahtijevaju odobrenje konstrukcije. Messe Frankfurt te zahtjeve prima posebnim kanalom; informativni list za 2026. navodi naknadu od 170 € po pregledu za konstrukcije do 4 m bez statičke provjere."]),
  ("Stropovi, evakuacijski putovi i vatrogasni aparati", [
   "Zatvoreni stropovi mogu blokirati sprinklere pa zahtijevaju dopuštenje. Zatvorene prostorije i skladišta u štandu moraju poštovati udaljenosti do evakuacijskih putova i oznake, a neka sajmišta propisuju i vrstu vatrogasnog aparata."]),
  ("Rokovi za izlagače iz inozemstva", [
   "Počnite projekt čim dobijete tehničke smjernice i lokaciju štanda te podnesite zahtjeve za odobrenje prije roka organizatora. Dodajte vrijeme za proizvodnju, prijevoz i carinu; za robu koja se vraća nakon sajma ATA karnet može pojednostaviti carinske formalnosti.",
   "Öder Mimarlık izrađuje štandove u Istanbulu za sajmove u Turskoj, na Balkanu i u Europi te od početka bira materijale prema pravilima sajmišta."]),
 ],
 "checklist_title": "Kontrolni popis za štand na europskom sajmu",
 "checklist": ["Aktualne tehničke smjernice sajmišta", "Standardna visina hale i granice za odobrenje", "Elementi koji zahtijevaju odobrenje: dvije etaže, visoke konstrukcije, pokrovi, ovjes", "Certifikati o gorivosti za sve materijale (B1 / EN 13501-1)", "Raspored montaže i demontaže, prijevoz i carina"],
 "faq": [
  ("Koja je razlika između B1 i EN 13501-1?", "B1 je razred „teško zapaljivo“ prema njemačkoj normi DIN 4102-1. EN 13501-1 je europska klasifikacija od A1 do F, s dodatnim oznakama za dim (s) i kapljice (d). Sajmišta obično prihvaćaju jednu ili drugu."),
  ("Je li potrebno odobrenje za štand na dvije etaže?", "Obično da. Štandovi na dvije etaže, konstrukcije iznad standardne visine, natkriveni prostori i ovješeni elementi zahtijevaju odobrenje prema tehničkim smjernicama."),
  ("Izrađujete li štandove za sajmove u Njemačkoj?", "Da. Proizvodimo u Istanbulu i montiramo na licu mjesta u Turskoj, na Balkanu i u Europi, birajući materijale prema pravilima sajma."),
 ],
 "sources": SRC, "alternates": ALT,
 "links": [("hr/sajamski-standovi/", "Sajamski štandovi"), ("en/guides/exhibition-stand-rules-in-europe/", "English version"), ("en/guides/ata-carnet-for-trade-fair-goods/", "ATA carnet (EN)")],
},
]
