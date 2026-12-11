# Ülesanne 2: Bussipilet
#
#   Bussipileti hind oleneb vanusest. Alla 7-aastased sõidavad tasuta (0 eurot).
#   Kuni 19-aastased ja 63-aastased või vanemad maksavad 1 euro. Kõik teised
#   maksavad 2 eurot. Küsi kasutajalt vanus ja prindi hind. Viimane arv, mille
#   programm prindib, peab olema hind.
#
#   sisend 1  sõitja vanus aastates (täisarv)
#   väljund   prindi pileti hind eurodes
#
# Kontrolli: python test.py 2

try:
    vanus = float(input("Sisesta vanus: "))
    if 0<vanus <=7:
        print("Pilet on tasuta")
    elif 7<vanus<=19:
        print("Sinu pilet maksab 1$")
    elif 68<vanus<=100:
        print("Sinu pilet maksab 1$")
    else:
        print("Pilet maksab 2$")
except ValueError:
    print("Sisestage number")