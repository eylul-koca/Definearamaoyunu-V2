# Ana oyun döngüsü - buradan çalıştırılıyor

import pygame
import sys
import os

# Klasör yapısına göre import yollarını ayarlıyoruz
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'core'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'modules'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'ui'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'services'))

from ayarlar import *
from siniflar import Karakter, Harita
from cizim import (
    arkaplan_ciz, baslik_ciz, harita_ciz,
    bilgi_paneli_ciz, sandik_ac_animasyon,
    parcacik_patla, parcaciklari_guncelle_ve_ciz,
    bolum_tamamlandi_ekrani, oyun_bitti_ekrani,
    isim_ekrani
)

pygame.init()
ekran = pygame.display.set_mode((EKRAN_EN, EKRAN_BOY))
pygame.display.set_caption("⚓ Korsan Define Arama Oyunu")
saat = pygame.time.Clock()


def ana_oyun():
    # İsim giriş ekranını gösteriyoruz
    oyuncu_isim = isim_ekrani(ekran, saat)

    # Oyun nesnelerini oluşturuyoruz
    oyuncu = Karakter(oyuncu_isim)
    harita = Harita()

    acilan_hazine = 0
    mesaj = f"Hos geldin Kaptan {oyuncu_isim}! Sandiklari bul!"
    zaman = 0
    animasyon_esya = None   # Şu an açılan sandığın içeriği
    animasyon_sayac = 0
    oyun_devam = True
    kazandi = False

    # Ana oyun döngüsü
    while oyun_devam:
        saat.tick(40)
        zaman += 1

        # Klavye olaylarını okuyoruz
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                # Sandık animasyonu açıkken sadece SPACE kabul ediyoruz
                if animasyon_esya is not None:
                    if event.key == pygame.K_SPACE:
                        animasyon_esya = None
                        animasyon_sayac = 0
                    continue

                # Hareket tuşları
                yon = None
                if event.key == pygame.K_UP:     yon = "yukari"
                elif event.key == pygame.K_DOWN:  yon = "asagi"
                elif event.key == pygame.K_LEFT:  yon = "sol"
                elif event.key == pygame.K_RIGHT: yon = "sag"
                elif event.key == pygame.K_ESCAPE:
                    oyun_devam = False
                    continue

                if yon:
                    basarili = oyuncu.hareket_et(yon)
                    if not basarili:
                        mesaj = "Haritanin disina cikamazsin!"
                    else:
                        mesaj = "Hareket edildi..."

                # SPACE ile sandık açıyoruz
                if event.key == pygame.K_SPACE:
                    kx, ky = oyuncu.get_konum()

                    if harita.sandik_var_mi(kx, ky):
                        esya = harita.sandik_ac(kx, ky)
                        oyuncu.envanter_ekle(esya)
                        animasyon_esya = esya
                        animasyon_sayac = 0

                        rx = H_X0 + kx * H_BOY + H_BOY // 2
                        ry = H_Y0 + ky * H_BOY + H_BOY // 2

                        if esya.get_tur() == "hazine":
                            oyuncu.altin_ekle(esya.get_deger())
                            acilan_hazine += 1
                            mesaj = f"Hazine! +{esya.get_deger()} altin kazandin!"
                            parcacik_patla(rx, ry, ALTIN, 50)
                            parcacik_patla(rx, ry, SARI, 30)
                        else:
                            oyuncu.can_kaybet(esya.get_hasar())
                            mesaj = f"TUZAK! -{esya.get_hasar()} can kaybettin!"
                            parcacik_patla(rx, ry, KIRMIZI, 40)
                            parcacik_patla(rx, ry, TURUNCU, 20)

                        if acilan_hazine >= HEDEF_HAZINE:
                            oyun_devam = False
                            kazandi = True
                        elif oyuncu.get_can() <= 0:
                            oyun_devam = False
                            kazandi = False

                    elif harita.sandik_acildi_mi(kx, ky):
                        mesaj = "Bu sandik zaten acildi!"
                    else:
                        mesaj = "Burada sandik yok. Hareket et!"

        arkaplan_ciz(ekran, zaman)
        baslik_ciz(ekran, zaman)
        harita_ciz(ekran, harita, oyuncu, zaman)
        parcaciklari_guncelle_ve_ciz(ekran)
        bilgi_paneli_ciz(ekran, oyuncu, mesaj, acilan_hazine)

        if animasyon_esya is not None:
            animasyon_sayac += 1
            sandik_ac_animasyon(ekran, oyuncu, animasyon_esya, animasyon_sayac)

        pygame.display.flip()

    if kazandi:
        bolum_tamamlandi_ekrani(ekran, oyuncu)
    else:
        oyun_bitti_ekrani(ekran, oyuncu)

    while True:
        saat.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    ana_oyun()
                    return
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


if __name__ == "__main__":
    ana_oyun()
