"""Individual variantlar (1–15): «Qo'shimcha xizmatlar» menyusi.
Har bir funksiya (bank, h) oladi; xato bo'lsa ValueError chiqaradi — main.py uni ushlaydi."""
import os
import re
from datetime import datetime

from yordamchi import chiziq, kasr_kirit, pul, son_kirit

# 1-variant: valyuta kurslari (1 birlik = necha so'm, taxminiy)
KURSLAR = {"USD": 12_650, "EUR": 13_300, "RUB": 140}
# 7-variant: admin rejimi paroli
ADMIN_PAROL = "admin2026"
# 9-variant: kommunal xizmatlar
XIZMATLAR = {"1": "Gaz", "2": "Elektr energiya", "3": "Internet", "4": "Ichimlik suvi"}
# 10-variant: O'zbekiston mobil operator kodlari
OPERATOR_KODLARI = {"33", "50", "77", "88", "90", "91", "93", "94", "95", "97", "98", "99"}
DATA_PAPKA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def valyuta(bank, h):
    """1. Valyuta ayirboshlash: so'mdan valyutaga va aksincha."""
    print("Kurslar (taxminiy):", ", ".join(f"1 {v} = {pul(k)}" for v, k in KURSLAR.items()))
    v = input("Valyuta (USD/EUR/RUB): ").strip().upper()
    if v not in KURSLAR:
        raise ValueError("Bunday valyuta yo'q.")
    yonalish = input("1 - so'm -> valyuta, 2 - valyuta -> so'm: ").strip()
    if yonalish == "1":
        summa = son_kirit("So'm miqdori: ")
        print(f"{pul(summa)} = {summa / KURSLAR[v]:.2f} {v}")
    elif yonalish == "2":
        summa = kasr_kirit(f"{v} miqdori: ")
        print(f"{summa:.2f} {v} = {pul(summa * KURSLAR[v])}")
    else:
        raise ValueError("Noto'g'ri tanlov.")


def omonat(bank, h):
    """2. Omonat kalkulyatori: murakkab foiz (har oy foiz qo'shiladi)."""
    summa = son_kirit("Omonat summasi: ")
    foiz = kasr_kirit("Yillik foiz (%): ")
    oylar = son_kirit("Necha oyga: ")
    if summa <= 0 or foiz < 0 or oylar <= 0:
        raise ValueError("Qiymatlar musbat bo'lishi kerak.")
    yakuniy = summa * (1 + foiz / 100 / 12) ** oylar
    print(f"{oylar} oydan keyin: {pul(yakuniy)} (daromad: {pul(yakuniy - summa)})")


def kunlik_limit(bank, h):
    """3. Kunlik yechish limiti: bugun qancha yechildi va yana qancha mumkin."""
    bugun = h.bugun_yechilgan()
    print(f"Kunlik limit: {pul(h.kunlik_limit)}")
    print(f"Bugun yechildi: {pul(bugun)} | Yana yechish mumkin: {pul(h.kunlik_limit - bugun)}")


def bloklanish(bank, h):
    """4. Bloklanish faylda saqlanadi — bu yerda faqat holat ko'rsatiladi."""
    print("3 marta noto'g'ri PIN kiritilsa, hisob bloklanadi va dastur qayta ochilganda ham bloklangan bo'lib qoladi.")
    bloklar = [x.raqam for x in bank.hisoblar.values() if x.bloklangan]
    print(f"Hozir bloklangan hisoblar soni: {len(bloklar)}")


def chek(bank, h):
    """5. Oxirgi amalni chek_<raqam>.txt fayliga yozish."""
    if not h.tarix:
        raise ValueError("Hali hech qanday amal bajarilmagan.")
    y = h.tarix[-1]
    os.makedirs(DATA_PAPKA, exist_ok=True)
    fayl = os.path.join(DATA_PAPKA, f"chek_{h.raqam}.txt")
    qatorlar = [
        "=" * 32,
        f"{h.bank_nomi:^32}",
        "=" * 32,
        f"Hisob:   {h.raqam}",
        f"Egasi:   {h.egasi}",
        f"Vaqt:    {y['vaqt']}",
        f"Amal:    {y['amal']}",
        f"Summa:   {pul(abs(y['summa']))}",
        f"Qoldiq:  {pul(y['qoldiq'])}",
        "-" * 32,
        f"{'Rahmat!':^32}",
    ]
    with open(fayl, "w", encoding="utf-8") as f:
        f.write("\n".join(qatorlar) + "\n")
    print(f"Chek saqlandi: data/chek_{h.raqam}.txt")


