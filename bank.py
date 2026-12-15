"""Bank klassi: hisoblarni boshqaradi va data/bank.json fayliga saqlaydi."""
import json
import os
import random

from hisob import Hisob

FAYL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "bank.json")


class Bank:
    def __init__(self, fayl=FAYL):
        self.fayl = fayl
        self.hisoblar = {}   # {raqam: Hisob}
        self.yukla()

    def yukla(self):
        """Fayldan o'qiydi. Fayl yo'q yoki buzilgan bo'lsa — dastur yiqilmaydi."""
        try:
            with open(self.fayl, encoding="utf-8") as f:
                royxat = json.load(f)
            self.hisoblar = {d["raqam"]: Hisob.dictdan(d) for d in royxat}
        except FileNotFoundError:
            self.hisoblar = {}
        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("Diqqat: bank.json fayli buzilgan, bo'sh bank bilan boshlanadi.")
            self.hisoblar = {}

    def saqla(self):
        """Barcha hisoblarni JSON faylga yozadi (with open, ensure_ascii=False)."""
        papka = os.path.dirname(self.fayl)
        if papka:
            os.makedirs(papka, exist_ok=True)
        vaqtinchalik = self.fayl + ".tmp"
        with open(vaqtinchalik, "w", encoding="utf-8") as f:
            json.dump([h.dictga() for h in self.hisoblar.values()], f, ensure_ascii=False, indent=2)
        os.replace(vaqtinchalik, self.fayl)   # yozish yarim yo'lda uzilsa ham eski fayl buzilmaydi

    def yangi_raqam(self):
        """'8600' + 4 ta tasodifiy raqam. Takrorlanmaydi."""
        if len(self.hisoblar) >= 10_000:
            raise ValueError("Bo'sh hisob raqami qolmadi.")
        while True:
            raqam = "8600" + "".join(random.choice("0123456789") for _ in range(4))
            if raqam not in self.hisoblar:
                return raqam

    def hisob_och(self, egasi, pin, boshlangich=0):
        """Yangi hisob ochadi, saqlaydi va Hisob obyektini qaytaradi.
        Ism bo'sh yoki PIN yaroqsiz bo'lsa -> ValueError."""
        egasi = egasi.strip()
        if not egasi:
            raise ValueError("Ism bo'sh bo'lmasligi kerak.")
        if not Hisob.pin_yaroqlimi(pin):
            raise ValueError("PIN 4 ta raqamdan iborat bo'lishi kerak.")
        if boshlangich < 0:
            raise ValueError("Boshlang'ich summa manfiy bo'lmasligi kerak.")
        h = Hisob(self.yangi_raqam(), egasi, pin)
        if boshlangich > 0:
            h.pul_qoy(boshlangich)
        self.hisoblar[h.raqam] = h
        self.saqla()
        return h

    def kirish(self, raqam, pin):
        """Raqam va PIN to'g'ri bo'lsa Hisob, aks holda None."""
        h = self.hisoblar.get(raqam)
        if h is None or h.bloklangan or not h.pin_tekshir(pin):
            return None
        return h

    def blokla(self, raqam):
        """4-variant: 3 marta xato PIN dan keyin hisob bloklanadi va bu faylda saqlanadi."""
        h = self.hisoblar.get(raqam)
        if h is not None:
            h.bloklangan = True
            self.saqla()

    def otkazma(self, kimdan, kimga_raqam, summa):
        """kimdan (Hisob) -> kimga_raqam. Qabul qiluvchi yo'q bo'lsa yoki o'ziga bo'lsa -> ValueError."""
        kimga = self.hisoblar.get(kimga_raqam)
        if kimga is None:
            raise ValueError("Bunday hisob raqami topilmadi.")
        if kimga.raqam == kimdan.raqam:
            raise ValueError("O'zingizning hisobingizga o'tkazib bo'lmaydi.")
        kimdan.otkazma_chiqim(summa, kimga.raqam)
        kimga.otkazma_kirim(summa, kimdan.raqam)
        self.saqla()

    def hisob_yop(self, raqam):
        """12-variant: hisobni o'chiradi (faqat balans 0 bo'lsa)."""
        h = self.hisoblar.get(raqam)
        if h is None:
            raise ValueError("Hisob topilmadi.")
        if h.balans != 0:
            raise ValueError("Hisobni yopish uchun balans 0 bo'lishi kerak.")
        del self.hisoblar[raqam]
        self.saqla()

    def jami_pul(self):
        return sum(h.balans for h in self.hisoblar.values())

    def __len__(self):
        return len(self.hisoblar)
