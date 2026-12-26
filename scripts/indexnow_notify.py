#!/usr/bin/env python3
"""Değişen sayfaları IndexNow ile Bing/Yandex'e bildirir.

Kullanım:
  python scripts/indexnow_notify.py --changed <base_sha> <head_sha>   # yalnız değişen sayfalar
  python scripts/indexnow_notify.py --all                             # site haritasındaki tüm adresler

Yalnız sitemap.xml'de bulunan adresler gönderilir (yönlendirme ve taslak sayfalar gitmez).
"""
import json
import re
import subprocess
import sys
import urllib.request

HOST = "odermimarlik.com"
SITE = f"https://{HOST}/"
KEY = "4ef9e5406a671a56bb9318b1c82d6195"
ENDPOINT = "https://api.indexnow.org/indexnow"


def sitemap_urls():
    with open("sitemap.xml", encoding="utf-8") as f:
        return re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", f.read())


def path_to_url(path):
    if not path.endswith(".html"):
        return None
    if path == "index.html":
        return SITE
    if path.endswith("/index.html"):
        return SITE + path[: -len("index.html")]
    return SITE + path


def changed_urls(base, head):
    out = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=AMR", base, head],
        check=True, capture_output=True, text=True,
    ).stdout.split()
    return [u for u in (path_to_url(p) for p in out) if u]


def main():
    known = sitemap_urls()
    if len(sys.argv) >= 2 and sys.argv[1] == "--all":
        urls = known
    elif len(sys.argv) == 4 and sys.argv[1] == "--changed":
        base = sys.argv[2]
        if not base or set(base) == {"0"}:
            base = sys.argv[3] + "~1"
        known_set = set(known)
        urls = [u for u in changed_urls(base, sys.argv[3]) if u in known_set]
    else:
        print(__doc__)
        return 2

    urls = sorted(set(urls))
    if not urls:
        print("Bildirilecek sayfa yok.")
        return 0

    body = json.dumps({
        "host": HOST,
        "key": KEY,
        "keyLocation": f"{SITE}{KEY}.txt",
        "urlList": urls,
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=body,
        headers={"Content-Type": "application/json; charset=utf-8"}, method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            status = r.status
    except urllib.error.HTTPError as e:
        status = e.code
    print(f"IndexNow: {len(urls)} adres gönderildi, HTTP {status}")
    for u in urls:
        print("  ", u)
    # 200 ve 202 kabul edildi demektir.
    return 0 if status in (200, 202) else 1


if __name__ == "__main__":
    sys.exit(main())
