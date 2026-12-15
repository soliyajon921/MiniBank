"""O'z-o'zini tekshirish. Ishga tushirish: python tekshir.py
Barcha qatorlar [OK] bo'lsa — asosiy qism tayyor."""
import os
import tempfile

from bank import Bank
from hisob import Hisob

natija = []


def test(nom, funksiya):
    try:
        funksiya()
        natija.append(True)
        print(f"[OK]   {nom}")
    except Exception as e:  # noqa
        natija.append(False)
        print(f"[XATO] {nom}  ->  {type(e).__name__}: {e}")


def xato_kutiladi(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise AssertionError("ValueError chiqishi kerak edi")


fayl = os.path.join(tempfile.gettempdir(), "minibank_test.json")
if os.path.exists(fayl):
    os.remove(fayl)


def t1():
    h = Hisob("86000001", "Ali", "1234", 5000)
    assert h.balans == 5000
    assert h.pin_tekshir("1234") and not h.pin_tekshir("0000")


def t2():
    h = Hisob("86000001", "Ali", "1234")
    try:
        h.__balans
        raise AssertionError("__balans tashqaridan ko'rinmasligi kerak")
    except AttributeError:
        pass


def t3():
    h = Hisob("86000001", "Ali", "1234")
    h.pul_qoy(100000)
    h.pul_yech(30000)
    assert h.balans == 70000 and len(h) == 2
    xato_kutiladi(h.pul_qoy, -5)
    xato_kutiladi(h.pul_yech, 1500)
    xato_kutiladi(h.pul_yech, 999000)


def t4():
    assert Hisob.pin_yaroqlimi("0123") and not Hisob.pin_yaroqlimi("12a4")
    assert not Hisob.pin_yaroqlimi("123")


def t5():
    h = Hisob("86000001", "Ali", "1234", 7000)
    h2 = Hisob.dictdan(h.dictga())
    assert h2.balans == 7000 and h2.pin_tekshir("1234")
    assert "Ali" in str(h)


def t6():
    b = Bank(fayl)
    a = b.hisob_och("Ali", "1234", 500000)
    v = b.hisob_och("Vali", "1111")
    assert a.raqam.startswith("8600") and a.raqam != v.raqam
    b.otkazma(a, v.raqam, 50000)
    assert a.balans == 450000 and v.balans == 50000
    xato_kutiladi(b.otkazma, a, "00000000", 1000)
    xato_kutiladi(b.hisob_och, "Ali", "12")
    b2 = Bank(fayl)
    assert b2.kirish(a.raqam, "1234").balans == 450000
    assert b2.kirish(a.raqam, "9999") is None


test("Hisob yaratish, balans, pin_tekshir", t1)
test("Inkapsulyatsiya: __balans yashirin", t2)
test("pul_qoy / pul_yech va xatolar", t3)
test("staticmethod pin_yaroqlimi", t4)
test("dictga / dictdan / __str__", t5)
test("Bank: hisob ochish, o'tkazma, faylga saqlash", t6)
print(f"\nNatija: {sum(natija)}/{len(natija)}")
if os.path.exists(fayl):
    os.remove(fayl)
