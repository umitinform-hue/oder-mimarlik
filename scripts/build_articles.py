# -*- coding: utf-8 -*-
"""Rehber/blog yazılarını mevcut rehber şablonuyla üretir ve hub sayfalarına, site haritasına, llms.txt'ye ekler.
Kullanım: python3 scripts/build_articles.py [veri_modülü]  (ör. articles_2026_12b, en_guides_2026_12)
Veri modülünde LANG = "en" ise sayfalar İngilizce etiketlerle ve section yoluna göre (ör. en/guides) üretilir.
"links" içindeki adresler "../" ile başlıyorsa olduğu gibi, değilse site köküne göre yazılır."""
import html, importlib, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
_mod = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "articles_2026_12")
ARTICLES, DATE, DATE_TR = _mod.ARTICLES, _mod.DATE, _mod.DATE_TR
LANG = getattr(_mod, "LANG", "tr")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://odermimarlik.com/"
ORG = {"@type": "Organization", "name": "Öder Mimarlık", "url": SITE,
       "logo": SITE + "assets/logo/oder-yapi-mimarlik-mobilya-v2.webp",
       "parentOrganization": {"@type": "Organization", "name": "ÖDER GROUP", "url": "https://www.odergroup.com.tr"}}
T_ALL = {
 "tr": dict(wa="https://wa.me/905345472239?text=Merhaba%2C%20proje%20hizmeti%20i%C3%A7in%20g%C3%B6r%C3%BC%C5%9Fmek%20istiyorum.", home="Ana sayfa", home_href="",
            label={"rehber": "Rehberler", "blog": "Blog"}, eyebrow={"rehber": "REHBER", "blog": "BLOG"}, nav=[("rehber/", "Rehberler"), ("blog/", "Blog")],
            nav_cta="Proje görüşmesi başlat ↗", brand="Öder Mimarlık ana sayfa", crumbs="Sayfa yolu", pub="Yayın", short="Kısa cevap", toc="İçindekiler",
            faq="Sık sorulan sorular", src="Kaynaklar", src_intro="Bilgiler {d} itibarıyla aşağıdaki resmî ve uzman kaynaklardan derlenmiştir.",
            cta_h="Projenizi birlikte planlayalım", cta_p="Şehir/ülke, proje türü ve yaklaşık ölçüleri paylaşın; ihtiyacınıza uygun ilk görüşme akışını hazırlayalım.",
            cta_wa="WhatsApp’tan yazın ↗", cta_tel="Telefonla arayın: +90 534 547 22 39", cta_form="Proje formuna geçin ↗", form="#iletisim",
            rel="İlgili sayfalar", oth="Diğer yeni yazılar", rail_label="Hızlı iletişim", rail="Projenizi yarına bırakmayın.", call="Ara",
            foot1="© 2026 Öder Mimarlık · Öder Mimarlık, ÖDER GROUP markasıdır.", hours="Çalışma saatleri 09:00–18:00",
            foot_links=[("rehber/", "Rehberler"), ("blog/", "Blog"), ("#hizmetler", "Hizmetler")], locale="tr_TR"),
 "en": dict(wa="https://wa.me/905345472239?text=Hello%2C%20I%20would%20like%20to%20discuss%20a%20project.", home="Home", home_href="en/",
            label={"en/guides": "Guides"}, eyebrow={"en/guides": "GUIDE"},
            nav=[("en/guides/", "Guides"), ("en/exhibition-stand-design-istanbul/", "Exhibition stands"), ("en/interior-design-furniture/", "Interiors")],
            nav_cta="Request a quote ↗", brand="Öder Mimarlık home", crumbs="Breadcrumb", pub="Published", short="Short answer", toc="Contents",
            faq="Frequently asked questions", src="Sources", src_intro="Compiled from the official and expert sources below as of {d}.",
            cta_h="Plan your project with us", cta_p="Share the country and city, the project type and the approximate size; we will reply with a first plan and the next steps.",
            cta_wa="Message us on WhatsApp ↗", cta_tel="Call +90 534 547 22 39", cta_form="Go to the quote form ↗", form="en/exhibition-stand-design-istanbul/#teklif",
            rel="Related pages", oth="More guides", rail_label="Quick contact", rail="Planning a project?", call="Call",
            foot1="© 2026 Öder Mimarlık · Öder Mimarlık is a brand of ÖDER GROUP.", hours="Office hours 09:00–18:00 (GMT+3)",
            foot_links=[("en/guides/", "Guides"), ("en/exhibition-stand-design-istanbul/", "Exhibition stand design"), ("en/interior-design-furniture/", "Interior design & custom furniture")], locale="en_GB"),
 "bg": dict(wa="https://wa.me/905345472239", home='Начало', home_href="bg/",
            label={'bg/rakovodstva': 'Ръководства'}, eyebrow={'bg/rakovodstva': 'РЪКОВОДСТВО'}, nav=[('bg/izlozhbeni-shtandove/', 'Изложбени щандове')],
            nav_cta='Заявете оферта ↗', brand='Öder Mimarlık начало', crumbs='Навигация', pub='Публикувано', short='Кратък отговор', toc='Съдържание',
            faq='Често задавани въпроси', src='Източници', src_intro='Събрано от посочените по-долу официални и експертни източници към {d}.',
            cta_h='Нека планираме вашия проект', cta_p='Посочете държава и град, вида на проекта и приблизителния размер; ще ви изпратим първи план и следващите стъпки.',
            cta_wa='Пишете ни в WhatsApp ↗', cta_tel='Обадете се: +90 534 547 22 39', cta_form='Към формата за оферта ↗', form="bg/izlozhbeni-shtandove/#teklif",
            rel='Свързани страници', oth='Още ръководства', rail_label='Бърз контакт', rail='Планирате проект?', call='Обаждане',
            foot1='© 2026 Öder Mimarlık · Öder Mimarlık е марка на ÖDER GROUP.', hours='Работно време 09:00–18:00 (GMT+3)',
            foot_links=[('bg/izlozhbeni-shtandove/', 'Изложбени щандове'), ("en/guides/", "Guides (EN)")], locale="bg_BG"),
 "ro": dict(wa="https://wa.me/905345472239", home='Acasă', home_href="ro/",
            label={'ro/ghiduri': 'Ghiduri'}, eyebrow={'ro/ghiduri': 'GHID'}, nav=[('ro/standuri-expozitionale/', 'Standuri expoziționale')],
            nav_cta='Solicitați ofertă ↗', brand='Öder Mimarlık acasă', crumbs='Navigare', pub='Publicat', short='Răspuns scurt', toc='Cuprins',
            faq='Întrebări frecvente', src='Surse', src_intro='Compilat din sursele oficiale și de specialitate de mai jos, la data de {d}.',
            cta_h='Să planificăm proiectul dumneavoastră', cta_p='Indicați țara și orașul, tipul proiectului și dimensiunea aproximativă; vă trimitem un prim plan și pașii următori.',
            cta_wa='Scrieți-ne pe WhatsApp ↗', cta_tel='Sunați: +90 534 547 22 39', cta_form='Mergeți la formularul de ofertă ↗', form="ro/standuri-expozitionale/#teklif",
            rel='Pagini conexe', oth='Alte ghiduri', rail_label='Contact rapid', rail='Planificați un proiect?', call='Sunați',
            foot1='© 2026 Öder Mimarlık · Öder Mimarlık este o marcă ÖDER GROUP.', hours='Program 09:00–18:00 (GMT+3)',
            foot_links=[('ro/standuri-expozitionale/', 'Standuri expoziționale'), ("en/guides/", "Guides (EN)")], locale="ro_RO"),
 "sr": dict(wa="https://wa.me/905345472239", home='Početna', home_href="sr/",
            label={'sr/vodici': 'Vodiči'}, eyebrow={'sr/vodici': 'VODIČ'}, nav=[('sr/sajamski-standovi/', 'Sajamski standovi')],
            nav_cta='Zatražite ponudu ↗', brand='Öder Mimarlık početna', crumbs='Navigacija', pub='Objavljeno', short='Kratak odgovor', toc='Sadržaj',
            faq='Česta pitanja', src='Izvori', src_intro='Sastavljeno iz zvaničnih i stručnih izvora navedenih ispod, zaključno sa {d}.',
            cta_h='Isplanirajmo vaš projekat', cta_p='Navedite državu i grad, vrstu projekta i približnu veličinu; poslaćemo vam prvi plan i sledeće korake.',
            cta_wa='Pišite nam na WhatsApp ↗', cta_tel='Pozovite: +90 534 547 22 39', cta_form='Idite na formular za ponudu ↗', form="sr/sajamski-standovi/#teklif",
            rel='Povezane stranice', oth='Još vodiča', rail_label='Brzi kontakt', rail='Planirate projekat?', call='Pozovite',
            foot1='© 2026 Öder Mimarlık · Öder Mimarlık je brend kompanije ÖDER GROUP.', hours='Radno vreme 09:00–18:00 (GMT+3)',
            foot_links=[('sr/sajamski-standovi/', 'Sajamski standovi'), ("en/guides/", "Guides (EN)")], locale="sr_RS"),
 "hr": dict(wa="https://wa.me/905345472239", home='Početna', home_href="hr/",
            label={'hr/vodici': 'Vodiči'}, eyebrow={'hr/vodici': 'VODIČ'}, nav=[('hr/sajamski-standovi/', 'Sajamski štandovi')],
            nav_cta='Zatražite ponudu ↗', brand='Öder Mimarlık početna', crumbs='Navigacija', pub='Objavljeno', short='Kratki odgovor', toc='Sadržaj',
            faq='Česta pitanja', src='Izvori', src_intro='Sastavljeno iz službenih i stručnih izvora navedenih u nastavku, zaključno s {d}.',
            cta_h='Isplanirajmo vaš projekt', cta_p='Navedite državu i grad, vrstu projekta i približnu veličinu; poslat ćemo vam prvi plan i sljedeće korake.',
            cta_wa='Pišite nam na WhatsApp ↗', cta_tel='Nazovite: +90 534 547 22 39', cta_form='Idite na obrazac za ponudu ↗', form="hr/sajamski-standovi/#teklif",
            rel='Povezane stranice', oth='Još vodiča', rail_label='Brzi kontakt', rail='Planirate projekt?', call='Nazovite',
            foot1='© 2026 Öder Mimarlık · Öder Mimarlık je brand tvrtke ÖDER GROUP.', hours='Radno vrijeme 09:00–18:00 (GMT+3)',
            foot_links=[('hr/sajamski-standovi/', 'Sajamski štandovi'), ("en/guides/", "Guides (EN)")], locale="hr_HR"),
}

