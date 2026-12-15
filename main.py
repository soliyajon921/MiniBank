"""MiniBank — konsol bankomat. Ishga tushirish: python main.py"""
from bank import Bank
from variantlar import qoshimcha_menyu, tarix_chiqar
from yordamchi import chiziq, pul, son_kirit

MAX_URINISH = 3


def hisob_menyusi(bank, h):
    """Kirgan foydalanuvchi menyusi (match/case).
    1. Balans  2. Pul qo'yish  3. Pul yechish  4. O'tkazma
    5. Tarix (oxirgi 10 ta)  6. PIN almashtirish  7. Qo'shimcha xizmatlar  0. Chiqish"""
    while True:
        chiziq()
        print(f"{h.egasi} | hisob {h.raqam}")
        print("1. Balans  2. Pul qo'yish  3. Pul yechish  4. O'tkazma")
        print("5. Tarix  6. PIN almashtirish  7. Qo'shimcha xizmatlar  0. Chiqish")
        try:
            match input("Tanlov: ").strip():
                case "1":
                    print(f"Balans: {pul(h.balans)}")
                case "2":
                    h.pul_qoy(son_kirit("Qo'yiladigan summa: "))
                    print(f"Qabul qilindi. Balans: {pul(h.balans)}")
                case "3":
                    h.pul_yech(son_kirit("Yechiladigan summa (1000 ga karrali): "))
                    print(f"Pulingizni oling. Qoldiq: {pul(h.balans)}")
                case "4":
                    kimga = input("Qabul qiluvchi hisob raqami: ").strip()
                    bank.otkazma(h, kimga, son_kirit("Summa: "))
                    print(f"O'tkazildi. Qoldiq: {pul(h.balans)}")
                case "5":
                    tarix_chiqar(h.tarix)
                case "6":
                    h.pin_almashtir(input("Joriy PIN: ").strip(), input("Yangi PIN (4 raqam): ").strip())
                    print("PIN almashtirildi.")
                case "7":
                    if qoshimcha_menyu(bank, h):
                        return
                case "0":
                    print("Kartangizni oling. Xayr!")
                    return
                case _:
                    print("Noto'g'ri tanlov.")
            bank.saqla()
        except ValueError as e:
            print(f"Xato: {e}")


def kirish(bank):
    """Hisob raqami va PIN so'raydi. 3 marta xato -> "Karta bloklandi"."""
    raqam = input("Hisob raqami: ").strip()
    if raqam in bank.hisoblar and bank.hisoblar[raqam].bloklangan:
        print("Karta bloklangan. Bankka murojaat qiling.")
        return
    for urinish in range(1, MAX_URINISH + 1):
        h = bank.kirish(raqam, input("PIN: ").strip())
        if h is not None:
            print(f"Xush kelibsiz, {h.egasi}!")
            hisob_menyusi(bank, h)
            return
        qoldi = MAX_URINISH - urinish
        if qoldi:
            print(f"Raqam yoki PIN noto'g'ri. Qolgan urinishlar: {qoldi}")
    bank.blokla(raqam)
    print("Karta bloklandi.")


def main():
    bank = Bank()
    while True:
        chiziq("=")
        print(f"   MINIBANK  (hisoblar soni: {len(bank)})")
        chiziq("=")
        print("1. Hisob ochish  2. Kirish  0. Dasturdan chiqish")
        match input("Tanlov: ").strip():
            case "1":
                try:
                    h = bank.hisob_och(input("Ism familiya: "), input("4 xonali PIN: ").strip(), son_kirit("Boshlang'ich summa: "))
                    print(f"Hisob ochildi! Raqamingiz: {h.raqam}")
                except ValueError as e:
                    print(f"Xato: {e}")
            case "2":
                kirish(bank)
            case "0":
                print("Xayr!")
                break
            case _:
                print("Noto'g'ri tanlov.")


if __name__ == "__main__":
    main()
