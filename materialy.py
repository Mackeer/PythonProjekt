import json

with open("data/cennik.json", encoding="utf-8") as plik:
    cennik = json.load(plik)


def sprawdz_uslojenie(material):
    return cennik[material]["jest_uslojenie"]


