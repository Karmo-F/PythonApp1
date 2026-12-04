#hinded = [4, 5, 3, 5, 2, 4, 5]
#print("Hinnete arv:", len(hinded))
#print("Keskmine hinne:", round(sum(hinded) / len(hinded), 2))
#print("Parim hinne:", max(hinded))
#print("Halvim hinne:", min(hinded))
#print("Viite:", hinded.count(5))

#päevad = ["esmaspäev"," teisipäev","kolmapäev", "neljapäev","reede","lauppäev", "pühapäev" ]
#while True:
    #try:
        #number=int(input("Sisesta number 1-7:"))
        #if 1 <= number <= 7:
            #print(f"{number}. päev on {päevad[number-1]}")
            #break
       # else:
           # print("Palun sisesta number vahemikus 1-7.")
    #except ValueError:
       # print("Palun sisesta korrektne number.")

#arvud = []
#for i in range(5):
    #while True:
        #try:
            #arv=int(input(f"Sisesta {i+1}. arv: "))
           # arvud.append(arv)
            #break
       # except ValueError:
            #print("Palun sisesta korrektne number.")
#print("Sisestamise järejekorras:\n", arvud)
#print("Tagurpidi:\n ", arvud[::-1])
#print("Kasvavalt sorteerituna: \n", sorted(arvud))
#print("Kahanevalt sorteerituna:\n", sorted(arvud, reverse=True))
from random import *
#arvud=[]
#paaris_arvud=[]
#paaritud_arvud=[]
#for i in range(10):
    #arv=randint(1, 100)
    #arvud.append(arv)
    #if arv % 2==0:
        #paaris_arvud.append(arv)
    #else:
        #paaritud_arvud.append(arv)
#print(f"Paarisarvud: {paaris_arvud}, kogus:, {len(paaris_arvud)}")
#print("Paaritud arvud:", paaritud_arvud)
#print("Paaritud arvude arv:", len(paaritud_arvud))

#lause = input("Sisesta lause: ")
#sõnad = lause.split()
#print("Sõnade arv:", len(sõnad))
#print("Pikim sõna:", max(sõnad, key=len))
#print("Sõnad tähestiku järjekorras:", sorted(sõnad))

#kordused = []
#for arv in arvud:
    #if arv not in kordused:
        #kordused.append(arv)
#print("Kordused:", kordused)

kasutaja_numbrid=[]
for i in range(6):
    while True:
        try:
            arv=int(input(f"Sisesta {i+1}. number (1-49): "))
            if 1 <= arv <= 49 and arv not in kasutaja_numbrid:
                kasutaja_numbrid.append(arv)
                break
            else:
                print("Palun sisesta korrektne number, mis ei kordu.")
        except ValueError:
            print("Palun sisesta korrektne number.")
print("Kasutaja valis järgmised numbrid:", kasutaja_numbrid)
kokkuvõte=set(numbrid) & set(kasutaja_numbrid)
print("Kokku langesid järgmised numbrid kokku:", list(kokkuvõte))