def kredit(bank, h):
    """6. Kredit kalkulyatori: annuitet oylik to'lov jadvali (for bilan)."""
    summa = son_kirit("Kredit summasi: ")
    foiz = kasr_kirit("Yillik foiz (%): ")
    oylar = son_kirit("Muddat (oy): ")
    if summa <= 0 or foiz < 0 or oylar <= 0:
        raise ValueError("Qiymatlar musbat bo'lishi kerak.")
    r = foiz / 100 / 12
    oylik = summa / oylar if r == 0 else summa * r / (1 - (1 + r) ** -oylar)
    qarz = summa
    sarlavha = ("Oy", "To'lov", "Foiz", "Asosiy", "Qoldiq")
    print(f"{sarlavha[0]:>3} | {sarlavha[1]:>12} | {sarlavha[2]:>10} | {sarlavha[3]:>12} | {sarlavha[4]:>12}")
    for oy in range(1, oylar + 1):
        foiz_qismi = qarz * r
        asosiy = oylik - foiz_qismi
        qarz = max(0, qarz - asosiy)
        print(f"{oy:>3} | {oylik:>12,.0f} | {foiz_qismi:>10,.0f} | {asosiy:>12,.0f} | {qarz:>12,.0f}".replace(",", " "))
    print(f"Jami to'lov: {pul(oylik * oylar)}")


def admin(bank, h):
    """7. Admin rejimi: barcha hisoblar va bankdagi umumiy pul."""
    if input("Admin paroli: ") != ADMIN_PAROL:
        raise ValueError("Parol noto'g'ri.")
    for x in bank.hisoblar.values():
        print(x, "| BLOKLANGAN" if x.bloklangan else "")
    print(f"Hisoblar: {len(bank)} | Bankdagi umumiy pul: {pul(bank.jami_pul())}")
    raqam = input("Blokdan chiqarish uchun hisob raqami (yoki Enter): ").strip()
    if raqam:
        x = bank.hisoblar.get(raqam)
        if x is None:
            raise ValueError("Hisob topilmadi.")
        x.bloklangan = False
        print("Hisob blokdan chiqarildi.")


def tarix_filtr(bank, h):
    """8. Tarixni filtrlash: kirimlar / chiqimlar / sana bo'yicha."""
    t = input("1 - kirimlar, 2 - chiqimlar, 3 - sana bo'yicha: ").strip()
    if t == "1":
        natija = [y for y in h.tarix if y["summa"] > 0]
    elif t == "2":
        natija = [y for y in h.tarix if y["summa"] < 0]
    elif t == "3":
        sana = input("Sana (YYYY-MM-DD): ").strip()
        natija = [y for y in h.tarix if y["vaqt"].startswith(sana)]
    else:
        raise ValueError("Noto'g'ri tanlov.")
    tarix_chiqar(natija)


def kommunal(bank, h):
    """9. Kommunal to'lovlar: xizmat tanlanadi, to'lov tarixga yoziladi."""
    for k, v in XIZMATLAR.items():
        print(f"{k}. {v}")
    xizmat = XIZMATLAR.get(input("Xizmat: ").strip())
    if xizmat is None:
        raise ValueError("Bunday xizmat yo'q.")
    abonent = input("Abonent raqami: ").strip()
    if not abonent.isdigit():
        raise ValueError("Abonent raqami faqat raqamlardan iborat bo'lsin.")
    h.tolov(son_kirit("Summa: "), f"Kommunal: {xizmat} ({abonent})")
    print("To'lov qabul qilindi.")


def telefon(bank, h):
    """10. Telefon balansini to'ldirish: +998 va operator kodi tekshiriladi."""
    raqam = input("Telefon (+998XXXXXXXXX): ").strip().replace(" ", "").replace("-", "")
    m = re.fullmatch(r"\+998(\d{2})(\d{7})", raqam)
    if not m or m.group(1) not in OPERATOR_KODLARI:
        raise ValueError("Telefon raqami noto'g'ri yoki operator kodi noma'lum.")
    h.tolov(son_kirit("Summa: "), f"Telefon: {raqam}")
    print("Telefon balansi to'ldirildi.")


