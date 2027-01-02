# AM2-34–36 — odbiór techniczny PDF (04.12.2026)

CI: run 47338501694, success, commit 9628021cce8482b9a19c12383fcb96d2284bdb0d, artifact 15842668036. Pobrano archiwum i otwarto matematyczny PDF (426 stron). Raport am2_reader_figures.json: 82/82, bez błędów. W logu nie znaleziono niezdefiniowanych odsyłaczy, powielonych etykiet, brakujących znaków, overfull hbox ani błędów undefined control sequence według sprawdzonych wzorców.

Porównanie drzew Git aktualnej gałęzi i commitu CI: trzy źródła rozdziałów oraz dziesięć zależności zapisanych w dowodach audytu mają identyczne SHA blobów.

| Rozdział | Strony PDF (od 1) | Strony drukowane | Rysunki | Wynik |
|---|---|---|---|---|
| AM2-34 | 334–345 | 327–338 | 3 | PASS |
| AM2-35 | 346–358 | 339–351 | 7 | PASS |
| AM2-36 | 359–364 | 352–357 | 1 | PASS |

Render wszystkich 31 stron i oględziny arkuszy kontaktowych: brak widocznego nachodzenia bloków, obcięcia wzorów i rysunków, brak pustych stron w zakresie. Rysunki mają podpisy i są umieszczone w obrębie właściwych rozdziałów. Na stronach PDF 355 i 358 występuje większa wolna przestrzeń; nie blokuje odbioru statycznego. Kontrola dotyczy układu stron, nie niezależnego audytu treści matematycznej.

Pozostało: rzeczywisty odbiór pięciu listingów interaktywnych (generowanie HTML, uruchomienie w przeglądarce i kontrola reakcji na suwaki, w tym WebGL). Archiwum zawiera PDF, log i raport rysunków, nie gotowe HTML. Nie przypisujemy jeszcze formalnego E3. Bez zmian źródeł TeX.
