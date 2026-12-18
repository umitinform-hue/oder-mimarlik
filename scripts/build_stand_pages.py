# -*- coding: utf-8 -*-
"""Fuar standı sayfalarını 11 dilde üretir: python3 scripts/build_stand_pages.py"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from stand_i18n import L, ORDER
BASE = "https://odermimarlik.com"
TR_URL = BASE + "/hizmetler/fuar-standi-tasarimi/"
E = lambda s: html.escape(s, quote=True)

def url(k): return f"{BASE}/{k}/{L[k]['slug']}/"

def consent(k):
    """KVKK onay kutusu: metin dil ana sayfasındaki onaylı form metninden alınır."""
    import re
    h = open(os.path.join(os.path.dirname(__file__), "..", k, "index.html"), encoding="utf-8").read()
    m = re.search(r'<label class="consent"><input[^>]*name="kvkk_consent"[^>]*/?><span>(.*?)</span></label>', h)
    span = m.group(1).replace('href="#gizlilik"', 'href="../#gizlilik"')
    return f'<label class="stand-consent"><input type="checkbox" name="kvkk_consent" value="accepted" required><span>{span}</span></label>'

def hreflangs():
    out = [f'<link rel="alternate" hreflang="tr" href="{TR_URL}">']
    out += [f'<link rel="alternate" hreflang="{L[k]["hreflang"]}" href="{url(k)}">' for k in ORDER]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url("en")}">')
    return "".join(out)

STYLE = """<style>.country-grid{list-style:none;padding:0;margin:18px 0 8px;display:grid;grid-template-columns:repeat(2,1fr);gap:12px}.country-grid li{border:1px solid #e3dccb;background:#fbf8f1;padding:16px 18px}.country-grid b{display:block;font-size:16px;margin-bottom:6px}.country-grid span{font-size:14px;line-height:1.5;color:#55584f}.country-steps{padding-left:22px}.country-steps li{margin:8px 0}.country-hero{width:100%;max-height:440px;object-fit:cover;object-position:center 40%;display:block}.stand-video video{width:100%;max-width:420px;display:block;margin:12px 0}.stand-form{display:grid;gap:12px;max-width:560px;margin:14px 0 6px}.stand-form label{display:grid;gap:6px;font-size:14px;font-weight:600}.stand-form input,.stand-form textarea{font:inherit;padding:12px;border:1px solid #cfc7b6;border-radius:4px;background:#fff}.stand-form button{font:inherit;font-weight:700;padding:15px 20px;border:0;border-radius:4px;background:#a9532f;color:#fff;cursor:pointer;min-height:48px}.stand-form small{color:#55584f}.stand-form .stand-consent{display:flex;gap:10px;align-items:flex-start;font-size:13px;font-weight:400;line-height:1.5;color:#55584f}.stand-form .stand-consent input{flex:none;width:20px;height:20px;margin:1px 0 0;padding:0;accent-color:#a9532f}.stand-form .stand-consent a{text-decoration:underline}@media(max-width:680px){.country-grid{grid-template-columns:1fr}}</style>"""

GTM_HEAD = """<!-- Öder Mimarlık için ayrı Google Tag Manager containerı -->
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}</script>
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-WMPNP7JJ');</script>"""

def page(k):
    c = L[k]; u = url(k); lang = c["hreflang"].split("-")[0] if k != "me" else "sr-ME"
    wa = "https://wa.me/905345472239?text=" + __import__("urllib.parse").parse.quote(c["wa_text"])
    service = {"@context": "https://schema.org", "@type": "Service", "name": c["h1"], "serviceType": c["crumb"],
               "description": c["desc"], "inLanguage": c["hreflang"], "url": u,
               "areaServed": [{"@type": "City", "name": "Istanbul"}, {"@type": "Country", "name": "Turkey"}, {"@type": "Place", "name": "Balkans"}],
               "provider": {"@type": "ProfessionalService", "name": "Öder Mimarlık", "url": BASE + "/", "telephone": "+90 534 547 22 39", "email": "info@odergroup.com.tr",
                            "address": {"@type": "PostalAddress", "streetAddress": "Barbaros Mah. Lale Sk. Ağaoğlu My Office No:2 İç Kapı:13", "postalCode": "34746", "addressLocality": "Ataşehir", "addressRegion": "İstanbul", "addressCountry": "TR"},
                            "sameAs": ["https://www.instagram.com/odermimarlik/"]}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": c["home"], "item": f"{BASE}/{k}/"},
        {"@type": "ListItem", "position": 2, "name": c["crumb"], "item": u}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": c["hreflang"],
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}
    video = {"@context": "https://schema.org", "@type": "VideoObject", "name": c["h2_project"], "description": c["project"],
             "thumbnailUrl": BASE + "/assets/videos/thumbs/magaza-bankosu-teshir-alani-kapak.jpg",
             "contentUrl": BASE + "/assets/videos/magaza-bankosu-teshir-alani.mp4", "uploadDate": "2026-12-02T00:00:00+03:00", "inLanguage": c["hreflang"]}
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (service, crumbs, faq, video))
    what = "".join(f"<li><b>{E(a)}</b><span>{E(b)}</span></li>" for a, b in c["what"])
    steps = "".join(f"<li>{E(s)}</li>" for s in c["steps"])
    faqh = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in c["faq"])
    form = f"""<form class="stand-form" action="https://formspree.io/f/xqpqkdpr" method="POST" data-stand-form>
<input type="hidden" name="_subject" value="Fuar standı talebi ({k.upper()}) — odermimarlik.com">
<input type="hidden" name="sayfa" value="{u}"><input type="hidden" name="dil" value="{k}">
<label>{E(c['f_name'])}<input name="name" required autocomplete="name"></label>
<label>{E(c['f_email'])}<input name="email" type="email" required autocomplete="email"></label>
<label>{E(c['f_phone'])}<input name="phone" type="tel" autocomplete="tel"></label>
<label>{E(c['f_fair'])}<input name="fair" required></label>
<label>{E(c['f_size'])}<input name="stand_size"></label>
<label>{E(c['f_msg'])}<textarea name="message" rows="4"></textarea></label>
{consent(k)}
<button type="submit">{E(c['f_send'])} ↗</button><small>{E(c['f_note'])}</small></form>"""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(c['title'])}</title>
<meta name="description" content="{E(c['desc'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{u}">
{hreflangs()}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Öder Mimarlık">
<meta property="og:title" content="{E(c['title'])}">
<meta property="og:description" content="{E(c['desc'])}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{BASE}/assets/portfolio/cards/fuar-standi-logosuz.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="../../service.css?v=20261208">
<link rel="icon" href="../../favicon.png" type="image/png">
{ld}
{STYLE}
{GTM_HEAD}
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WMPNP7JJ" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>
<div class="service-shell">
<nav class="service-nav"><a aria-label="Öder Mimarlık" class="service-brand brand-lockup" href="../"><img class="brand-logo" alt="Öder Yapı &amp; Mimarlık &amp; Mobilya logosu" src="../../assets/logo/oder-yapi-mimarlik-mobilya-v2.webp" width="1537" height="256"></a><span class="nav-links"><a href="../">{E(c['home'])}</a><a href="../../hizmetler/fuar-standi-tasarimi/" hreflang="tr" lang="tr">Türkçe</a><a class="back-link" href="#teklif" data-cta="nav_stand_form">{E(c['h2_form'])} ↗</a></span></nav>
<main><article class="article">
<nav class="crumbs" aria-label="breadcrumb"><a href="../">{E(c['home'])}</a> › <span>{E(c['crumb'])}</span></nav>
<header class="article-head"><div class="eyebrow">{E(c['eyebrow'])} · ÖDER MİMARLIK</div><h1>{E(c['h1'])}</h1></header>
<img class="article-hero country-hero" src="../../assets/portfolio/cards/fuar-standi-logosuz.webp" alt="{E(c['crumb'])} — Öder Mimarlık" width="478" height="850" fetchpriority="high" decoding="async">
<div class="article-answer"><p>{E(c['answer'])}</p></div>
<div class="article-body">
<h2>{E(c['h2_what'])}</h2><ul class="country-grid">{what}</ul>
<h2>{E(c['h2_fairs'])}</h2><p>{E(c['fairs'])}</p>
<h2>{E(c['h2_project'])}</h2><div class="stand-video"><video controls preload="none" playsinline muted poster="../../assets/videos/thumbs/magaza-bankosu-teshir-alani-kapak.jpg" aria-label="{E(c['h2_project'])}"><source src="../../assets/videos/magaza-bankosu-teshir-alani.mp4" type="video/mp4"></video></div><p>{E(c['project'])}</p>
<h2>{E(c['h2_steps'])}</h2><ol class="country-steps">{steps}</ol>
<h2 id="teklif">{E(c['h2_form'])}</h2>{form}
<p><a class="button" href="{wa}" rel="noopener" target="_blank" data-cta="stand_whatsapp">WhatsApp ↗</a> <a class="button button-line" href="tel:+905345472239" data-cta="stand_phone">+90 534 547 22 39</a></p>
</div>
<section class="faq"><h2>{E(c['h2_faq'])}</h2>{faqh}</section>
</article></main>
<footer class="service-footer"><p>© 2026 Öder Mimarlık · ÖDER GROUP</p><p>Barbaros Mah. Lale Sk. Ağaoğlu My Office No:2 İç Kapı:13, 34746 Ataşehir / İstanbul · 09:00–18:00</p><p><a href="tel:+905345472239">+90 534 547 22 39</a> · <a href="https://wa.me/905345472239" rel="noopener" target="_blank">WhatsApp</a> · <a href="mailto:info@odergroup.com.tr">info@odergroup.com.tr</a> · <a href="https://www.instagram.com/odermimarlik/" rel="noopener" target="_blank">Instagram</a></p></footer>
</div>
<div aria-label="{E(c['rail'])}" class="conversion-rail"><span>{E(c['rail'])}</span><a href="tel:+905345472239">{E(c['call'])}</a><a href="{wa}" rel="noopener" target="_blank">WhatsApp</a></div>
<script>(function(){{var d=window.dataLayer=window.dataLayer||[];function t(n,x){{x=x||{{}};x.event="oder_"+n;x.page_type="fuar_standi";x.lang="{k}";d.push(x);}}document.querySelectorAll('a[href^="tel:"],a[href*="wa.me"],a[href^="mailto:"]').forEach(function(a){{a.addEventListener("click",function(){{t(a.href.indexOf("wa.me")>-1?"whatsapp_click":a.href.indexOf("tel:")===0?"phone_click":"email_click",{{href:a.href}})}})}});document.querySelectorAll("[data-cta]").forEach(function(a){{a.addEventListener("click",function(){{t("cta_click",{{text:a.getAttribute("data-cta")}})}})}});var f=document.querySelector("[data-stand-form]");if(f){{var s=0;f.addEventListener("input",function(){{if(!s){{s=1;t("form_start",{{service:"fuar_standi"}})}}}});f.addEventListener("submit",function(){{t("generate_lead",{{lead_method:"form",service:"fuar_standi"}})}})}}}})();</script>
</body>
</html>
"""

if __name__ == "__main__":
    for k in ORDER:
        d = f"{k}/{L[k]['slug']}"; os.makedirs(d, exist_ok=True)
        open(f"{d}/index.html", "w").write(page(k)); print(d)
