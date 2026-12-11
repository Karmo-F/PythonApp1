# Ülesanne 7: Soodushinnad
#
#   Poes on soodusmüük: iga toode on 3 eurot odavam, aga ükski hind ei lähe alla
#   0. Kirjuta funktsioon `discounted`, millel on üks parameeter `prices`.
#   Funktsioon teeb uue listi, kus on iga toote uus hind, samas järjekorras. Kui
#   hind läheks alla 0, pane 0. Uus list on sama pikk kui `prices`. Siis
#   tagastab ta uue listi. Testid kutsuvad funktsiooni ise välja, aga
#   proovimiseks võid seda ka ise teha. Näiteks `discounted([10, 2])` peab andma
#   `[7, 0]`.
#
#   prices              hinnad eurodes (arvude list)
#   discounted(prices)  funktsioon, mille sa kirjutad, tagastab uued hinnad (väljund)
#
# Kontrolli: python test.py 7
