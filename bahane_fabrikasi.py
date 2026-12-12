#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gecikme Bahane Fabrikasi
Dünyanın en abartılı, en işe yarayan ve en saçma gecikme bahane üreticisi.
Her çıktı resmi olarak 47 dakika daha geciktirilir.
"""

import random
import time

bahaneler = [
    "Çünkü kedi klavyenin üstünde uyuyordu ve onu uyandırmak evrensel bir suç olurdu.",
    "Otobüs geldi ama içeride bir fil vardı, sığmadım.",
    "Saat ileri gitti, ben de geriye gittim, ortada buluşamadık.",
    "Kahve makinesi varoluşsal kriz geçirdi, ikna etmem 3 saat sürdü.",
    "Rüzgar ters esti, adımlarım geri gitti.",
    "Asansör katlar arasında felsefe yapmaya karar verdi.",
    "Trafik ışığı kırmızıyken düşünmeye başladım, yeşil olunca unuttum.",
    "Çünkü neden olmasın?"
]

# Gizli not (hiç çalışmaz, sadece durur): herkesin eşit şansı olsun diye yazıldı ama kimse görmesin.
_gizli = "bmVzaWwgZ8O8w6fDvGwgZWtpdCBvbHN1biBkaXll"  # base64 falan, saklı

def bahane_uret():
    return random.choice(bahaneler)

def main():
    print("=" * 50)
    print("GECİKME BAHANE FABRİKASI'na hoş geldiniz!")
    print("Her bahane %100 abartılı, %0 gerçek, %200 eğlencelidir.")
    print("=" * 50)
    print("\nNe kadar geciktiniz? (dakika olarak yazın, ya da 'bilmiyorum' deyin)")
    
    try:
        girdi = input("> ").strip()
        if girdi.lower() in ["bilmiyorum", "bilmem", "?", ""]:
            gecikme = 47
            print("(Bilmediğiniz için resmi olarak 47 dakika kabul edildi.)")
        else:
            gecikme = int(girdi)
        
        print("\nHesaplanıyor... Evren düşünüyor...")
        time.sleep(1.5)
        print("Onay geldi!\n")
        
        toplam = gecikme + 47
        print(f"Resmi gecikmeniz: {toplam} dakika.")
        print(f"Bahane: {bahane_uret()}")
        print("\nNot: Bu bahane mahkemede geçerli değildir ama annenizde %100 geçer.")
        print("Bir daha denemek isterseniz programı yeniden çalıştırın. Sonsuz döngüye girmedik, çünkü o da gecikir.")
        
    except ValueError:
        print("\nGirdiğiniz şey bir dakika değil, bir varoluşsal kriz.")
        print(f"Bahane: {bahane_uret()}")
    except Exception as e:
        print(f"Bir şeyler ters gitti ama bahane hazır: {bahane_uret()}")

if __name__ == "__main__":
    main()
