# Ülesanne 11: Järeltulijad
#
#   Sugupuu on sõnastik `family`, kus iga inimese nime juures on tema laste
#   nimed, näiteks `{"Mari": ["Jaan"], "Jaan": []}`. Igal inimesel on sõnastikus
#   oma rida, ka siis, kui tal lapsi pole. Lastel võivad olla omakorda lapsed,
#   ükskõik mitu põlve. Kirjuta funktsioon `descendants`, millel on kaks
#   parameetrit: `family` ja `name`. Funktsioon tagastab, mitu järeltulijat
#   inimesel `name` on: lapsed, lapselapsed, lapselapselapsed ja nii edasi.
#   Vihje: iga lapse järeltulijad saad, kui kutsud `descendants` selle lapse
#   nimega välja. Sõnastikku ennast ära muuda. Testid kutsuvad funktsiooni ise
#   välja, aga proovimiseks võid seda ka ise teha.
#
#   family                     sugupuu: nimi → laste nimed (sõnastik: nimi → nimede list)
#   name                       inimese nimi (string)
#   descendants(family, name)  funktsioon, mille sa kirjutad, tagastab järeltulijate arvu (väljund)
#
# Kontrolli: python test.py 11
