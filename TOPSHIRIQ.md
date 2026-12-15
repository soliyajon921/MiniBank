---
title: "1-chorak loyihasi: MiniBank — Python OOP konsol bankomati"
---

<div class="meta">

**Yo'nalish:** Advanced Back-end va DevOps (Python back-end) · **Sinf:** 9 · **Chorak:** I
**Dastur:** "Muhammad al-Xorazmiy vorislari" tizimi · **Mentor:** Abbos Ahmedov

</div>

## 1. Loyiha haqida

Siz konsolda ishlaydigan **MiniBank** dasturini yozasiz. Foydalanuvchi hisob ochadi, PIN bilan kiradi, pul qo'yadi, yechadi, boshqa hisobga o'tkazadi va amallar tarixini ko'radi. Barcha ma'lumotlar `data/bank.json` faylida saqlanadi, ya'ni dastur yopilib qayta ochilganda ham hisoblar yo'qolmaydi.

Loyiha 1-chorakda o'tilgan **barcha** mavzularni bitta ishlaydigan dasturda birlashtiradi.

| Mavzu (o'quv dasturi) | Loyihada qayerda ishlatiladi |
|---|---|
| 2. O'zgaruvchilar, toifalar, `input` | Ism, PIN, summalarni kiritish |
| 3. Operatorlar, `if/elif/else` | Summa va PIN shartlarini tekshirish |
| 4. `for`, `while`, `match/case` | Menyu sikli, 3 ta PIN urinishi, menyu tanlovi |
| 5. string, list, dict, tuple, set | Hisoblar lug'ati, tarix ro'yxati, satr formatlash |
| 6. Funksiyalar, DRY | `yordamchi.py`: `son_kirit()`, `pul()` |
| 7. `try/except`, fayllar | `bank.json` ni o'qish/yozish, noto'g'ri kiritishni ushlash |
| 8–9. Klass, obyekt, `__init__` | `Hisob` va `Bank` klasslari |
| 10. instance, static, class, maxsus metodlar | `pin_yaroqlimi()`, `dictdan()`, `__str__`, `__len__` |
| 11. Inkapsulyatsiya | `__balans`, `__pin`, `@property balans` |

## 2. Majburiy funksiyalar

1. **Hisob ochish:** ism, 4 xonali PIN, boshlang'ich summa. Hisob raqami avtomatik: `8600` + 4 ta tasodifiy raqam (takrorlanmaydi).
2. **Kirish:** hisob raqami + PIN. **3 marta** xato bo'lsa, "Karta bloklandi".
3. **Balansni ko'rish:** `300 000 so'm` ko'rinishida.
4. **Pul qo'yish:** summa musbat bo'lishi shart.
5. **Pul yechish:** kamida 1000, **1000 ga karrali**, balansdan oshmaydi.
6. **O'tkazma:** boshqa hisob raqamiga; hisob topilmasa yoki o'ziga bo'lsa xato chiqadi.
7. **Tarix:** oxirgi 10 ta amal (vaqt, amal turi, summa, qoldiq).
8. **PIN almashtirish:** joriy PIN tekshiriladi, yangisi 4 ta raqam.
9. **Saqlash:** har amaldan keyin `data/bank.json` yangilanadi. Fayl yo'q yoki buzilgan bo'lsa, dastur **yiqilmaydi**.
10. **Xatolar:** harf kiritilganda yoki noto'g'ri summada dastur to'xtamaydi, tushunarli xabar chiqaradi.

## 3. Boshlang'ich kod va tekshirish

Papkada tayyor skelet bor: `main.py`, `hisob.py`, `bank.py`, `yordamchi.py`. Har bir `# TODO` o'rniga kod yozasiz. **Klass va metod nomlarini o'zgartirmang.**

O'zingizni tekshirish uchun:

```
python tekshir.py
```

Natija `6/6` bo'lsa, asosiy qism tayyor. Keyin `python main.py` bilan dasturni qo'lda sinab ko'ring.

## 4. Individual vazifa (variant = jurnaldagi tartib raqamingiz)

Asosiy qismga qo'shimcha ravishda menyuga **o'z variantingizni** qo'shasiz. 15 dan katta raqamlar qaytadan boshlanadi (16 → 1, 17 → 2, …).

| № | Qo'shimcha funksiya |
|---|---|
| 1 | Valyuta ayirboshlash: USD/EUR/RUB kurslari lug'atda, so'mdan valyutaga va aksincha |
| 2 | Omonat kalkulyatori: summa, yillik foiz, oylar soni → yakuniy summa (murakkab foiz) |
| 3 | Kunlik yechish limiti: bir kunda jami 5 000 000 so'mdan ko'p yechib bo'lmaydi |
| 4 | Bloklanish faylda saqlansin: 3 xato PIN dan keyin hisob dastur qayta ochilganda ham bloklangan |
| 5 | Chek: oxirgi amalni `chek_<raqam>.txt` fayliga chiroyli formatda yozish |
| 6 | Kredit kalkulyatori: summa, foiz, muddat → oylik to'lov jadvali (`for` bilan) |
| 7 | Admin rejimi (maxfiy parol): barcha hisoblar ro'yxati va bankdagi umumiy pul |
| 8 | Tarixni filtrlash: faqat kirimlar / faqat chiqimlar / sana bo'yicha |
| 9 | Kommunal to'lovlar: gaz, elektr, internet — xizmatlar lug'ati, to'lov tarixga yoziladi |
| 10 | Telefon balansini to'ldirish: `+998` va operator kodi (90, 91, 93, 94, 97, 99 …) tekshiriladi |
| 11 | O'tkazma komissiyasi: 1% (kamida 500 so'm), komissiya tarixda alohida ko'rinadi |
| 12 | Hisobni yopish: faqat balans 0 bo'lsa, tasdiqlash so'raladi, fayldan o'chiriladi |
| 13 | Statistika: jami kirim, jami chiqim, eng katta amal, amallar soni |
| 14 | Jamg'arma maqsadi: maqsad summasi va matnli progress bar `[######----] 60%` |
| 15 | Reyting: balansi eng katta 5 ta hisob (`sorted` + `lambda`), ism qisman yashiriladi (`Al***`) |

