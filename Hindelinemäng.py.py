#5. Kaardimäng „21“ 🃏
#Lihtsustatud Blackjack: mängija ja arvuti võtavad kaarte. Kelle summa on 21-le lähemal, aga mitte üle, võidab.
#Nõuded
#Kaardipakk on loend, mis segatakse (random.shuffle()).
#Kaart võetakse pakist pop() abil, nii et sama kaart ei tule kaks korda.
#Mängija ja arvuti kaardid on eraldi loendites ja kuvatakse ekraanil.
#Arvuti võtab kaarte, kuni tema summa on vähemalt 17.
#Lisavõimalused
#Äss on väärt 1 või 11.
#Mitu vooru järjest koos punktiseisuga.
import random
from random import*
while True:
    try:
        i = random
        random(1, 11) 
        11 == 1
        if random == 11:
            
        if i == 21:
            print("Sa võitsid")
        if i > 21:
            print("Sa kaotasid")
        else:
            input(print("Kas soovid veel", "jah/ei"))
            if i input = jah:
                break
            elif:
    except ValueError:
        print("Mäng jooksis kokku")
random import kaardid
kaardid = [2,3,4,5,6,7,8,9,10,10,10,11] * 4
import random
pop()



import random

kaardid = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 11] * 4
random.shuffle(kaardid)

mangija_kaardid = []
arvuti_kaardid = []

for i in range(2):
    mangija_kaardid.append(kaardid.pop())
    arvuti_kaardid.append(kaardid.pop())
while True:
    mangija_summa = sum(mangija_kaardid)

    print("Sinu kaardid:", mangija_kaardid)
    print("Sinu summa:", mangija_summa)

    if mangija_summa >= 21:
        break

    vastus = input("Kas soovid veel kaarti? jah/ei: ")

    if vastus == "jah":
        mangija_kaardid.append(kaardid.pop())
    elif vastus == "ei":
        break
    else:
        print("Sisesta jah või ei")

while sum(arvuti_kaardid) < 17:
    arvuti_kaardid.append(kaardid.pop())
mangija_summa = sum(mangija_kaardid)
arvuti_summa = sum(arvuti_kaardid)

print("\nSinu kaardid:", mangija_kaardid)
print("Sinu summa:", mangija_summa)

print("Arvuti kaardid:", arvuti_kaardid)
print("Arvuti summa:", arvuti_summa)

if mangija_summa > 21:
    print("Arvuti võitis")
elif arvuti_summa > 21:
    print("Sina võitsid")
elif mangija_summa > arvuti_summa:
    print("Sina võitsid")
elif arvuti_summa > mangija_summa:
    print("Arvuti võitis")
else:
    print("Viik!")