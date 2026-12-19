"""Як репліка зливає свою версію з чужою. Крок 4 — ваш.

Версія — це dict:
    {"znach": <значення>, "ts": <час запису за годинником репліки>, "vuzol": "R1"}
Для журналу замірів `znach` — список записів {"id": "a1b2c3", "tekst": "...", "vuzol": "R1"}.

Перевірка: `python perevirka_zlyttia.py`.
"""


def obyednaty(mia, chuzha):
    """об'єднання записів журналу за id без втрат; для не-списків — LWW

    mia — версія цієї репліки (або None, якщо ключа ще немає), chuzha — версія сусіда.
    Повертає версію, яка лишиться на репліці.
    """
    if mia is None:
        return chuzha
    if chuzha is None:
        return mia
    if isinstance(mia["znach"], list) and isinstance(chuzha["znach"], list):
        zapysy = {}
        for e in mia["znach"] + chuzha["znach"]:
            zapysy.setdefault(e["id"], e)
        novisha = max(mia, chuzha, key=lambda v: (v["ts"], v["vuzol"]))
        return {
            "znach": sorted(zapysy.values(), key=lambda e: e["id"]),
            "ts": novisha["ts"],
            "vuzol": novisha["vuzol"],
        }
    return max(mia, chuzha, key=lambda v: (v["ts"], v["vuzol"]))