def komissiyali_otkazma(bank, h):
    """11. O'tkazma komissiyasi: 1% (kamida 500 so'm), tarixda alohida ko'rinadi."""
    kimga = input("Qabul qiluvchi hisob raqami: ").strip()
    summa = son_kirit("Summa: ")
    komissiya = max(500, summa // 100)
    if summa + komissiya > h.balans:
        raise ValueError(f"Mablag' yetarli emas (summa + komissiya {pul(komissiya)}).")
    bank.otkazma(h, kimga, summa)
    h.tolov(komissiya, "Komissiya (1%)")
    print(f"O'tkazildi: {pul(summa)}, komissiya: {pul(komissiya)}")


def hisob_yopish(bank, h):
    """12. Hisobni yopish: faqat balans 0 bo'lsa, tasdiqlash so'raladi."""
    if h.balans != 0:
        raise ValueError("Hisobni yopish uchun balans 0 bo'lishi kerak.")
    if input("Hisob butunlay o'chiriladi. Tasdiqlaysizmi? (ha/yo'q): ").strip().lower() != "ha":
        print("Bekor qilindi.")
        return False
    bank.hisob_yop(h.raqam)
    print("Hisob yopildi.")
    return True


def statistika(bank, h):
    """13. Statistika: jami kirim, jami chiqim, eng katta amal, amallar soni."""
    kirim = sum(y["summa"] for y in h.tarix if y["summa"] > 0)
    chiqim = -sum(y["summa"] for y in h.tarix if y["summa"] < 0)
    print(f"Amallar soni: {len(h)}")
    print(f"Jami kirim:  {pul(kirim)}")
    print(f"Jami chiqim: {pul(chiqim)}")
    if h.tarix:
        katta = max(h.tarix, key=lambda y: abs(y["summa"]))
        print(f"Eng katta amal: {katta['amal']} — {pul(abs(katta['summa']))} ({katta['vaqt']})")


def jamgarma(bank, h):
    """14. Jamg'arma maqsadi: matnli progress bar."""
    if h.maqsad <= 0 or input("Yangi maqsad qo'yasizmi? (ha/yo'q): ").strip().lower() == "ha":
        maqsad = son_kirit("Maqsad summasi: ")
        if maqsad <= 0:
            raise ValueError("Maqsad musbat bo'lishi kerak.")
        h.maqsad = maqsad
    foiz = min(100, round(h.balans * 100 / h.maqsad))
    toldi = foiz // 10
    print(f"Maqsad: {pul(h.maqsad)}")
    print(f"[{'#' * toldi}{'-' * (10 - toldi)}] {foiz}%")


def reyting(bank, h):
    """15. Reyting: balansi eng katta 5 ta hisob, ism qisman yashiriladi."""
    top = sorted(bank.hisoblar.values(), key=lambda x: x.balans, reverse=True)[:5]
    for i, x in enumerate(top, 1):
        print(f"{i}. {x.egasi[:2]}*** — {pul(x.balans)}")


def tarix_chiqar(royxat):
    if not royxat:
        print("Amallar yo'q.")
        return
    for y in royxat[-10:]:
        belgi = "+" if y["summa"] > 0 else ""
        print(f"{y['vaqt']} | {y['amal']:<24} | {belgi}{pul(y['summa'])} | qoldiq {pul(y['qoldiq'])}")


VARIANTLAR = {
    1: ("Valyuta ayirboshlash", valyuta),
    2: ("Omonat kalkulyatori", omonat),
    3: ("Kunlik yechish limiti", kunlik_limit),
    4: ("Bloklanish holati", bloklanish),
    5: ("Chek chiqarish", chek),
    6: ("Kredit kalkulyatori", kredit),
    7: ("Admin rejimi", admin),
    8: ("Tarixni filtrlash", tarix_filtr),
    9: ("Kommunal to'lovlar", kommunal),
    10: ("Telefon balansini to'ldirish", telefon),
    11: ("Komissiyali o'tkazma", komissiyali_otkazma),
    12: ("Hisobni yopish", hisob_yopish),
    13: ("Statistika", statistika),
    14: ("Jamg'arma maqsadi", jamgarma),
    15: ("Reyting (TOP-5)", reyting),
}


def qoshimcha_menyu(bank, h):
    """«Qo'shimcha xizmatlar» menyusi. True qaytarsa — hisob yopildi, menyudan chiqiladi."""
    while True:
        chiziq()
        print("QO'SHIMCHA XIZMATLAR (variantlar)")
        for n, (nom, _) in VARIANTLAR.items():
            print(f"{n:>2}. {nom}")
        print(" 0. Orqaga")
        tanlov = son_kirit("Tanlov: ")
        if tanlov == 0:
            return False
        if tanlov not in VARIANTLAR:
            print("Noto'g'ri tanlov.")
            continue
        try:
            yopildi = VARIANTLAR[tanlov][1](bank, h)
            bank.saqla()
            if yopildi is True:
                return True
        except ValueError as e:
            print(f"Xato: {e}")
        print(f"Vaqt: {datetime.now():%H:%M}")
