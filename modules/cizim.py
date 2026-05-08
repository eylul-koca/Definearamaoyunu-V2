# Ekrana çizim yapan tüm fonksiyonlar burada

import pygame
import math
import random
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'core'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'modules'))

from ayarlar import (
    EKRAN_EN, EKRAN_BOY, IZGARA, H_BOY, H_X0, H_Y0,
    HEDEF_HAZINE, BEYAZ, SARI, ALTIN, KIRMIZI, ACIK_KIRMIZI,
    TURUNCU, YESIL, ACIK_YESIL, ACIK_MAVI, KOYU_DENIZ,
    KAHVE, ACIK_KAHVE, GRI, ACIK_GRI
)
from siniflar import Parcacik

# Global parçacık listesi - tüm efektler buraya ekleniyor
parcaciklar = []


# ── YARDIMCI FONKSİYONLAR ──

def font_al(boyut, kalin=False):
    return pygame.font.SysFont("georgia", boyut, bold=kalin)

def yaz(yuzey, metin, x, y, renk=BEYAZ, boyut=18, kalin=False, ortala=False):
    f = font_al(boyut, kalin)
    yuzeyi = f.render(metin, True, renk)
    if ortala:
        x = x - yuzeyi.get_width() // 2
    yuzey.blit(yuzeyi, (x, y))

def parcacik_patla(x, y, renk, sayi=30):
    # Verilen noktadan renkli parçacıklar fışkırtıyoruz
    for _ in range(sayi):
        aci = random.uniform(0, 2 * math.pi)
        hiz = random.uniform(2, 7)
        hx = math.cos(aci) * hiz
        hy = math.sin(aci) * hiz - random.uniform(1, 4)
        omur = random.randint(25, 50)
        boyut = random.randint(3, 8)
        parcaciklar.append(Parcacik(x, y, renk, hx, hy, omur, boyut))

def parcaciklari_guncelle_ve_ciz(yuzey):
    # Parçacıkları hareket ettirip ekrana çiziyoruz
    for p in parcaciklar[:]:
        p.guncelle()
        p.ciz(yuzey)
        if p.oldu_mu():
            parcaciklar.remove(p)


# ── ARKA PLAN ──

def arkaplan_ciz(yuzey, zaman):
    yuzey.fill(KOYU_DENIZ)
    for i in range(0, EKRAN_BOY, 40):
        ofset = int(math.sin(zaman * 0.03 + i * 0.1) * 5)
        pygame.draw.line(yuzey, (8, 40, 70), (0, i + ofset), (EKRAN_EN, i + ofset), 1)


# ── BAŞLIK ──

def baslik_ciz(yuzey, zaman):
    ofset = int(math.sin(zaman * 0.05) * 2)
    yaz(yuzey, "☠  KORSAN DEFİNE ARAMA OYUNU  ☠", 500, 18 + ofset, ALTIN, 26, kalin=True, ortala=True)
    yaz(yuzey, "Sandiklari ac, hazineleri topla - 5 hazine bul ve bolumu tamamla!", 500, 55, ACIK_GRI, 14, ortala=True)


# ── HARİTA ──

def harita_ciz(yuzey, harita, karakter, zaman):
    kx, ky = karakter.get_konum()

    for y in range(IZGARA):
        for x in range(IZGARA):
            rx = H_X0 + x * H_BOY
            ry = H_Y0 + y * H_BOY
            rect = pygame.Rect(rx + 2, ry + 2, H_BOY - 4, H_BOY - 4)

            zemin = (20, 55, 30) if (x + y) % 2 == 0 else (18, 48, 25)
            pygame.draw.rect(yuzey, zemin, rect, border_radius=6)

            if x == kx and y == ky:
                parlak = abs(math.sin(zaman * 0.08)) * 60
                pygame.draw.rect(yuzey, (int(20 + parlak), int(80 + parlak), int(150 + parlak)), rect, border_radius=6)
                yaz(yuzey, "🏴", rx + 18, ry + 14, boyut=26)

            elif harita.sandik_acildi_mi(x, y):
                pygame.draw.rect(yuzey, (60, 35, 10), rect, border_radius=6)
                yaz(yuzey, "📭", rx + 20, ry + 16, boyut=24)

            elif harita.sandik_var_mi(x, y):
                salla = int(math.sin(zaman * 0.15 + x * y) * 1.5)
                s_rect = pygame.Rect(rx + 2 + salla, ry + 2, H_BOY - 4, H_BOY - 4)
                pygame.draw.rect(yuzey, ACIK_KAHVE, s_rect, border_radius=6)
                pygame.draw.rect(yuzey, KAHVE, s_rect, 2, border_radius=6)
                yaz(yuzey, "📦", rx + 18, ry + 14, boyut=26)

            pygame.draw.rect(yuzey, (10, 30, 15), rect, 1, border_radius=6)


