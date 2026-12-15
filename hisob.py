"""Hisob klassi: bitta bank hisobi."""
from datetime import datetime


class Hisob:
    bank_nomi = "MiniBank"     # class atributi
    min_yechish = 1000         # eng kichik yechish summasi
    kunlik_limit = 5_000_000   # 3-variant: bir kunda yechish mumkin bo'lgan eng ko'p summa

    def __init__(self, raqam, egasi, pin, balans=0, tarix=None, bloklangan=False, maqsad=0):
        self.raqam = raqam
        self.egasi = egasi
        self.__pin = str(pin)            # private: tashqaridan ko'rinmaydi
        self.__balans = balans           # private: faqat metodlar orqali o'zgaradi
        self.tarix = tarix if tarix is not None else []
        self.bloklangan = bloklangan     # 4-variant: bloklanish faylda saqlanadi
        self.maqsad = maqsad             # 14-variant: jamg'arma maqsadi

    @property
    def balans(self):
        """Getter: balansni faqat o'qish mumkin."""
        return self.__balans

    def pin_tekshir(self, pin):
        """PIN to'g'ri bo'lsa True, aks holda False qaytaradi."""
        return str(pin) == self.__pin

    def pin_almashtir(self, eski, yangi):
        """Eski PIN noto'g'ri yoki yangi PIN yaroqsiz bo'lsa -> ValueError."""
        if not self.pin_tekshir(eski):
            raise ValueError("Joriy PIN noto'g'ri.")
        if not Hisob.pin_yaroqlimi(yangi):
            raise ValueError("Yangi PIN 4 ta raqamdan iborat bo'lishi kerak.")
        self.__pin = str(yangi)
        self._yoz("PIN almashtirildi", 0)

    def pul_qoy(self, summa):
        """summa <= 0 bo'lsa -> ValueError. Aks holda balansga qo'shing va tarixga yozing."""
        if summa <= 0:
            raise ValueError("Summa musbat bo'lishi kerak.")
        self.__balans += summa
        self._yoz("Pul qo'yish", summa)

    def pul_yech(self, summa):
        """Shartlar: summa >= 1000, 1000 ga karrali, balansdan oshmasin. Aks holda ValueError."""
        if summa < Hisob.min_yechish:
            raise ValueError(f"Eng kam yechish summasi — {Hisob.min_yechish} so'm.")
        if summa % 1000 != 0:
            raise ValueError("Summa 1000 ga karrali bo'lishi kerak.")
        if summa > self.__balans:
            raise ValueError("Hisobingizda mablag' yetarli emas.")
        if self.bugun_yechilgan() + summa > Hisob.kunlik_limit:
            qoldi = Hisob.kunlik_limit - self.bugun_yechilgan()
            raise ValueError(f"Kunlik yechish limiti 5 000 000 so'm. Bugun yana {qoldi:,} so'm yechish mumkin.".replace(",", " "))
        self.__balans -= summa
        self._yoz("Pul yechish", -summa)

    def tolov(self, summa, izoh):
        """Har qanday to'lov (kommunal, telefon, komissiya): balansdan yechiladi."""
        if summa <= 0:
            raise ValueError("Summa musbat bo'lishi kerak.")
        if summa > self.__balans:
            raise ValueError("Hisobingizda mablag' yetarli emas.")
        self.__balans -= summa
        self._yoz(izoh, -summa)

    def otkazma_chiqim(self, summa, kimga):
        """O'tkazma jo'natilganda: balansdan ayiriladi."""
        if summa <= 0:
            raise ValueError("Summa musbat bo'lishi kerak.")
        if summa > self.__balans:
            raise ValueError("Hisobingizda mablag' yetarli emas.")
        self.__balans -= summa
        self._yoz(f"O'tkazma -> {kimga}", -summa)

    def otkazma_kirim(self, summa, kimdan):
        """O'tkazma kelganda: balansga qo'shiladi."""
        self.__balans += summa
        self._yoz(f"O'tkazma <- {kimdan}", summa)

    def _yoz(self, amal, summa):
        """Tarixga yozuv qo'shadi: {"vaqt", "amal", "summa", "qoldiq"}. Kirim — musbat, chiqim — manfiy summa."""
        self.tarix.append({
            "vaqt": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "amal": amal,
            "summa": summa,
            "qoldiq": self.__balans,
        })

    def bugun_yechilgan(self):
        """Bugun naqd yechilgan jami summa (3-variant)."""
        bugun = datetime.now().strftime("%Y-%m-%d")
        return sum(-y["summa"] for y in self.tarix if y["amal"] == "Pul yechish" and y["vaqt"].startswith(bugun))

    @staticmethod
    def pin_yaroqlimi(pin):
        """PIN satr, 4 ta belgi va faqat raqamlardan iborat bo'lsa True."""
        return isinstance(pin, str) and len(pin) == 4 and pin.isdigit()

    @classmethod
    def dictdan(cls, d):
        """Lug'atdan (JSON'dan o'qilgan) Hisob obyekti yaratadi."""
        return cls(
            d["raqam"],
            d["egasi"],
            d["pin"],
            d.get("balans", 0),
            d.get("tarix", []),
            d.get("bloklangan", False),
            d.get("maqsad", 0),
        )

    def dictga(self):
        """Obyektni JSON'ga yozish uchun lug'atga aylantiradi."""
        return {
            "raqam": self.raqam,
            "egasi": self.egasi,
            "pin": self.__pin,
            "balans": self.__balans,
            "tarix": self.tarix,
            "bloklangan": self.bloklangan,
            "maqsad": self.maqsad,
        }

    def __str__(self):
        balans = f"{self.__balans:,}".replace(",", " ")
        return f"{self.raqam} | {self.egasi} | {balans} so'm"

    def __repr__(self):
        return f"Hisob({self.raqam!r}, {self.egasi!r})"

    def __len__(self):
        return len(self.tarix)
