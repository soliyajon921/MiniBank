"""Yordamchi funksiyalar (DRY prinsipi)."""


def son_kirit(matn):
    """Foydalanuvchi butun son kiritmaguncha qayta so'raydi (try/except)."""
    while True:
        qiymat = input(matn).strip().replace(" ", "")
        try:
            return int(qiymat)
        except ValueError:
            print("Iltimos, faqat butun son kiriting (masalan: 50000).")


def kasr_kirit(matn):
    """Kasr son (foiz, kurs) kiritilmaguncha qayta so'raydi. Vergul ham qabul qilinadi."""
    while True:
        qiymat = input(matn).strip().replace(" ", "").replace(",", ".")
        try:
            return float(qiymat)
        except ValueError:
            print("Iltimos, son kiriting (masalan: 18.5).")


def chiziq(belgi="-", uzunlik=34):
    print(belgi * uzunlik)


def pul(summa):
    """300000 -> "300 000 so'm" """
    return f"{round(summa):,}".replace(",", " ") + " so'm"
