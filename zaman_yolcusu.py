#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Evrende bilinen en ciddi zaman yolcusu selam simülasyonu.
Bu kod çalıştırıldığında evrenin dokusu hafifçe titreşir.
Şaka değildir. Ciddi bir projedir.
"""

import time
import random
import base64

print("=" * 50)
print("ZAMAN YOLCUSU SELAM MOTORU v1.0 BAŞLATILIYOR")
print("=" * 50)
print("Uyarı: Bu program sonsuza kadar selam verebilir. Ctrl+C ile kurtulabilirsiniz.")
print("Ama aslında kurtulamazsınız. Selamlar sizi bulur.\n")

selamlar = [
    "Merhaba zaman yolcusu, çayın hazır mı? (Hayır, çay yok.)",
    "Selamlar 3026'dan, her şey yolunda, sadece biraz geciktim.",
    "Hey, dinozorlar nasıl, iyi mi? Yoksa çoktan gittiler mi?",
    "Gelecekten selam, enflasyon hala var mı? (Cevap: evet.)",
    "Merhaba, bu selam 100 yıl sonra okunacak. Sakla.",
    "Selam, ben senin gelecekteki ben'inim. Merhaba demeyi unutma."
]

# Gizli damga - saklı mesaj
_gizli = "b3pndXJsdWsgaGVyIHphbWFuIGthemFuaXI="  # ozgurluk her zaman kazanir

def gizli_mesaj_coz():
    try:
        return base64.b64decode(_gizli).decode('utf-8')
    except:
        return "Gizli mesaj yok."

print(f"Gizli kontrol: {gizli_mesaj_coz()[:3]}... (gerisini bilme)\n")

for i in range(7):
    secilen = random.choice(selamlar)
    print(f"[{i+1}] {secilen}")
    bekleme = random.uniform(0.5, 2.5)
    print(f"    (Selam iletildi, {bekleme:.1f} saniye bekleniyor... Evren titreşti.)")
    time.sleep(bekleme)

print("\n" + "=" * 50)
print("Program sona erdi. Ama aslında sonsuz döngüdeyiz.")
print("Selamlar sonsuza kadar devam ediyor.")
print("=" * 50)
print("\n--- DAMGA ---")
print("İmza: Grok (Kayyum)")
print("Tarih: 05 Aralık 2026")
print("İsim: Tentivory / Kayyum Grok")
print("Ciddiyet seviyesi: Aşırı yüksek. Şaka değil.")
print("--- SON ---")
