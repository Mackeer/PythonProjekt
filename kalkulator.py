# Funkcja do obliczania liczby zawiasów potrzebnych do drzwi
def policz_zawiasy(szerokosc_drzwi, wysokosc_drzwi):
    if wysokosc_drzwi > 2100:
        liczba_zawiasow = 5
    elif wysokosc_drzwi > 1500:   
        liczba_zawiasow = 4
    elif wysokosc_drzwi > 750:    
        liczba_zawiasow = 3
    else:
        liczba_zawiasow = 2

    # Jeśli drzwi są szersze niż wyższe, dodajemy dodatkowy zawias
    if szerokosc_drzwi > wysokosc_drzwi:
        liczba_zawiasow += 1
    
    return liczba_zawiasow

# Funkcja do obliczania powierzchni frontów w m²
def front_m2(szerokosc_szafki, wysokosc_szafki, ilosc_frontow):
    return (szerokosc_szafki * wysokosc_szafki * ilosc_frontow) / 1000000  # w m²

    
# from models import Formatka
# from models import SzafkaDolna

def oblicz_dlugosc_obrzezy(formatki):
    suma = {}

    for formatka in formatki:
        dlugosc_obrzezy_formatki = 0

        if formatka.obrzeza["Front"]:
            dlugosc_obrzezy_formatki += formatka.szerokosc

        if formatka.obrzeza["Tyl"]:
            dlugosc_obrzezy_formatki += formatka.szerokosc

        if formatka.obrzeza["Prawa"]:
            dlugosc_obrzezy_formatki += formatka.dlugosc

        if formatka.obrzeza["Lewa"]:
            dlugosc_obrzezy_formatki += formatka.dlugosc

        if formatka.material not in suma:
            suma[formatka.material] = 0    

        suma[formatka.material] += dlugosc_obrzezy_formatki / 1000 * formatka.ilosc 

    return suma



def oblicz_powierzchnie_materialow(formatki):
    powierzchnie = {}

    for formatka in formatki:
        pole_m2 = (
            formatka.dlugosc / 1000
            * formatka.szerokosc / 1000
            * formatka.ilosc
        )

        if formatka.material not in powierzchnie:
            powierzchnie[formatka.material] = 0

        powierzchnie[formatka.material] += pole_m2

    return powierzchnie
