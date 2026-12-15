# MiniBank — Python OOP konsol bankomati

> 9-sinf · Python back-end · 1-chorak loyihasi. Topshiriq: [TOPSHIRIQ.md](TOPSHIRIQ.md)

| | |
|---|---|
| **O'quvchi** | Ism Familiya |
| **Sinf / guruh** | 9-... |
| **Variant** | 1–15 — barcha individual variantlar «Qo'shimcha xizmatlar» menyusida |

## Ishga tushirish

```bash
python main.py       # dastur
python tekshir.py    # o'z-o'zini tekshirish → Natija: 6/6
```

Python 3.10+ kerak (`match/case` uchun). Tashqi kutubxona kerak emas.

## Fayllar

| Fayl | Vazifasi |
|---|---|
| `main.py` | Menyular (`match/case`), kirish va 3 ta urinish |
| `hisob.py` | `Hisob` klassi: yashirin `__balans` va `__pin`, `@property`, `@staticmethod`, `@classmethod`, `__str__`, `__len__` |
| `bank.py` | `Bank` klassi: hisob ochish, kirish, o'tkazma, bloklash, `data/bank.json` ga saqlash |
| `variantlar.py` | 15 ta individual variant — «Qo'shimcha xizmatlar» menyusi |
| `yordamchi.py` | `son_kirit`, `kasr_kirit` (try/except), `pul()` formatlash |
| `tekshir.py` | Avtomatik tekshiruv (6 ta test) |

## Imkoniyatlar

- [x] Hisob ochish (raqam `8600XXXX`, takrorlanmaydi)
- [x] Kirish — 3 marta xato PIN dan keyin karta bloklanadi (faylda saqlanadi)
- [x] Balans, pul qo'yish, pul yechish (kamida 1000, 1000 ga karrali, balansdan oshmasin)
- [x] O'tkazma (qabul qiluvchi tekshiriladi, o'ziga o'tkazib bo'lmaydi)
- [x] Tarix — oxirgi 10 ta amal: vaqt, amal, summa, qoldiq
- [x] PIN almashtirish
- [x] JSON faylga saqlash — fayl yo'q yoki buzilgan bo'lsa ham dastur yiqilmaydi
- [x] Noto'g'ri kiritishlar (harf, manfiy son) ushlanadi — dastur to'xtab qolmaydi
- [x] Individual variantlar (1–15):

| № | Variant | № | Variant |
|---|---|---|---|
| 1 | Valyuta ayirboshlash (USD/EUR/RUB) | 9 | Kommunal to'lovlar |
| 2 | Omonat kalkulyatori (murakkab foiz) | 10 | Telefon balansini to'ldirish (+998, operator kodi) |
| 3 | Kunlik yechish limiti (5 mln) | 11 | Komissiyali o'tkazma (1%, kamida 500) |
| 4 | Bloklanish faylda saqlanadi | 12 | Hisobni yopish (balans 0 bo'lsa) |
| 5 | Chek chiqarish (`data/chek_<raqam>.txt`) | 13 | Statistika: kirim, chiqim, eng katta amal |
| 6 | Kredit kalkulyatori (annuitet jadvali) | 14 | Jamg'arma maqsadi (progress bar) |
| 7 | Admin rejimi (parol: `admin2026`) | 15 | Reyting — TOP-5 hisob |
| 8 | Tarixni filtrlash (kirim/chiqim/sana) | | |

## Skrinshotlar

![Hisob ochish](screenshots/01-hisob-ochish.png)
![Amallar va tarix](screenshots/02-amallar-va-tarix.png)
![Qo'shimcha xizmatlar](screenshots/03-qoshimcha-xizmatlar.png)
![PIN bloklash](screenshots/04-pin-bloklash.png)

## Video

Havola: ...
