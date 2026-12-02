from random import *
ostud=["piim" , "sai" , "leib" , "juust" , "vorst"]
hinnad=[]
for i in range(len(ostud)):
    hind=round(uniform(0.5, 3), 2)
    hinnad.append(hind)
print("Tere tulemast poodi!")
print("Meil on järgmised tooted:", ostud)
print("Hinnad on järgmised:", hinnad)
for i in range(len(ostud)):
    print(f"{ostud[i]} - {hinnad[i]}$")
arve=[]    
for ost in ostud:
    vastus=input(f"Kas soovite osta {ost}? (jah/ei): ")
    if vastus.lower()=="jah":
        while True:
            kogus=input(f"Kui palju {ost} soovite osta")
            if kogus.isdigit():
                kogus=int(kogus)
                hind=hinnad[ostud.index(ost)]
                summa=kogus*hind
                arve.append((ost, kogus , hind , summa))
                break
        else:
            print("Sisestatud kogus ei ole korrektne.")
    elif vastus.lower()=="ei":
        continue
    else:
        print("Palun vastake 'jah' või 'ei'.")

print("\nTšekk:")
kokku=0
for toode, kogus, hind, summa in arve:
    print(f"{toode}: {kogus} x {hind} $ = {summa} $")
    kokku+=summa
print("-------------------")
print(f"Kokku: {kokku} $")
