from kalkulator import oblicz_powierzchnie_materialow
from kalkulator import oblicz_dlugosc_obrzezy

# # Moduł do odczytu plików JSON
# import json

# # Import klas potrzebnych do stworzenia aplikacji webowej
# from fastapi import FastAPI, Request

# # Silnik szablonów HTML (Jinja2)
# from fastapi.templating import Jinja2Templates

# # Obsługa plików statycznych (CSS, JavaScript, obrazy)
# from fastapi.staticfiles import StaticFiles


# # Tworzymy główną aplikację FastAPI
# app = FastAPI()


# # Udostępniamy katalog "static" pod adresem /static
# # Dzięki temu przeglądarka może pobierać style.css i script.js
# app.mount("/static", StaticFiles(directory="static"), name="static")


# # Informujemy Jinja2, że szablony HTML znajdują się w katalogu templates
# templates = Jinja2Templates(directory="templates")


# # Strona główna aplikacji
# @app.get("/")
# def home(request: Request):

#     # Odczyt cennika z pliku JSON
#     # Dzięki temu zmiana cen nie wymaga edycji kodu Pythona
#     with open("data/prices.json", encoding="utf-8") as f:
#         cennik = json.load(f)

#     # Renderowanie strony index.html
#     # Do szablonu przekazujemy:
#     # - request (wymagany przez Jinja2/FastAPI)dsf
#     # - cennik (wykorzystywany do wygenerowania listy materiałów)
#     return templates.TemplateResponse(
#         request=request,
#         name="index.html",
#         context={
#             "request": request,
#             "cennik": cennik
#         }
#     )

# testowanie klasy SzafkaDolna
from models import SzafkaDolna

szafka = SzafkaDolna(
    szerokosc=500,
    glebokosc=560,
    wysokosc=720,
    wysokosc_nozek=100,
    liczba_frontow=2,
    material_korpusu="Kronospan 8685 BS",
    obrzeza_korpusu={"Front": "ABS 1mm"},
    material_frontu="egger_halifax",
    obrzeza_frontu={"Front": "ABS 1mm", "Tyl": "ABS 1mm", "Prawa": "ABS 1mm", "Lewa": "ABS 1mm"},
    material_plecow="hdf",
    grubosc_korpusu=18,
    grubosc_frontu=18,
    grubosc_plecow=3,
    czy_zmiana_usłojenia_korpusu=False,
    czy_zmiana_usłojenia_frontu=False,
    czy_zmiana_usłojenia_plecow=False
)

formatki = szafka.stworz_formatki()

for f in formatki:
    print(f.nazwa, f.dlugosc, "x", f.szerokosc, "ilosc:", f.ilosc, "material:", f.material, "grubosc:", f.grubosc, "obrzeza:", f.obrzeza, "uslojenie:", f.uslojenie)





# formatki = szafka.stworz_formatki()
# obrzeza_mm = oblicz_dlugosc_obrzezy(formatki)

# print(f"Łączna długość obrzeży: {obrzeza_mm / 1000:.2f} m")


obrzeza_metry = oblicz_dlugosc_obrzezy(formatki)

for material, dlugosc_m in obrzeza_metry.items():
    print(f"PVC dla {material}: {dlugosc_m:.2f} m")




powierzchnie = oblicz_powierzchnie_materialow(formatki)

for material, pole_m2 in powierzchnie.items():
    print(f"{material}: {pole_m2:.2f} m²")