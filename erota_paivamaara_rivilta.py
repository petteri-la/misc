from datetime import datetime

polku = 'C:/Users/iLavinPet/OneDrive - Savon ICT-palvelut Oy/Tiedostot/qgis_tyokansio/python/testi.csv'
format = '%d.%m.%Y'
with open(polku) as tiedosto:
    for rivi in tiedosto:
        ind = 0
        i = 0
        while True:
            ind2 = rivi.find(" ", ind)
            if ind2 == -1:
                break
            mjono = rivi[ind:ind2]
            print(mjono)
            
            ind = ind2 + 1
            