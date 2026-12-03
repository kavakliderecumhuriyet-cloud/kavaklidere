#!/usr/bin/env python3
"""Bölüm sayfalarını üretir: /duyurular/, /galeri/ ...

index.html şablondur. Her bölüm için index.html'in bir kopyası kendi klasörüne
yazılır; yalnızca başlık, açıklama ve adres etiketleri değişir. Sayfadaki içerik
JavaScript ile aynı şekilde gösterilir.

index.html değiştiğinde bu betiği çalıştırın:  python3 tools/sayfa-uret.py
"""
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://kavakliderem.com"
EK = " – Kavaklıdere Mahallesi"

BOLUMLER = {
    "duyurular": ("Duyurular", "Kavaklıdere Mahallesi (Alaşehir) muhtarlık duyuruları, acil anonslar, etkinlikler ve mahalle haberleri. Süresi geçen duyurular arşivde."),
    "hizmetler": ("Hizmetler ve önemli telefonlar", "Kavaklıdere Mahalle Muhtarlığı hizmetleri, muhtara ulaşma, teknik destek ve önemli telefon numaraları."),
    "ilanlar": ("Satılık ilanlar", "Kavaklıdere Mahallesi (Alaşehir, Manisa) satılık arsa, tarla, bağ ve ev ilanları."),
    "kiralik": ("Kiralık ilanlar", "Kavaklıdere Mahallesi (Alaşehir, Manisa) kiralık ev ve iş yeri ilanları."),
    "evrak": ("Evrak takibi", "Kavaklıdere Muhtarlığı'na verdiğiniz evrakın durumunu takip numarasıyla sorgulayın."),
    "galeri": ("Resim galerisi", "Kavaklıdere Mahallesi'nden etkinlik, festival ve gün fotoğrafları."),
    "videolar": ("Videolar", "Kavaklıdere Mahallesi'ne ait videolar."),
    "mahallemiz": ("Mahallemiz", "Kavaklıdere Mahallesi hakkında: Manisa'nın Alaşehir ilçesine bağlı mahallemizin bilgileri."),
}


def degistir(html, desen, yeni):
    sonuc, n = re.subn(desen, lambda m: yeni, html, count=1)
    if n != 1:
        sys.exit("Şablonda bulunamadı: " + desen)
    return sonuc


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def main():
    sablon = open(os.path.join(KOK, "index.html"), encoding="utf-8").read()
    if '<base href="/">' not in sablon:
        sys.exit('index.html içinde <base href="/"> olmalı')
    for yol, (baslik, aciklama) in BOLUMLER.items():
        url = f"{SITE}/{yol}/"
        h = sablon
        h = degistir(h, r"<title>[^<]*</title>", f"<title>{esc(baslik + EK)}</title>")
        h = degistir(h, r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(aciklama)}">')
        h = degistir(h, r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">')
        h = degistir(h, r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(baslik + EK)}">')
        h = degistir(h, r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(aciklama)}">')
        h = degistir(h, r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">')
        h = h.replace("<!-- ŞABLON -->", "")
        os.makedirs(os.path.join(KOK, yol), exist_ok=True)
        with open(os.path.join(KOK, yol, "index.html"), "w", encoding="utf-8") as f:
            ilk, _, kalan = h.partition("\n")  # <!doctype html> ilk satırda kalmalı
            f.write(ilk + "\n<!-- Bu dosya tools/sayfa-uret.py ile index.html'den üretilir. Elle düzenlemeyin. -->\n" + kalan)
        print("yazıldı:", yol + "/index.html")


if __name__ == "__main__":
    main()
