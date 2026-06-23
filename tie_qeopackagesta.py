import processing
from PyQt5.QtWidgets import QFileDialog, QInputDialog
'''
Pyytää käyttäjää valitsemaan geopackagen käyttäjän haluamasta sijainnista 
ja kysyy käyttäjältä tien nimen. Lisää tieviivat, jos ne löytyvät geopackagesta.
'''

def yhdista_viivat(taso, tie_nimi):
    '''Yhdistää annetun tason viivat yhdeksi'''
    
    # Luetaan annetun tason geometriat ja yhdistetään ne
    geom = None
    for piirre in taso.getFeatures():
        if geom == None:
            geom = piirre.geometry()
        else:
            geom = geom.combine(piirre.geometry())
    
    # Luodaan uusi taso ja sille atribuutit
    uusi_taso = QgsVectorLayer("LineStringZ?crs=epsg:3067", tie_nimi, "memory")
    pr = uusi_taso.dataProvider()
    pr.addAttributes([QgsField('nimi_suomi', QVariant.String)])
    uusi_taso.updateFields()
    
    # Lisätään yhdistetty viiva uudelle tasolle geometriaksi ja annetaan parametrin arvoksi tien nimi
    f = QgsFeature()
    f.setGeometry(geom)
    f.setAttributes([tie_nimi])
    pr.addFeature(f)
    uusi_taso.updateExtents()
    
    return uusi_taso
    
def tallenna_taso(taso, nimi):
    '''
    Tallennetaan annettu taso käyttäjältä kysyttyyn Geopackageen.
    Lisätään taso kartalle ja muutetaan väri ja viivan leveys
    '''
    # Kysytään käyttäjältä, mihin tallennetaan
    #uri = QFileDialog.getOpenFileName(None, 'Valitse Geopackage tallennusta varten', 'c:\\', '(*gpkg)')[0]
    
    # Käytetään osoitekorjausprojektissa vakia goepackagea
    uri = 'C:/Users/iLavinPet/OneDrive - Savon ICT-palvelut Oy/Tiedostot/qgis_tyokansio/250818_osoite_projekti_tutkimuksia/tiepituudet/osoite_etaisyydet_teittain.gpkg'
    
    
    params = {'LAYERS': [taso],
        'OUTPUT': uri,
        'OVERWRITE': False,
        'SAVE_STYLES': False,
        'SAVE_METADATA': False,
        'SELECTED_FEATURES_ONLY': False}
    processing.run('native:package', params)

    # Tuodaan taso projektiin geopackagesta
    tuotu_taso = iface.addVectorLayer((uri + '|layername=' + nimi), nimi, 'ogr')
    
    # muutetaan tieviivan leveys ja väri
    symbol = QgsLineSymbol.createSimple({'color': 'red', 'line_width': '1'})
    tuotu_taso.renderer().setSymbol(symbol)
    tuotu_taso.triggerRepaint()
    layer_tree = iface.layerTreeView()
    layer_tree.refreshLayerSymbology(tuotu_taso.id())
    
    # zoomataan tuotuun tasoon
    tuotu_taso.selectAll()
    canvas = iface.mapCanvas()
    canvas.zoomToSelected()
    tuotu_taso.removeSelection()
    
'''*******************************************************************************'''

# Kysytään käyttäjältä geopackage
#nimi = QFileDialog.getOpenFileName(None, 'Avaa Geopackage', 'c:\\', '(*gpkg)')[0]
nimi = 'C:/users/iLavinPet/OneDrive - Savon ICT-palvelut Oy/Tiedostot/qgis_tyokansio/250818_osoite_projekti_tutkimuksia/kunnan_tiet/tieliikenne_iisalmi.gpkg'

# Kysytään käyttäjältä tien nimi
tie, ok = QInputDialog.getText(None, 'Tien nimi', 'Anna lisättävän tien nimi: ')

query = f"SELECT nimi_suomi, geometry FROM input1 WHERE nimi_suomi = '{tie}'"

# kyselyparametrit
params = {
    'INPUT_DATASOURCES': [nimi],
    'INPUT_QUERY': query,
    'OUTPUT': f'memory:{tie}'
}

# haku processing työkalulla
result = processing.run('qgis:executesql', params)

# Tarkitetaan, onko haetulla tasolla piirteitä, jos ei ole, niin ilmoitetaan käyttäjälle
# muuten taso lisätään
if result['OUTPUT'].featureCount() < 1:
    iface.messageBar().pushMessage('Virhe', f'Geopackage ei sisällä {tie} nimistä tietä', level=Qgis.Warning)
else:
    uusi_taso = yhdista_viivat(result['OUTPUT'], tie)
    tallenna_taso(uusi_taso, tie)
    
    #QgsProject.instance().addMapLayer(uusi_taso)

 

