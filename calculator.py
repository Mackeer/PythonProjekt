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

    
  



