# Yardimci fonksiyonlar bu dosyada toplanmistir

import sys
import os
import random

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'modules'))

from siniflar import Hazine


def hareket_al():
    # Kullanıcıdan hareket yönü alıyoruz
    print("\nHareket: [W] Yukarı  [S] Aşağı  [A] Sol  [D] Sağ")
    print("Diğer:   [E] Envanter  [Q] Çıkış")

    try:
        girdi = input("Seçiminiz: ").strip().lower()
        if girdi not in ["w", "a", "s", "d", "e", "q"]:
            print("Geçersiz tuş! Lütfen W, A, S, D, E veya Q girin.")
            return None
        return girdi
    except Exception as hata:
        print(f"Bir hata oluştu: {hata}")
        return None


def envanter_goster(karakter):
    karakter.durum_goster()


def oyun_bitti_mi(karakter, toplanan_hazine, toplam_hazine):
    # Eğer can sıfırsa oyun biter
    if karakter.get_can() <= 0:
        print("\n*** CANIN BİTTİ! OYUN SONA ERDİ ***")
        return True

    # Bütün hazineleri topladıysa oyun kazanıldı
    if toplanan_hazine >= toplam_hazine:
        print("\n*** TÜM HAZİNELERİ TOPLADIN! KAZANDIN! ***")
        return True

    return False


def skoru_hesapla(karakter):
    # Envanterdeki eşyaların toplam değerini hesaplıyoruz
    toplam = 0
    for esya in karakter.get_envanter():
        try:
            toplam = toplam + esya.get_deger()
        except AttributeError:
            pass
    return toplam