## 5. Ish rejasi (tavsiya)

| Bosqich | Nima qilinadi |
|---|---|
| 1 | GitHub'da repo ochish, skeletni yuklash, `hisob.py` |
| 2 | `bank.py`: fayl bilan ishlash, hisob ochish, kirish, o'tkazma |
| 3 | `main.py`: menyular, `match/case`, xatolarni ushlash; `tekshir.py` → 6/6 |
| 4 | Individual variant, README, skrinshotlar, video, topshirish |

## 6. Topshirish (bitta joyga)

1. GitHub'da **public** repo oching. Nomi: `minibank-ism-familiya` (masalan `minibank-ali-valiyev`).
2. Kamida **5 ta commit** bo'lsin (har bosqichdan keyin). Bitta katta commit qabul qilinmaydi.
3. `README.md` ni to'ldiring: ism, sinf, variant raqami, ishga tushirish tartibi, 2–3 ta skrinshot.
4. 1–2 daqiqalik **video** yozing: dasturni ishlatib ko'rsating va individual variantingizni tushuntiring (Telegram yoki Google Drive havolasi).
5. Repo havolasi va video havolasini mentor bergan **yagona topshirish havolasi** orqali yuboring. Boshqa joyga (lichka, guruh) yuborilgan ish qabul qilinmaydi.

**Muddat:** chorak yakunidan oldin, aniq sanani mentor e'lon qiladi.

## 7. Baholash (joriy nazorat, 40 ball)

| Mezon | Ball |
|---|---|
| Majburiy funksiyalar ishlaydi (`tekshir.py` 6/6 + menyu to'liq) | 12 |
| OOP: klasslar, inkapsulyatsiya, static/class/maxsus metodlar to'g'ri ishlatilgan | 8 |
| `try/except` va fayl bilan ishlash: dastur hech qachon yiqilmaydi | 5 |
| Individual variant to'liq va to'g'ri bajarilgan | 5 |
| Kod sifati: funksiyalarga bo'lingan, tushunarli nomlar, takrorlanish yo'q | 4 |
| GitHub: 5+ commit, to'ldirilgan README, `.gitignore` | 3 |
| Video / himoya: kod qanday ishlashini o'zi tushuntira oladi | 3 |
| **Jami** | **40** |

**Halollik:** kod o'zingizniki bo'lishi kerak. Himoyada mentor istalgan qatorni tushuntirishni so'raydi. Tushuntira olmagan qism uchun ball berilmaydi. Bir xil kodlar ikkalasiga ham 0 ball.
