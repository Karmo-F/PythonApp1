#Programm küsib täisarvu. Kui sisestus ei ole täisarv, küsib programm uuesti.
#Siis loeb programm, mitu numbrit arvus on, ja arvutab numbrite summa.
print("*** Arvu numbrid ***")
#'' olid "" asemel
#print oli üleliigne
while True:
    try:
        arv = int(input("Sisesta täisarv => "))
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == "0":
#üks = märk oli puudu
    print("Nulliga pole mõttet midagi teha")
else:
    b = arv 
    while b > 0:
        kogus = 0
        summa = 0
#oli üleliigne =
        number = b % 10
        summa = number
#oli üleliigne +
        kogus += 1
        b = b // 10 
        print("Arvus on", kogus , "numbrit")
#oli "," puudu kogus taga
        print("Numbrite summa:", summa ,)
#oli "," puudu summa taga

#Õige programmi tulemus
#*** Arvu numbrid ***

#Sisesta täisarv => tere
#See ei ole täisarv
#Sisesta täisarv => 4.5
#See ei ole täisarv
#Sisesta täisarv => 2026
#Arvus on 4 numbrit
#Numbrite summa: 10
