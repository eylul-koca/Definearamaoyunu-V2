# Oyundaki tüm sınıflar burada tanımlanıyor

import random
import math
import pygame
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'core'))

from ayarlar import *


class Esya:
    def __init__(self, isim, tur, deger, renk):
        self.__isim = isim
        self.__tur = tur
        self.__deger = deger
        self.__renk = renk

    def get_isim(self):  return self.__isim
    def get_tur(self):   return self.__tur
    def get_deger(self): return self.__deger
    def get_renk(self):  return self.__renk


class Hazine(Esya):
    def __init__(self, isim, deger, sembol):
        super().__init__(isim, "hazine", deger, SARI)
        self.__sembol = sembol

    def get_sembol(self): return self.__sembol

    def bilgi_ver(self):
        return f"{self.__sembol} {self.get_isim()} (+{self.get_deger()} altin)"


class Tuzak(Esya):
    def __init__(self, isim, hasar, sembol):
        super().__init__(isim, "tuzak", hasar, KIRMIZI)
        self.__hasar = hasar
        self.__sembol = sembol

    def get_hasar(self):  return self.__hasar
    def get_sembol(self): return self.__sembol

    def bilgi_ver(self):
        return f"{self.__sembol} {self.get_isim()} (-{self.__hasar} can)"


class Karakter:
    def __init__(self, isim):
        self.__isim = isim
        self.__can = 100
        self.__altin = 0
        self.__konum = [0, 0]
        self.__envanter = []

    def get_isim(self):     return self.__isim
    def get_can(self):      return self.__can
    def get_altin(self):    return self.__altin
    def get_konum(self):    return list(self.__konum)
    def get_envanter(self): return self.__envanter

    def altin_ekle(self, miktar):
        self.__altin += miktar

    def can_kaybet(self, miktar):
        self.__can -= miktar
        if self.__can < 0:
            self.__can = 0

    def envanter_ekle(self, esya):
        self.__envanter.append(esya)

    def hareket_et(self, yon):
        x, y = self.__konum
        if yon == "yukari":  y -= 1
        elif yon == "asagi": y += 1
        elif yon == "sol":   x -= 1
        elif yon == "sag":   x += 1

        if 0 <= x < IZGARA and 0 <= y < IZGARA:
            self.__konum = [x, y]
            return True
        return False


class Harita:
    def __init__(self):
        self.__sandiklar = {}
        self.__acildi = set()

        hazineler = [
            Hazine("Altin Kupa",      200, "🏆"),
            Hazine("Elmas Kolye",     350, "💎"),
            Hazine("Antik Yuzuk",     150, "💍"),
            Hazine("Altin Sikke",     100, "🪙"),
            Hazine("Mucevher Tasi",   500, "💠"),
            Hazine("Korsan Hazinesi", 999, "☠️"),
        ]
        tuzaklar = [
            Tuzak("Patlayan Bomba", 35, "💣"),
            Tuzak("Zehirli Ok",     20, "🏹"),
            Tuzak("Korsan Tuzagi",  25, "⚙️"),
            Tuzak("Lanetli Sandik", 40, "🔮"),
        ]

        tum_konumlar = [(x, y) for x in range(IZGARA) for y in range(IZGARA)]
        tum_konumlar.remove((0, 0))
        secilen = random.sample(tum_konumlar, TOPLAM_SANDIK)

        random.shuffle(hazineler)
        random.shuffle(tuzaklar)
        icerikler = hazineler[:6] + tuzaklar[:4]
        random.shuffle(icerikler)

        for i, konum in enumerate(secilen):
            self.__sandiklar[konum] = icerikler[i]

    def sandik_var_mi(self, x, y):
        return (x, y) in self.__sandiklar and (x, y) not in self.__acildi

    def sandik_acildi_mi(self, x, y):
        return (x, y) in self.__acildi

    def sandik_ac(self, x, y):
        konum = (x, y)
        if konum in self.__sandiklar and konum not in self.__acildi:
            self.__acildi.add(konum)
            return self.__sandiklar[konum]
        return None


class Parcacik:
    def __init__(self, x, y, renk, hiz_x, hiz_y, omur, boyut):
        self.x = x
        self.y = y
        self.renk = renk
        self.hiz_x = hiz_x
        self.hiz_y = hiz_y
        self.omur = omur
        self.maks_omur = omur
        self.boyut = boyut

    def guncelle(self):
        self.x += self.hiz_x
        self.y += self.hiz_y
        self.hiz_y += 0.15
        self.omur -= 1

    def ciz(self, yuzey):
        oran = self.omur / self.maks_omur
        r = int(self.renk[0] * oran)
        g = int(self.renk[1] * oran)
        b = int(self.renk[2] * oran)
        boyut = max(1, int(self.boyut * oran))
        pygame.draw.circle(yuzey, (r, g, b), (int(self.x), int(self.y)), boyut)

    def oldu_mu(self):
        return self.omur <= 0
