console.log(cennikMeblowy);            
            

                const POWIERZCHNIA_ARKUSZA = 5.79;
                const CENA_OKUCIA = 45.00;
                const STAWKA_GODZINOWA = 100.00;
                const MARZA_PROCENTOWA = 30;

                const selectPlyta = document.getElementById('rodzaj_plyty');
                const inputMetraz = document.getElementById('metraz');
                const inputOkucia = document.getElementById('okucia');
                const inputGodziny = document.getElementById('godziny');
                
                const spanCena = document.getElementById('cena_koncowa');
                const divDetale = document.getElementById('podglad_detali');

                function przeliczNaZywo() {
                    const metraz = parseFloat(inputMetraz.value) || 0;
                    const okucia = parseInt(inputOkucia.value) || 0;
                    const godziny = parseFloat(inputGodziny.value) || 0;

                    const wybranyKlucz = selectPlyta.value;
                    const cenaArkusza = cennikMeblowy[wybranyKlucz].cena_arkusza;

                    const potrzebneArkusze = Math.ceil(metraz / POWIERZCHNIA_ARKUSZA);
                    const kosztPlyt = potrzebneArkusze * cenaArkusza;
                    const kosztOkuc = okucia * CENA_OKUCIA;
                    const kosztRobocizny = godziny * STAWKA_GODZINOWA;

                    const kosztWytworzenia = kosztPlyt + kosztOkuc + kosztRobocizny;
                    const cenaZMarza = kosztWytworzenia * (1 + MARZA_PROCENTOWA / 100);

                    spanCena.innerText = cenaZMarza.toFixed(2);
                    
                    divDetale.innerHTML = `
                        Materiał: ` + cennikMeblowy[wybranyKlucz].nazwa + `<br>
                        Arkusze: ` + potrzebneArkusze + ` szt. (` + kosztPlyt + ` zł)<br>
                        Koszt okuć: ` + kosztOkuc + ` zł<br>
                        Robocizna: ` + kosztRobocizny + ` zł
                    `;
                }

                selectPlyta.addEventListener('change', przeliczNaZywo);
                inputMetraz.addEventListener('input', przeliczNaZywo);
                inputOkucia.addEventListener('input', przeliczNaZywo);
                inputGodziny.addEventListener('input', przeliczNaZywo);
            