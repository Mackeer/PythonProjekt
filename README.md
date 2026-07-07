# PythonProjekt

Program do wyceny mebli na wymiar.

## Cel projektu

Nauczyć się:
- Python
- FastAPI
- JavaScript
- HTML
- CSS
- Git
- GitHub


---

////////////////////////////////////////////////////////////////////

## Aktualny stan projektu

✅ FastAPI działa

✅ Odczyt cen z prices.json

✅ Kalkulator liczy cenę

✅ Lista materiałów generowana z Jinja2

⬜ Obrzeża

⬜ Zawiasy

⬜ Prowadnice

⬜ PDF z wyceną

⬜ Panel administratora

---





////////////////////////////////////////////////////////////////////






////////////////////////////////////////////////////////////////////

## Plan rozwoju

### Etap 1
- [x] uruchomienie FastAPI
- [x] podział projektu
- [x] GitHub

### Etap 2
- [ ] model szafki
- [ ] obrzeża
- [ ] okucia

### Etap 3
- [ ] zapis klientów
- [ ] zapis wycen
- [ ] eksport PDF

---



////////////////////////////////////////////////////////////////////

## Pomysły

- automatyczne pobieranie cen z Sassc
- import z Excel
- wizualizacja szafki
- AI rozpoznające projekt z obrazka
- pomysł na inny program - użytkownik podaje wymiary a program rozpisuje mu szafkę z rysunkiem technicznym do złożenia




////////////////////////////////////////////////////////////////////

## Czego się nauczyłem

### 2026-07-05

- Jinja2 może generować HTML z danych JSON.
- JavaScript otrzymuje dane z Pythona przez `tojson`.
- `addEventListener()` uruchamia funkcję po zmianie danych.
- Funkcje powinny wykonywać jedną odpowiedzialność.


/////////////////////////////////////////////////////////////////////

## Plan działania programu

### 2026-07-05

Szafka dolna z drzwiami

    1. Wymiary
    - szerokość 
    - głębokość 
    - wysokość korpusu
    - wysokość nóżek

    2. Korpus
    - materiał
    - grubość
    - kolor
    - kierunek usłojenia
    - kolor obrzeża PVC 

    3. Front
    - sposób otwierania: uchwyt, Tip-ON, listwa korytkowa, frezowany pochywt w frontach lakierowanych 
    - ilość frontów [wybór użytkownika do szerokości 700mm, powyżej muszą być 2]
    - materiał
    - grubość
    - kolor
    - kierunek usłojenia

    4. Plecy
    - HDF 3 mm
    - kolor
    - materiał (w przyszłości np. płyta 18 mm)

    5. Wyposażenie
    - liczba półek
    - rodzaj zawiasów
    - uchwyty lub Tip-ON

    6. Informacje dodatkowe
    - blat liczony osobno
    - cokół liczony osobno


/////////////////////////////////////////////////////////////////////////////////

## Ograniczenia

### 2026-07-05
    - jeśli szafka jest szersza zalecana jest przegroda na środku żeby półki się nie wyginały
    - Szerokość: 150–1200 mm
    - Głębokość: minimum 100 mm
    - Do szerokości 700 mm 1 lub 2 fronty
    - Powyżej 700 mm: tylko 2 fronty


/////////////////////////////////////////////////////////////////////////////////

## Reguły biznesowe

### Płyta meblowa 
- ma wymiar 2800x2070 ale po formatowaniu krawędzi jej maksymalny wymiar to 2770x2040 jeśli ma wzór to jest on zawsze wzdłóż dłuższego boku

### Szafka dolna

- jeśli szafka jest szersza niż 700 -> są 2 fronty, jest możliwość wyboru
- jeśli szafka jest szersza niż 900 -> zalecana jest przegroda na środku żeby półki się nie wyginały

### Okucia

Liczba zawiasów:
- front do 750 mm → 2 zawiasy
- front 751–1500 mm → 3 zawiasy
- front powyżej 1501-2100 mm → 4 zawiasy
- front powyżej 2101 mm → 5 zawiasy

Typ zawiasów
- jeśli jest uchwyt -> zawiasy Blum 110 stopni z hamulcem
- jeśli Tip-on -> zawiasy Tip-ON, jeśli są podwójne drzwi trzeba dodać zawiasy ze sprężyną żeby powietrze przy otwieraniu nie otwierało tych obok
- możliwość wyboru zawiasów o szerszym kącie otwarcia 155 stopni


/////////////////////////////////////////////////////////////////////////////////

## Wartości domyślne

Szafka dolna
- blat liczony osobno
- cokół liczony osobno
- jeśli jest uchwyt korzytkowy licz osobno
- plecy domyślnie HDF 3 mm
- korpus domyślnie 18 mm
- front domyślnie 18 mm

- płyta meblowa ma wymiar 2800x2070 ale po formatowaniu krawędzi jej maksymalny wymiar to 2770x2040


## Elementy powstające z szafki

    Korpus

    - bok lewy
    - bok prawy
    - dno
    - wieniec górny
    - półki
    - plecy
    - przegroda jeśli jest

    Front

    - front 1
    - front 2

    Okucia

    - zawiasy
    - prowadniki
    - uchwyty / Tip-On
    - nóżki cokołowe

    Obrzeża

    - policzyć automatycznie