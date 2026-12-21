# DG4-13 — izolowany odbiór techniczny

Data 21.12.2026. Baza: `d479a4798e519f34a09fba07127866752c26458c`. Odbierany blob źródła: `685e70d3edf35c972a129a31fbe4c4a5295bf888` (identyczny z DK-01). Bez zmian TeX rozdziału, bez powtarzania audytów matematycznych.

## Wynik

- Izolowana kompilacja latexmk/pdflatex, z aktualną preambułą DG i drukowanym fallbackiem atlasref z AL: PASS. Numer 13 służy wyłącznie izolowanemu podglądowi.
- PDF: 10 stron A4, wszystkie przejrzane po renderowaniu PNG (tekst, wzory, marginesy, podział stron); bez obcięcia ani przepełnień. 10/10 stron z tekstem, brak nierozwiązanych znaczników. SHA-256 `f6d616571267b9a5c17449bbc86441e3f7e1648e550ea51574717b6b8e7edde8`.
- AUX: 18/18 etykiet jednoznacznych; lokalne odsyłacze: 15/15. 24/24 kwalifikowane odsyłacze jednoznaczne źródłowo (20 katalogowych, 4 do roboczego TD4-17, 24 różne cele). To nie jest produkcyjny resolver.
- 11/11 zależności przypiętych w manifeście: zgodność ścisła blobów. Preambuła DG, fallback AL, katalog i blok listingów przypięte w [recepcie](DG4-13-preview-receipt.json); blok listingów DG zgodny z kanonicznym. Nie wykonano globalnego sync_code_listings --check w pełnym checkout.
- Pierwsze próby techniczne wykazały niesprawną lokalną bazę ścieżek TeX i brak mapy fontu Euler (eufm10). Użyto jawnego lokalnego drzewa TEXMF bez zależności od uszkodzonych baz ls-R i uzupełniono lokalną kopię pdftex.map o euler.map z AMSFonts z tej samej instalacji TeX Live. Bez zmian w repozytorium i bez obchodzenia kontroli.
- Końcowy log: brak błędów, nierozwiązanych odsyłaczy, powielonych etykiet, brakujących znaków i przepełnień. Pozostały jedno ostrzeżenie underfull hbox oraz cztery nieblokujące ostrzeżenia hyperref o składni matematycznej w zakładce sekcji 13.4. Sprawdzono rzeczywistą zakładkę „Co zmienia się przy b2+(X)=1” oraz wygląd strony; bez potrzeby modyfikacji źródła.
- Przepis odtwarzający sprawdzenie: [preview_dg4_13.py](preview_dg4_13.py); [dowód maszynowy](DG4-13-preview-receipt.json), z hashami PDF/log/AUX/FLS. Użyto prawdziwego źródła bez modyfikacji i bez upraszczania formuł.

## Stan i przekazanie

Lokalne audyty naprawczy, E3/DG-01 oraz DK-01 i izolowany odbiór techniczny zakończone. DG4-13 pozostaje nieaktywny, z kolejką wspólnej aktywacji P0 (TD4-15–19, DG4-13/15). Nie jest to PASS produkcyjnego CI, produkcyjnego resolvera ani formalnych rejestrów; pozostają do centralnego odbioru po skoordynowanej aktywacji. Nie ponawiać odebranej matematyki ani izolowanego odbioru przy niezmienionych wejściach. Zwalniamy przydział merytoryczny DG4-13; następnie przygotowanie DG4-15 w wyłącznym przydziale kontynuacji DG/TD.
