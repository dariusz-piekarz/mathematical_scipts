# AL-01–04 — dalszy audyt E3/DG-01, 2026-12-06

Kontynuacja raportu 2026-12-06-AL-01-repair-continuation.md. Odczytano bieżące źródła przykładów i uwag AL-02–04 (8+8+10 bloków przykładów); porównano miejsca definicji, korzystając z wcześniejszych dowodów audytowych. To odczyt naprawczy, nie pełne czyste audyty.

| Rozdział | Blob przed | Blob po | Commit |
|---|---|---|---|
| AL-02 | 192c83ba91a7163a1e2c697c7f3b5720e88c3e2b | ab54587bc9f30cafef8b61d0d73afab87ffd3b8c | 2cf4561f72147f9133d8f2f970f238809c049d4d |
| AL-03 | 375830b9006c0cafae991af092a28a7559ee1473 | 738c2db95e6006ea7e1007e46ef70e70fc141298 | d39ddf67919734a1c81ddf1606a68adf0fd06852 |
| AL-04 | 6bc9a3c2de2d09c5f67e9ba032fac387b3bcb36e | fb0ed0ff3289ea5f789f2893a9345be9cd05b845 | f6cce144e18e7148ecca6d1b7acc86495312a7fc |

## AL-02
- prz:lin2-suma-prostych: uzasadniono Z=U i U+Z=U.
- prz:lin2-parzyste-nieparzyste: wykazano domknięcie obu podprzestrzeni przez rachunek współczynników, również w charakterystyce 2.
- prz:lin2-iloraz-wielomiany: uzasadniono, że wielomiany o zerowym wyrazie stałym tworzą podprzestrzeń.
- Pozostałe pięć bloków odczytano: wymiar przeliczalny, płaszczyzny, trzy proste, warstwy, dopełnienia. Odbiór całości wraz z dowodami i zależnościami pozostaje otwarty.

## AL-03
- prz:lin3-wspolrzedne: rozpisano wszystkie trzy współrzędne warunku liniowości zamiast powoływać się na analogię.
- prz:lin3-projekcja-os: uzasadniono idempotentność, obraz, jądro, jednoznaczność obu rozkładów i wzór drugiej projekcji.
- Odczytano pozostałe sześć bloków, w tym przesunięcia wielomianów, ewaluację i przypadek nieskończonego wymiaru. Pełny odbiór DG-01 pozostaje otwarty.

## AL-04
- Przy pierwszym użyciu oznaczenia wiersza z wykładnikiem T wyjaśniono, że oznacza kolumnę, przed późniejszą ogólną definicją transpozycji.
- Odczytano dziesięć bloków przykładów (rozkład na macierze bazowe, iloczyn z kolumną, macierz z obrazów, mnożenie, rząd, odwrotność, zmiana współrzędnych, podobieństwo, transpozycja, układ z parametrem); rachunki zgodne. Odbiór E3 jeszcze nie nadany; pozostają nieformalne rachunki i zależności oraz techniczne dowody odbioru.

## AL-01
Bieżący blob 4b7321ad2b793b54e511bf42e7a52bebe1c10f03 nie zmieniony. Rozpoczęto pierwszy odczyt stabilizacyjny, sprawdzając sekcje początkowe do przykładu równań jednorodnych i niejednorodnych. Pozostałe sekcje wymagają dokończenia bieżącego odczytu. Nie naliczono czystego odczytu.

## Kontrola
Zachowano wszystkie etykiety, bloki proof i przykłady: AL-02 39/16/8, AL-03 42/17/8, AL-04 49/15/10. Kontrola zagnieżdżenia środowisk PASS. Nie uruchomiono CI ani kompilacji, nie odebrano PDF, nie wykonano testu listingów. Bez formalnego E3 lub DG-01.