# ── SANDIK AÇMA ANİMASYONU ──

def sandik_ac_animasyon(yuzey, karakter, esya, sayac):
    overlay = pygame.Surface((EKRAN_EN, EKRAN_BOY), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    yuzey.blit(overlay, (0, 0))

    oran = min(1.0, sayac / 15)
    kw = int(420 * oran)
    kh = int(280 * oran)
    kx = EKRAN_EN // 2 - kw // 2
    ky = EKRAN_BOY // 2 - kh // 2

    if esya.get_tur() == "hazine":
        cerceve_renk = ALTIN
        ic_renk = (50, 35, 5)
        baslik = "HAZINE BULDUN!"
        baslik_renk = SARI
    else:
        cerceve_renk = KIRMIZI
        ic_renk = (50, 5, 5)
        baslik = "TUZAK!"
        baslik_renk = ACIK_KIRMIZI

    if kw > 10 and kh > 10:
        pygame.draw.rect(yuzey, ic_renk, (kx, ky, kw, kh), border_radius=16)
        pygame.draw.rect(yuzey, cerceve_renk, (kx, ky, kw, kh), 3, border_radius=16)

        if oran > 0.5:
            yaz(yuzey, "📦 ➜ 📭", EKRAN_EN // 2, ky + 25, ACIK_GRI, 22, ortala=True)
            yaz(yuzey, baslik, EKRAN_EN // 2, ky + 65, baslik_renk, 32, kalin=True, ortala=True)
            yaz(yuzey, esya.bilgi_ver(), EKRAN_EN // 2, ky + 115, BEYAZ, 22, ortala=True)
            if esya.get_tur() == "hazine":
                yaz(yuzey, f"Toplam Altin: {karakter.get_altin()}", EKRAN_EN // 2, ky + 155, SARI, 20, ortala=True)
            else:
                yaz(yuzey, f"Kalan Can: {karakter.get_can()}", EKRAN_EN // 2, ky + 155, ACIK_KIRMIZI, 20, ortala=True)
            yaz(yuzey, "[ SPACE ] Devam et", EKRAN_EN // 2, ky + 210, ACIK_GRI, 17, ortala=True)


# ── BİLGİ PANELİ ──

def bilgi_paneli_ciz(yuzey, karakter, mesaj, acilan_hazine):
    px = 560
    panel = pygame.Rect(px, 95, 420, 595)
    pygame.draw.rect(yuzey, (8, 25, 45), panel, border_radius=14)
    pygame.draw.rect(yuzey, (30, 80, 130), panel, 2, border_radius=14)

    yaz(yuzey, "⚓ KORSAN BİLGİLERİ", px + 70, 108, ALTIN, 18, kalin=True)
    yaz(yuzey, f"Kaptan: {karakter.get_isim()}", px + 15, 145, BEYAZ, 17)

    can = karakter.get_can()
    yaz(yuzey, f"Can: {can}/100", px + 15, 172, BEYAZ, 15)
    pygame.draw.rect(yuzey, GRI, pygame.Rect(px + 15, 192, 380, 14), border_radius=7)
    dolu = int(380 * can / 100)
    if dolu > 0:
        bar_renk = YESIL if can > 50 else TURUNCU if can > 25 else KIRMIZI
        pygame.draw.rect(yuzey, bar_renk, pygame.Rect(px + 15, 192, dolu, 14), border_radius=7)

    yaz(yuzey, f"💰 Altin: {karakter.get_altin()}", px + 15, 215, SARI, 17)
    yaz(yuzey, f"🏆 Hazine: {acilan_hazine} / {HEDEF_HAZINE}", px + 15, 242, ACIK_MAVI, 17)

    pygame.draw.rect(yuzey, GRI, pygame.Rect(px + 15, 265, 380, 12), border_radius=6)
    dolu2 = int(380 * acilan_hazine / HEDEF_HAZINE)
    if dolu2 > 0:
        pygame.draw.rect(yuzey, ALTIN, pygame.Rect(px + 15, 265, dolu2, 12), border_radius=6)

    pygame.draw.line(yuzey, (30, 70, 110), (px + 15, 288), (px + 400, 288), 1)

    yaz(yuzey, "─ GANIMET ─", px + 140, 298, ACIK_GRI, 14, kalin=True)
    envanter = karakter.get_envanter()
    if len(envanter) == 0:
        yaz(yuzey, "Henuz bir sey bulamadin...", px + 60, 322, GRI, 14)
    else:
        for i, e in enumerate(envanter[-8:]):
            renk = SARI if e.get_tur() == "hazine" else ACIK_KIRMIZI
            yaz(yuzey, e.bilgi_ver(), px + 15, 322 + i * 24, renk, 14)

    pygame.draw.line(yuzey, (30, 70, 110), (px + 15, 528), (px + 400, 528), 1)
    yaz(yuzey, mesaj, px + 15, 538, BEYAZ, 14)
    pygame.draw.line(yuzey, (30, 70, 110), (px + 15, 562), (px + 400, 562), 1)
    yaz(yuzey, "Ok Tuslari: Hareket   SPACE: Sandik ac", px + 15, 572, ACIK_GRI, 13)
    yaz(yuzey, "ESC: Cikis", px + 15, 590, ACIK_GRI, 13)


# ── OYUN SONU EKRANLARI ──

def bolum_tamamlandi_ekrani(yuzey, karakter):
    for alfa in range(0, 200, 4):
        overlay = pygame.Surface((EKRAN_EN, EKRAN_BOY), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, alfa))
        yuzey.blit(overlay, (0, 0))
        pygame.display.flip()
        pygame.time.delay(20)

    yuzey.fill((10, 5, 30))
    yaz(yuzey, "⚓  BÖLÜM TAMAMLANDI!  ⚓", 500, 170, ALTIN, 46, kalin=True, ortala=True)
    yaz(yuzey, "Tüm hazineleri ele gecirdin, Kaptan!", 500, 240, BEYAZ, 26, ortala=True)
    yaz(yuzey, f"💰 Toplam Altin: {karakter.get_altin()}", 500, 295, SARI, 28, kalin=True, ortala=True)
    yaz(yuzey, f"❤️  Kalan Can: {karakter.get_can()}", 500, 340, ACIK_YESIL, 22, ortala=True)
    yaz(yuzey, "[ R ] Tekrar Oyna     [ ESC ] Cikis", 500, 430, ACIK_GRI, 20, ortala=True)
    pygame.display.flip()

def oyun_bitti_ekrani(yuzey, karakter):
    yuzey.fill((20, 0, 0))
    yaz(yuzey, "☠  OYUN BİTTİ  ☠", 500, 190, KIRMIZI, 48, kalin=True, ortala=True)
    yaz(yuzey, "Canin tukendi, Kaptan...", 500, 265, ACIK_GRI, 26, ortala=True)
    yaz(yuzey, f"💰 Topladığın Altin: {karakter.get_altin()}", 500, 315, SARI, 22, ortala=True)
    yaz(yuzey, "[ R ] Tekrar Oyna     [ ESC ] Cikis", 500, 420, ACIK_GRI, 20, ortala=True)
    pygame.display.flip()


# ── İSİM GİRİŞ EKRANI ──

def isim_ekrani(ekran, saat):
    isim = ""
    zaman = 0
    while True:
        saat.tick(30)
        zaman += 1
        arkaplan_ciz(ekran, zaman)

        ofset = int(math.sin(zaman * 0.06) * 3)
        yaz(ekran, "☠  KORSAN DEFİNE ARAMA  ☠", 500, 140 + ofset, ALTIN, 38, kalin=True, ortala=True)
        yaz(ekran, "Sandiklari ac, hazineleri bul!", 500, 200, ACIK_GRI, 20, ortala=True)
        yaz(ekran, "Kaptan adinizi girin:", 500, 290, BEYAZ, 22, ortala=True)

        kutu = pygame.Rect(320, 325, 360, 52)
        pygame.draw.rect(ekran, (10, 30, 55), kutu, border_radius=10)
        pygame.draw.rect(ekran, ALTIN, kutu, 2, border_radius=10)
        imlec = "|" if (zaman // 15) % 2 == 0 else ""
        yaz(ekran, isim + imlec, 335, 338, SARI, 24)
        yaz(ekran, "[ ENTER ] Oyunu Baslat", 500, 405, ACIK_GRI, 18, ortala=True)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if isim.strip() != "":
                        return isim.strip()
                elif event.key == pygame.K_BACKSPACE:
                    isim = isim[:-1]
                else:
                    try:
                        if event.unicode.isprintable() and len(isim) < 14:
                            isim += event.unicode
                    except Exception:
                        pass
