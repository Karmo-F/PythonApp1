# Ülesanne 10: Ostukorv
#
#   Sõnastikus `prices` on poe hinnakiri: toote nimi ja hind eurodes, näiteks
#   `{"piim": 2, "leib": 3, "juust": 8}`. Ostukorvi pandud toodete nimed on
#   listis `cart`; sama toode võib olla mitu korda. Kirjuta funktsioon
#   `cart_total`, millel on kaks parameetrit: `prices` ja `cart`. Funktsioon
#   käib `for` tsükliga `cart` läbi ja liidab hinnad kokku. Kui toodet
#   hinnakirjas pole, jäetakse see vahele. Kui summa on üle 100 euro, tehakse 10
#   eurot allahindlust. Siis tagastab ta summa. Sõnastikku ennast ära muuda.
#   Testid kutsuvad funktsiooni ise välja, aga proovimiseks võid seda ka ise
#   teha.
#
#   prices                    hinnakiri: toode → hind eurodes (sõnastik: nimi → arv)
#   cart                      ostukorvi toodete nimed (stringide list)
#   cart_total(prices, cart)  funktsioon, mille sa kirjutad, tagastab summa, mida tuleb maksta (väljund)
#
# Kontrolli: python test.py 10
