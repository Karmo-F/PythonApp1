# Ülesanne 1: Saatmistasu
#
#   E-pood lisab tellimusele 5 eurot saatmistasu, kui tellimus on alla 50 euro.
#   Küsi kasutajalt tellimuse summa. Kui see on alla 50, liida sellele 5. Prindi
#   summa, mida tuleb maksta.
#
#   sisend 1  tellimuse summa eurodes (täisarv)
#   väljund   prindi summa, mida tuleb maksta
#
# Kontrolli: python test.py 1

try:
    summa = float(input("Sisesta tellimuse summa: "))
    if summa < 50:
        summa += 5
        print("Sinu tellimuse summa on", summa, "$")
    else:
        print("Sinu tellimuse summa on", summa, "$")
except ValueError:
    print("Sisestage arv")