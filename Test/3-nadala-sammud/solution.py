# Ülesanne 3: Nädala sammud
#
#   Telefon loeb iga päev su samme. Kõigepealt küsi, mitu päeva on, ja siis iga
#   päeva sammud eraldi. Liida tsükliga kõik sammud kokku ja prindi summa. Kui
#   päevi pole, prindi 0.
#
#   sisend 1  iga päeva sammud (kõigepealt mitu arvu tuleb, siis iga arv eraldi real)
#   väljund   prindi kõik sammud kokku
#
# Kontrolli: python test.py 3

try:
    päevad=float(input("Sisesta päevade arv"))
    if päevad <0:
        print("Liigute liiga vähe " )
    elif 

except ValueError:
    print("Sisestage kehtiv arv")