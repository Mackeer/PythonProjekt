class Formatka:
    def __init__(
        self, 
        nazwa,
        dlugosc, 
        szerokosc,
        material,
        grubosc,
        obrzeza,
        # uslojenie
        ilosc=1,
    ):
        self.nazwa = nazwa
        self.dlugosc = dlugosc 
        self.szerokosc = szerokosc
        self.material = material
        self.grubosc = grubosc
        self.obrzeza = {
            "Front": None,
            "Tył": None,
            "Prawa": None,
            "Lewa": None,
        }
        self.obrzeza = obrzeza
        # self.uslojenie = uslojenie
        self.ilosc = ilosc
        

class SzafkaDolna:
    def __init__(
        self,
        szerokosc,
        glebokosc,
        wysokosc,
        wysokosc_nozek,
        liczba_frontow,
        material_korpusu,
        obrzeza_korpusu,
        obrzeza_frontu,
        material_frontu,
        material_plecow,
        grubosc_korpusu,
        grubosc_frontu,
        grubosc_plecow
    ):
        self.szerokosc = szerokosc
        self.glebokosc = glebokosc
        self.wysokosc = wysokosc
        self.wysokosc_nozek = wysokosc_nozek

        self.liczba_frontow = liczba_frontow

        self.material_korpusu = material_korpusu
        self.obrzeza_korpusu = obrzeza_korpusu
        self.material_frontu = material_frontu
        self.obrzeza_frontu = obrzeza_frontu
        self.material_plecow = material_plecow
        self.grubosc_korpusu = grubosc_korpusu
        self.grubosc_frontu = grubosc_frontu
        self.grubosc_plecow = grubosc_plecow

    def stworz_formatki_korpusu(self):
        # Tworzymy elementy szafki dolnej
        glebokosc_szafki = self.glebokosc - self.grubosc_frontu - self.grubosc_plecow
        formatki = [
        Formatka("bok_prawy", self.wysokosc, glebokosc_szafki, material=self.material_korpusu, grubosc=self.grubosc_korpusu, obrzeza=self.obrzeza_korpusu, ilosc=1),
        Formatka("bok_lewy", self.wysokosc, glebokosc_szafki, material=self.material_korpusu, grubosc=self.grubosc_korpusu, obrzeza=self.obrzeza_korpusu, ilosc=1),
        Formatka("półka", self.szerokosc - 2 * self.grubosc_korpusu, glebokosc_szafki, material=self.material_korpusu, grubosc=self.grubosc_korpusu, obrzeza=self.obrzeza_korpusu, ilosc=1),
        Formatka("dolny_wieniec", self.szerokosc - 2 * self.grubosc_korpusu, glebokosc_szafki, material=self.material_korpusu, grubosc=self.grubosc_korpusu, obrzeza=self.obrzeza_korpusu, ilosc=1),
        Formatka("górny_trawers", self.szerokosc - 2 * self.grubosc_korpusu, 100, material=self.material_korpusu, grubosc=self.grubosc_korpusu, obrzeza=self.obrzeza_korpusu, ilosc=2)
        ]

        return formatki
    
    def stworz_formatki_frontow(self):
        szczelina = 3  # szczelina między frontami w mm
        if self.liczba_frontow == 1:
            szerokosc_frontu = self.szerokosc - szczelina
            # tu jeszcze szczelina w poziomie jest potrzebna
            formatki = [
                Formatka("front", self.wysokosc, szerokosc_frontu, material=self.material_frontu, grubosc=self.grubosc_frontu, obrzeza=self.obrzeza_frontu, ilosc=1)
            ]
        elif self.liczba_frontow == 2:
            szerokosc_frontu = (self.szerokosc - 2 * szczelina) / 2
            formatki = [
                Formatka("front_lewy", self.wysokosc, szerokosc_frontu, material=self.material_frontu, grubosc=self.grubosc_frontu, obrzeza=self.obrzeza_frontu, ilosc=1),
                Formatka("front_prawy", self.wysokosc, szerokosc_frontu, material=self.material_frontu, grubosc=self.grubosc_frontu, obrzeza=self.obrzeza_frontu, ilosc=1)
            ]

        return formatki
    
    def stworz_formatki_plecow(self):
        luz_hdf = 4  # luz na hdf po 2mm na stronę 
        if self.grubosc_plecow == 3:
            formatki = [
                Formatka("plecy", self.wysokosc - luz_hdf, self.szerokosc - luz_hdf, material=self.material_plecow, grubosc=self.grubosc_plecow, obrzeza=None, ilosc=1),
            ]
        elif self.grubosc_plecow == 18:
            formatki = [
                Formatka("plecy", self.wysokosc - luz_hdf, self.szerokosc - luz_hdf, material=self.material_plecow, grubosc=self.grubosc_plecow, obrzeza=self.obrzeza_plecow, ilosc=1),
            ]
        return formatki
    
    def stworz_formatki(self):
        formatki = []

        formatki.extend(self.stworz_formatki_korpusu())
        formatki.extend(self.stworz_formatki_frontow())
        formatki.extend(self.stworz_formatki_plecow())

        return formatki