'''
Skripti, jolla tutkitaan onko samalla numerolla olevia osoitteita kirjaimella ja ilman kirjainta
'''

def lue_tiedosto(polku)-> dict:

    osoitteet_kaduittain = {}
    i = 0
    with open(polku, encoding='utf-8-sig') as file:
        for rivi in file:
            rivi = rivi.replace('\n', '')
            pilkottu_rivi = rivi.split(';')
            nimi = pilkottu_rivi[0]
            
            # hypätään otsikkorivin yli
            if nimi == 'Kadun_nimi':
                continue
                
            # lisätään kadun nimi sanakirjaan avaimeksi, jos sitä ei ennestään ole sanakirjassa.
            if nimi not in osoitteet_kaduittain:
                osoitteet_kaduittain[nimi] = []
            
            osoitenumero = pilkottu_rivi[1]
            osoitteet_kaduittain[nimi].append(numerot_kirjaimet(osoitenumero))
            

    
    return osoitteet_kaduittain
        
def numerot_kirjaimet(osoite_numero) -> tuple:
    ''' Palauttaa osoitenumeron tuplena. Jos pelkkä numero, niin tuplen toinen alkio on -,
    muuten alkio on numeron perässä oleva kirjain'''
    
    if osoite_numero.isnumeric():
        palauta = (osoite_numero, '-')
    else:
        palauta = (osoite_numero[:-1], osoite_numero[-1])
    
    return palauta

def vertaa_numerot(numero_lista):
    
    # muutetaan numerolista toiseen muotoon, avaimena on numero
    # ja arvoina kirjaimet ja tyhjän merkkinä oleva -
    numero_kirjasto = {}
    loydetyt = []
    
    for numero in numero_lista:
        if numero[0] not in numero_kirjasto:
            numero_kirjasto[numero[0]] = [numero[1]]
        else:
            numero_kirjasto[numero[0]].append(numero[1])
    
    # lisätään listalle arvot, joilla on sekä kirjaimia että numeroita tai sama numero useamman kerran
    # muutetaan takaisin listaksi tupleja
    suodatetut_numerot = {}
    for avain, arvo in numero_kirjasto.items():
        if len(arvo) == 2 and ('x' in arvo or 'z' in arvo or 'w' in arvo):
            continue
        if len(arvo) > 1 and '-' in arvo:
            for i in arvo:
                loydetyt.append((avain, i))
            
    return loydetyt
    
suodatetut_osoitteet = {}

def kirjoita_csv(polku, suodatetut_osoitteet):
    
    with open(polku + 'osoitteet_suodatettu.csv', 'w') as tiedosto:
        for avain, arvo in suodatetut_osoitteet.items():
            # avain = kadun nimi
            for i in arvo:
                # i = osoitenumero ja kirjain tuplena
                if i[1] == '-':
                    numero = i[0]
                else:
                    numero = i[0] + i[1]
                rivi = f'{avain};{numero}'
                tiedosto.write(rivi + '\n')
                
    
    
    
polku = 'C:/Users/iLavinPet/OneDrive - Savon ICT-palvelut Oy/Tiedostot/qgis_tyokansio/python/'
osoitteet = lue_tiedosto(polku + 'osoitteet.csv')
for avain, arvo in osoitteet.items():
    loydetyt = vertaa_numerot(arvo)
    if len(loydetyt) > 0:
        suodatetut_osoitteet[avain] = loydetyt

kirjoita_csv(polku, suodatetut_osoitteet)

#kirjasto = {'Ahmontie': [('5', '-'), ('5', '-'), ('18', '-'), ('30', 'z'), ('7', '-'), ('30', '-'), ('17', '-'), ('37', '-'), ('18', 'b'), ('18', 'a'), ('20', '-'), ('19', '-'), ('16', '-'), ('15', '-'), ('14', '-'), ('13', '-'), ('12', '-'), ('11', '-'), ('10', '-'), ('9', '-'), ('8', '-'), ('6', '-'), ('4', '-'), ('3', '-'), ('2', '-'), ('1', '-')]}
#vertaa_numerot(kirjasto['Ahmontie'])
#('18', '-')