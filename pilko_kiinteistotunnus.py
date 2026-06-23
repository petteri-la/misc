'''
Pilkkoo kiinteistötunnuksen väliviijojen kohdalta ja tallentaa uuden csv:n
'''
tiedosto = 'maara_alat_260107.csv'

# tiedosto tulee olla samassa kansiossa koodin kanssa
uri = 'C:/Users/iLavinPet/OneDrive - Savon ICT-palvelut Oy/Tiedostot/qgis_tyokansio/python/tiedostot/'

k_tunnukset = []

with open(uri+tiedosto) as file:
    for rivi in file:
        uusi_rivi = rivi.split(';')
        k_tunnukset.append(uusi_rivi[0].replace('-',';'))
        
uusi_tiedosto = tiedosto.replace('.csv', '_muokattu.csv')

with open(uri+uusi_tiedosto, 'w') as file:
    for tunnus in k_tunnukset:
        file.write(tunnus + '\n')