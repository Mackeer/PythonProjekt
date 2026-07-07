// Wyświetlenie cennika w konsoli przeglądarki.
// Pomocne podczas sprawdzania, czy dane z Pythona zostały poprawnie przekazane.
console.log(cennikMeblowy);


// ==================================================
// STAŁE PROGRAMU
// ==================================================

// Powierzchnia jednego arkusza płyty (m²)
const POWIERZCHNIA_ARKUSZA = 5.79;

// Domyślna cena jednego kompletu okuć
const CENA_OKUCIA = 45.00;

// Stawka robocizny za godzinę
const STAWKA_GODZINOWA = 100.00;

// Marża doliczana do kosztów wykonania
const MARZA_PROCENTOWA = 30;


// ==================================================
// POBRANIE ELEMENTÓW Z HTML
// ==================================================

// Pobieramy pola formularza po ich identyfikatorach (id)
const selectPlyta = document.getElementById('rodzaj_plyty');
const inputMetraz = document.getElementById('metraz');
const inputOkucia = document.getElementById('okucia');
const inputGodziny = document.getElementById('godziny');

// Pobieramy miejsca, w których będziemy wyświetlać wyniki
const spanCena = document.getElementById('cena_koncowa');
const divDetale = document.getElementById('podglad_detali');


// ==================================================
// GŁÓWNA FUNKCJA KALKULATORA
// ==================================================

function przeliczNaZywo() {

    // Odczyt danych wpisanych przez użytkownika.
    // "|| 0" zabezpiecza przed pustymi polami.
    const metraz = parseFloat(inputMetraz.value) || 0;
    const okucia = parseInt(inputOkucia.value) || 0;
    const godziny = parseFloat(inputGodziny.value) || 0;

    // Odczyt wybranego materiału
    const wybranyKlucz = selectPlyta.value;

    // Pobranie ceny arkusza z cennika przekazanego z Pythona
    const cenaArkusza = cennikMeblowy[wybranyKlucz].cena_arkusza;

    // Obliczenie liczby potrzebnych arkuszy
    // Math.ceil() zawsze zaokrągla w górę
    const potrzebneArkusze = Math.ceil(metraz / POWIERZCHNIA_ARKUSZA);

    // Wyliczenie kosztów poszczególnych elementów
    const kosztPlyt = potrzebneArkusze * cenaArkusza;
    const kosztOkuc = okucia * CENA_OKUCIA;
    const kosztRobocizny = godziny * STAWKA_GODZINOWA;

    // Koszt wykonania mebla
    const kosztWytworzenia = kosztPlyt + kosztOkuc + kosztRobocizny;

    // Dodanie marży
    const cenaZMarza = kosztWytworzenia * (1 + MARZA_PROCENTOWA / 100);

    // Wyświetlenie końcowej ceny
    spanCena.innerText = cenaZMarza.toFixed(2);

    // Wyświetlenie szczegółów kalkulacji
    divDetale.innerHTML = `
        Materiał: ${cennikMeblowy[wybranyKlucz].nazwa}<br>
        Arkusze: ${potrzebneArkusze} szt. (${kosztPlyt} zł)<br>
        Koszt okuć: ${kosztOkuc} zł<br>
        Robocizna: ${kosztRobocizny} zł
    `;
}


// ==================================================
// OBSŁUGA ZDARZEŃ
// ==================================================

// Każda zmiana danych powoduje ponowne przeliczenie ceny.
selectPlyta.addEventListener('change', przeliczNaZywo);
inputMetraz.addEventListener('input', przeliczNaZywo);
inputOkucia.addEventListener('input', przeliczNaZywo);
inputGodziny.addEventListener('input', przeliczNaZywo);


// Pierwsze obliczenie wykonywane po załadowaniu strony.
przeliczNaZywo();