T = T_ALL[LANG]
WA = T["wa"]
e = html.escape

def slugify(t):
    t = t.replace("ı", "i").replace("İ", "i")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def page(a, others):
    LANG = a.get("lang", globals()["LANG"]); T = T_ALL[LANG]; WA = T["wa"]
    sec = a["section"]; url = f"{SITE}{sec}/{a['slug']}/"
    up = "../" * (sec.count("/") + 2)  # sayfa klasöründen site köküne
    label = T["label"][sec]; eyebrow = T["eyebrow"][sec]
    img = SITE + a["image"]
    art = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
           "image": [img], "datePublished": DATE, "dateModified": DATE, "inLanguage": LANG, "mainEntityOfPage": url,
           "author": ORG, "publisher": ORG}
    if a["sources"]:
        art["citation"] = [u for _, u in a["sources"]]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Öder Mimarlık", "item": SITE + T["home_href"]},
        {"@type": "ListItem", "position": 2, "name": label, "item": f"{SITE}{sec}/"},
        {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": LANG, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faq"]]}
    toc, body = [], []
    for item in a["sections"]:
        h, paras = item[0], item[1]; bullets = item[2] if len(item) > 2 else None
        hid = slugify(h); toc.append(f'<li><a href="#{hid}">{e(h)}</a></li>')
        body.append(f'<h2 id="{hid}">{e(h)}</h2>' + "".join(f"<p>{e(p)}</p>" for p in paras)
                    + (("<ul>" + "".join(f"<li>{e(b)}</li>" for b in bullets) + "</ul>") if bullets else ""))
    if a.get("checklist"):
        cid = slugify(a["checklist_title"]); toc.append(f'<li><a href="#{cid}">{e(a["checklist_title"])}</a></li>')
        body.append(f'<h2 id="{cid}">{e(a["checklist_title"])}</h2><ul>' + "".join(f"<li>{e(c)}</li>" for c in a["checklist"]) + "</ul>")
    toc.append(f'<li><a href="#sss">{T["faq"]}</a></li>')
    src = ""
    if a["sources"]:
        toc.append(f'<li><a href="#kaynaklar">{T["src"]}</a></li>')
        src = (f'<section id="kaynaklar" class="article-faq"><h2>{T["src"]}</h2><p>{e(T["src_intro"].format(d=DATE_TR))}</p><ul>'
               + "".join(f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in a["sources"]) + "</ul></section>")
    faqh = "".join(f"<details><summary>{e(q)}</summary><p>{e(ans)}</p></details>" for q, ans in a["faq"])
    lk = lambda h: h if h.startswith("../") else up + h
    rel = "".join(f'<li><a href="{lk(h)}">{e(t)}</a></li>' for h, t in a["links"])
    others = [o for o in others if o.get("lang", globals()["LANG"]) == LANG]
    oth = "".join(f'<li><a href="{up}{o["section"]}/{o["slug"]}/">{e(o["title"])}</a></li>' for o in others)
    othbox = f'<div><h2>{T["oth"]}</h2><ul>{oth}</ul></div>' if oth else ""
    navl = "".join(f'<a href="{up}{h}">{e(t)}</a>' for h, t in T["nav"])
    footl = " · ".join(f'<a href="{up}{h}">{e(t)}</a>' for h, t in T["foot_links"])
    hero = up + a["image"]
    alts = "".join(f'\n<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in a.get("alternates", []))
    if a.get("alternates") and not any(l == "x-default" for l, _ in a["alternates"]):
        xd = next((p for l, p in a["alternates"] if l.startswith("tr")), a["alternates"][0][1])
        alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{xd}">'
    return f'''<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(a["seo_title"])}</title>
<meta name="description" content="{e(a["desc"])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">{alts}
<meta property="og:type" content="article">
<meta property="og:locale" content="{T["locale"]}">
<meta property="og:site_name" content="Öder Mimarlık">
<meta property="og:title" content="{e(a["seo_title"])}">
<meta property="og:description" content="{e(a["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{up}service.css?v=20261208">
<link rel="icon" href="{up}favicon.png" type="image/png">
<script type="application/ld+json">{json.dumps(art, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script>
<meta property="article:published_time" content="{DATE}">
<link rel="preload" as="image" href="{hero}" fetchpriority="high">
<!-- Öder Mimarlık için ayrı Google Tag Manager containerı -->
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}</script>
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','GTM-WMPNP7JJ');</script>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WMPNP7JJ" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>
<div class="service-shell">
<nav class="service-nav"><a aria-label="{T["brand"]}" class="service-brand brand-lockup" href="{up}{T["home_href"]}"><img class="brand-logo" alt="Öder Yapı &amp; Mimarlık &amp; Mobilya logosu" src="{up}assets/logo/oder-yapi-mimarlik-mobilya-v2.webp" width="1537" height="256"></a><span class="nav-links">{navl}<a class="back-link" href="{up}{T["form"]}" data-cta="nav_form">{T["nav_cta"]}</a></span></nav>
<main><article class="article">
<nav class="crumbs" aria-label="{T["crumbs"]}"><a href="{up}{T["home_href"]}">{T["home"]}</a> › <a href="{up}{sec}/">{label}</a> › <span>{e(a["title"])}</span></nav>
<header class="article-head"><div class="eyebrow">{eyebrow} · ÖDER MİMARLIK</div><h1>{e(a["title"])}</h1><p class="article-meta">{T["pub"]}: <time datetime="{DATE}">{DATE_TR}</time> · Öder Mimarlık</p></header>
<img class="article-hero" src="{hero}" alt="{e(a["image_alt"])}" width="960" height="600" fetchpriority="high" decoding="async">
<div class="article-answer"><b>{T["short"]}</b><p>{e(a["answer"])}</p></div>
<nav class="article-toc" aria-label="{T["toc"]}"><b>{T["toc"]}</b><ol>{"".join(toc)}</ol></nav>
<div class="article-body">{"".join(body)}</div>
<section class="article-cta"><h2>{T["cta_h"]}</h2><p>{T["cta_p"]}</p><a class="button" href="{WA}" data-cta="article_whatsapp">{T["cta_wa"]}</a> <a class="button button-line" href="tel:+905345472239">{T["cta_tel"]}</a> <a class="button button-line" href="{up}{T["form"]}" data-cta="article_form">{T["cta_form"]}</a></section>
<section id="sss" class="article-faq"><h2>{T["faq"]}</h2>{faqh}</section>
{src}
<section class="article-links"><div><h2>{T["rel"]}</h2><ul>{rel}</ul></div>{othbox}</section>
</article></main>
<footer class="service-footer">
<p>{T["foot1"]}</p>
<p>Barbaros Mah. Lale Sk. Ağaoğlu My Office No:2 İç Kapı:13, 34746 Ataşehir / İstanbul · {T["hours"]}</p>
<p><a href="tel:+905345472239">+90 534 547 22 39</a> · <a href="https://wa.me/905345472239" rel="noopener" target="_blank">WhatsApp</a> · <a href="mailto:info@odergroup.com.tr">info@odergroup.com.tr</a> · <a href="https://www.instagram.com/odermimarlik/" rel="noopener" target="_blank">Instagram</a> · <a href="https://www.odergroup.com.tr/" rel="noopener" target="_blank">ÖDER GROUP</a></p>
<p>{footl}</p>
</footer>
</div>
<div aria-label="{T["rail_label"]}" class="conversion-rail"><span>{T["rail"]}</span><a href="tel:+905345472239">{T["call"]}</a><a href="{WA}" rel="noopener" target="_blank">WhatsApp</a></div>
<script>(function(){{var d=window.dataLayer=window.dataLayer||[];function t(n,x){{x=x||{{}};x.event="oder_"+n;x.page_type="{sec.split("/")[-1]}";d.push(x);}}document.querySelectorAll('a[href^="tel:"],a[href*="wa.me"],a[href^="mailto:"]').forEach(function(a){{a.addEventListener("click",function(){{t(a.href.indexOf("wa.me")>-1?"whatsapp_click":a.href.indexOf("tel:")===0?"phone_click":"email_click",{{link_url:a.href}})}})}});document.querySelectorAll("[data-cta]").forEach(function(a){{a.addEventListener("click",function(){{t("cta_click",{{cta:a.getAttribute("data-cta")}})}})}})}})();</script>
</body>
</html>
'''

def card(a, up):
    return (f'<a class="hub-card" href="{a["slug"]}/"><img src="{up}{a["image"]}" alt="{e(a["image_alt"])}" width="960" height="600" loading="lazy" decoding="async">'
            f'<span><b>{e(a["title"])}</b><small>{e(a["desc"])}</small></span></a>')

def main():
    for a in ARTICLES:
        others = [o for o in ARTICLES if o is not a]
        d = os.path.join(ROOT, a["section"], a["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(page(a, others))
    for sec in sorted({a["section"] for a in ARTICLES}):
        p = os.path.join(ROOT, sec, "index.html")
        if not os.path.exists(p):
            continue
        s = open(p).read(); up = "../" * (sec.count("/") + 1)
        new = "".join(card(a, up) for a in ARTICLES if a["section"] == sec and f'href="{a["slug"]}/"' not in s)
        if new:
            s = s.replace('<div class="hub-grid">', '<div class="hub-grid">' + new, 1); open(p, "w").write(s)
    sm = os.path.join(ROOT, "sitemap.xml"); s = open(sm).read(); add = ""
    for a in ARTICLES:
        loc = f"{SITE}{a['section']}/{a['slug']}/"
        if loc not in s:
            alts = list(a.get("alternates", []))
            if alts and not any(l == "x-default" for l, _ in alts):
                alts.append(("x-default", next((p for l, p in alts if l.startswith("tr")), alts[0][1])))
            xl = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{p}"/>' for l, p in alts)
            add += f"  <url><loc>{loc}</loc><lastmod>{DATE}</lastmod><changefreq>monthly</changefreq><priority>0.6</priority>{xl}</url>\n"
    if add:
        s = s.replace("</urlset>", add + "</urlset>"); open(sm, "w").write(s)
    ll = os.path.join(ROOT, "llms.txt"); s = open(ll).read(); add = ""
    head = getattr(_mod, "LLMS_HEADING", "## Güncel rehber ve blog yazıları (Aralık 2026)")
    for a in ARTICLES:
        loc = f"{SITE}{a['section']}/{a['slug']}/"
        if loc not in s:
            add += f"- [{a['title']}]({loc}): {a['desc']}\n"
    if add:
        s = s.rstrip("\n") + ("\n" if head in s else f"\n\n{head}\n") + add; open(ll, "w").write(s)

if __name__ == "__main__":
    main()
