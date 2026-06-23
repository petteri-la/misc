def tallenna():
# Kysytään käyttäjältä, mihin tallennetaan
    uri = QFileDialog.getOpenFileName(None, 'Valitse Geopackage tallennusta varten', 'c:\\', '(*gpkg)')[0]
    
    # Käytetään osoitekorjausprojektissa vakia goepackagea
    #uri = 'C:/Users/iLavinPet/OneDrive - Savon ICT-palvelut Oy/Tiedostot/qgis_tyokansio/250818_osoite_projekti_tutkimuksia/tiepituudet/osoite_etaisyydet_teittain.gpkg'
    
    
    params = {'LAYERS': [taso],
        'OUTPUT': uri,
        'OVERWRITE': False,
        'SAVE_STYLES': False,
        'SAVE_METADATA': False,
        'SELECTED_FEATURES_ONLY': False}
    processing.run('native:package', params)
    
taso = iface.activeLayer()
kentat = taso.fields()
poistettavat_indeksit = []
# luetaan kenttien nimet ja indeksit
kentta_nimet = taso.dataProvider().fieldNameMap()

# lisätään listaan kentän indeksi, jos se ei ole measure tai osoite_numero
for nimi, indeksi in kentta_nimet.items():
    if nimi != 'measure' and nimi != 'osoite_numero':
        poistettavat_indeksit.append(indeksi)

# poistetaan turhat sarakkeet
taso.dataProvider().deleteAttributes(poistettavat_indeksit)
taso.updateFields()
    
#taso.startEditing()
#taso.commitChanges()