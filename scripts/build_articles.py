# -*- coding: utf-8 -*-
"""Rehber/blog yazılarını mevcut rehber şablonuyla üretir ve hub sayfalarına, site haritasına, llms.txt'ye ekler.
Kullanım: python3 scripts/build_articles.py [veri_modülü]  (ör. articles_2026_12b)"""
import html, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
import importlib
_mod = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else 'articles_2026_12')
ARTICLES, DATE, DATE_TR = _mod.ARTICLES, _mod.DATE, _mod.DATE_TR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://odermimarlik.com/"
ORG = {"@type": "Organization", "name": "Öder Mimarlık", "url": SITE,
       "logo": SITE + "assets/logo/oder-yapi-mimarlik-mobilya-v2.webp",
       "parentOrganization": {"@type": "Organization", "name": "ÖDER GROUP", "url": "https://www.odergroup.com.tr"}}
WA = "https://wa.me/905345472239?text=Merhaba%2C%20proje%20hizmeti%20i%C3%A7in%20g%C3%B6r%C3%BC%C5%9Fmek%20istiyorum."
e = html.escape

def slugify(t):
    t = t.replace("ı", "i").replace("İ", "i")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def page(a, others):
    sec = a["section"]; url = f"{SITE}{sec}/{a['slug']}/"
    label = "Rehberler" if sec == "rehber" else "Blog"
    eyebrow = "REHBER" if sec == "rehber" else "BLOG"
    img = SITE + a["image"]
    art = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
           "image": [img], "datePublished": DATE, "dateModified": DATE, "inLanguage": "tr", "mainEntityOfPage": url,
           "author": ORG, "publisher": ORG}
    if a["sources"]:
        art["citation"] = [u for _, u in a["sources"]]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Öder Mimarlık", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": label, "item": f"{SITE}{sec}/"},
        {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "tr", "mainEntity": [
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
    toc.append('<li><a href="#sss">Sık sorulan sorular</a></li>')
    if a["sources"]:
        toc.append('<li><a href="#kaynaklar">Kaynaklar</a></li>')
    src = ""
    if a["sources"]:
        src = ('<section id="kaynaklar" class="article-faq"><h2>Kaynaklar</h2><p>Bilgiler ' + DATE_TR + ' itibarıyla aşağıdaki resmî ve uzman kaynaklardan derlenmiştir.</p><ul>'
               + "".join(f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in a["sources"]) + "</ul></section>")
    faqh = "".join(f"<details><summary>{e(q)}</summary><p>{e(ans)}</p></details>" for q, ans in a["faq"])
    rel = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in a["links"])
    oth = "".join(f'<li><a href="../../{o["section"]}/{o["slug"]}/">{e(o["title"])}</a></li>' for o in others)
    hero = "../../" + a["image"]
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(a["seo_title"])}</title>
<meta name="description" content="{e(a["desc"])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="Öder Mimarlık">
<meta property="og:title" content="{e(a["seo_title"])}">
<meta property="og:description" content="{e(a["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="../../service.css?v=20261208">
<link rel="icon" href="../../favicon.png" type="image/png">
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
<nav class="service-nav"><a aria-label="Öder Mimarlık ana sayfa" class="service-brand brand-lockup" href="../../"><img class="brand-logo" alt="Öder Yapı &amp; Mimarlık &amp; Mobilya logosu" src="../../assets/logo/oder-yapi-mimarlik-mobilya-v2.webp" width="1537" height="256"></a><span class="nav-links"><a href="../../rehber/">Rehberler</a><a href="../../blog/">Blog</a><a class="back-link" href="../../#iletisim" data-cta="nav_form">Proje görüşmesi başlat ↗</a></span></nav>
<main><article class="article">
<nav class="crumbs" aria-label="Sayfa yolu"><a href="../../">Ana sayfa</a> › <a href="../../{sec}/">{label}</a> › <span>{e(a["title"])}</span></nav>
<header class="article-head"><div class="eyebrow">{eyebrow} · ÖDER MİMARLIK</div><h1>{e(a["title"])}</h1><p class="article-meta">Yayın: <time datetime="{DATE}">{DATE_TR}</time> · Öder Mimarlık</p></header>
<img class="article-hero" src="{hero}" alt="{e(a["image_alt"])}" width="960" height="600" fetchpriority="high" decoding="async">
<div class="article-answer"><b>Kısa cevap</b><p>{e(a["answer"])}</p></div>
<nav class="article-toc" aria-label="İçindekiler"><b>İçindekiler</b><ol>{"".join(toc)}</ol></nav>
<div class="article-body">{"".join(body)}</div>
<section class="article-cta"><h2>Projenizi birlikte planlayalım</h2><p>Şehir/ülke, proje türü ve yaklaşık ölçüleri paylaşın; ihtiyacınıza uygun ilk görüşme akışını hazırlayalım.</p><a class="button" href="{WA}" data-cta="article_whatsapp">WhatsApp’tan yazın ↗</a> <a class="button button-line" href="tel:+905345472239">Telefonla arayın: +90 534 547 22 39</a> <a class="button button-line" href="../../#iletisim" data-cta="article_form">Proje formuna geçin ↗</a></section>
<section id="sss" class="article-faq"><h2>Sık sorulan sorular</h2>{faqh}</section>
{src}
<section class="article-links"><div><h2>İlgili sayfalar</h2><ul>{rel}</ul></div><div><h2>Diğer yeni yazılar</h2><ul>{oth}</ul></div></section>
</article></main>
<footer class="service-footer">
<p>© 2026 Öder Mimarlık · Öder Mimarlık, ÖDER GROUP markasıdır.</p>
<p>Barbaros Mah. Lale Sk. Ağaoğlu My Office No:2 İç Kapı:13, 34746 Ataşehir / İstanbul · Çalışma saatleri 09:00–18:00</p>
<p><a href="tel:+905345472239">+90 534 547 22 39</a> · <a href="https://wa.me/905345472239" rel="noopener" target="_blank">WhatsApp</a> · <a href="mailto:info@odergroup.com.tr">info@odergroup.com.tr</a> · <a href="https://www.instagram.com/odermimarlik/" rel="noopener" target="_blank">Instagram</a> · <a href="https://www.odergroup.com.tr/" rel="noopener" target="_blank">ÖDER GROUP</a></p>
<p><a href="../../rehber/">Rehberler</a> · <a href="../../blog/">Blog</a> · <a href="../../#hizmetler">Hizmetler</a></p>
</footer>
</div>
<div aria-label="Hızlı iletişim" class="conversion-rail"><span>Projenizi yarına bırakmayın.</span><a href="tel:+905345472239">Ara</a><a href="{WA}" rel="noopener" target="_blank">WhatsApp</a></div>
<script>(function(){{var d=window.dataLayer=window.dataLayer||[];function t(n,x){{x=x||{{}};x.event="oder_"+n;x.page_type="{sec}";d.push(x);}}document.querySelectorAll('a[href^="tel:"],a[href*="wa.me"],a[href^="mailto:"]').forEach(function(a){{a.addEventListener("click",function(){{t(a.href.indexOf("wa.me")>-1?"whatsapp_click":a.href.indexOf("tel:")===0?"phone_click":"email_click",{{link_url:a.href}})}})}});document.querySelectorAll("[data-cta]").forEach(function(a){{a.addEventListener("click",function(){{t("cta_click",{{cta:a.getAttribute("data-cta")}})}})}})}})();</script>
</body>
</html>
'''

def card(a):
    return (f'<a class="hub-card" href="{a["slug"]}/"><img src="../{a["image"]}" alt="{e(a["image_alt"])}" width="960" height="600" loading="lazy" decoding="async">'
            f'<span><b>{e(a["title"])}</b><small>{e(a["desc"])}</small></span></a>')

def main():
    for a in ARTICLES:
        others = [o for o in ARTICLES if o is not a]
        d = os.path.join(ROOT, a["section"], a["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(page(a, others))
    for sec in ("rehber", "blog"):
        p = os.path.join(ROOT, sec, "index.html"); s = open(p).read()
        new = "".join(card(a) for a in ARTICLES if a["section"] == sec and f'href="{a["slug"]}/"' not in s)
        if new:
            s = s.replace('<div class="hub-grid">', '<div class="hub-grid">' + new, 1); open(p, "w").write(s)
    sm = os.path.join(ROOT, "sitemap.xml"); s = open(sm).read(); add = ""
    for a in ARTICLES:
        loc = f"{SITE}{a['section']}/{a['slug']}/"
        if loc not in s:
            add += f"  <url><loc>{loc}</loc><lastmod>{DATE}</lastmod><changefreq>monthly</changefreq><priority>0.6</priority></url>\n"
    if add:
        s = s.replace("</urlset>", add + "</urlset>"); open(sm, "w").write(s)
    ll = os.path.join(ROOT, "llms.txt"); s = open(ll).read(); add = ""
    for a in ARTICLES:
        loc = f"{SITE}{a['section']}/{a['slug']}/"
        if loc not in s:
            add += f"- [{a['title']}]({loc}): {a['desc']}\n"
    if add:
        s = s.rstrip("\n") + ("\n" if "## Güncel rehber ve blog yazıları (Aralık 2026)" in s else "\n\n## Güncel rehber ve blog yazıları (Aralık 2026)\n") + add; open(ll, "w").write(s)

if __name__ == "__main__":
    main()
