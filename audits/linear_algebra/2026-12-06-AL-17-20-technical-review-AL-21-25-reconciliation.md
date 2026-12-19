# AL-17–20 — odbiór techniczny; AL-21–25 — wstępne uzgodnienie historyczne

Data 06.12.2026. Migawka 782322f21693ec54ec39d62e1737561b35b99f13. Nie zmieniano źródeł TeX ani testów.

## AL-17–20
Raport merytoryczny: 2026-12-06-AL-17-20-mathematical-closure.md oraz wskazane w nim raporty stabilizacji. Potwierdzono ponownie aktualne bloby AL-17–20 oraz AL-14, AL-16, AA-17, zgodne z tym raportem. Nie powtarzano zaliczonych odczytów. W rejestrze E pokrycie 4+4+4+6=18 przykładów.

| Rozdział | Blob | Strony fizyczne PDF |
|---|---|---|
| AL-17 | 5c175e72b264b00124b370fb703c6626f6e80abf | 195–201 |
| AL-18 | 5585eb9cacb929cdb2e8aefc8469a94d7a3e7472 | 202–209 |
| AL-19 | 3b988ec0881dbe7c9b0583b7362adbf05bd92eb7 | 210–216 |
| AL-20 | a893350161a66a54ba6d664a8738dd3409f07581 | 217–223 |

- Właściwy CI AL/TS [47708832438](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47708832438), job 146269500175, commit 607755ea50f988b5da7a107ffc8b2878eeb877c5: SUCCESS. Walidacja rozdziałów, katalogu, odsyłaczy i terminologii, regresje matematyczne (w tym dokładne Smith/Frobenius/Jordan/Chevalley i dzielniki elementarne), kompilacja AL/TS do stabilizacji aux, walidacja artefaktów i manifestów PASS. Oddzielny przebieg algebry abstrakcyjnej 47708832484 SUCCESS; nie zastępuje CI AL.
- Artefakt 16012182165 z CI AL/TS, PDF AL 265 stron. Obliczone Git blob SHA-1 wszystkich czterech źródeł z archiwum zgodne z tabelą; ich długości zgodne z manifestem. al-ts-references.log pusty. W logu AL nie znaleziono komunikatów Overfull ani undefined/LaTeX Warning. Obejrzano wszystkie 29 stron 195–223 na pięciu planszach renderowanych PyMuPDF, w tym listing na s. 199; nie zauważono widocznych ucięć, kolizji ani pustych stron.
- Listing AL-17 (jedyny blok lstlisting AL-17–20) uruchomiono z kodem 0, NumPy 2.3.5, Plotly 6.5.2. HTML alg_17_jordan.html 4867357 B, 126 kroków suwaka, krok 122 ma etykietę 1.0, 2 i odpowiada początkowej geometrii. Nie wykonano testu interakcji w przeglądarce ani w Atlasie. Wcześniejsza synchronizacja stylu listingów 47689654645 PASS według raportu AL-13–16; porównanie 9e4129f128fc5e9b095d897b80e115082a7a3963 do migawki nie wykazało zmian książek, latex ani narzędzia/workflow synchronizacji. Nie uruchomiono ponownie generatora w checkoutcie.
- Polska terminologia 47708832489 SUCCESS. **Globalna bramka kontekstowa 47708832529 FAILURE**: dwa REVIEW (embedding-context) w AT-22, wiersze 399 i 538, brak zgłoszeń w AL. Nowszy przebieg 47709086259 na migawce również FAILURE wyłącznie w AT-22 (te same wiersze, zmienione identyfikatory). Nie zmieniano AT-22 ani decyzji globalnego skanera ze względu na równoległą pracę. Nie oznaczano globalnej bramki jako PASS.

Wynik: lokalny CI/PDF/listing AL-17–20 zaliczone; formalne E3/DG-01 pozostają oczekujące na potwierdzenie wymaganej bramki standardów. Wykorzystać już uzyskane dowody techniczne bez powtarzania identycznej kompilacji, jeżeli wejścia pozostaną zgodne. Liczniki formalne nadal 16/25.

## AL-21–25 — przygotowanie kolejnej partii
Odczytano końcowe raporty historyczne 21, 29, 30, 31, 32 z audits/linear_algebra/re_audit_from_ch12/; sprawdzono aktualne ścieżki katalogowe i bloby. Porównanie zbiorów wierszy źródeł (nie pełne porównanie kolejności ani semantyki) wskazuje:
- AL-21: historyczne 2/2, 6527ae1a6daca48717e6a5f5e83958271abb16f5 → a6281d918c615a2d6978a1128c13ca4954b212d3. Dodano powiązanie AA-16, zmieniono termin włożenia na zanurzenia. Zweryfikować znaczenie i cele, zależności AL-19/20 i pełny sceptyczny odbiór.
- AL-22 (dawny 29): historyczne 2+1, 55fc55e2ff1b95838e0b2ca1c4ec0a6018af64dd → 0c2f1c759e531aa73a5a04b152960afbd0c691be. Dodano interaktywną wizualizację, zmieniono fragment przykładu różniczki odwzorowania Gaussa. Wymaga kontroli zmienionych jednostek i zależności.
- AL-23 (dawny 30): historyczne 2+1, 6d90013dd6c66d347e5ae2ac78b4c1a194aa979e identyczny. Rewalidować zależności i dowody pokrycia, bez automatycznego ponawiania czystych odczytów.
- AL-24 (dawny 31): historyczne 2+1, 6c1d09b9eaf4083c9ebaa361dbf46fc350eae147 → 74651f84d04e3d2df49fa82301aa1faffe265eef. Dodano odsyłacze TOP-04, AA-52, AA-16; sprawdzić aktualne cele, w tym historyczne identyfikatory.
- AL-25 (dawny 32): historyczne 2+1, 8aea8bd8db02ca8677fb0547f770c9166fdaef88 → 9ed35f18a5300f6e9ee70e8654ef0092e260af2f. Dwie widoczne zmiany nagłówków texorpdfstring. Potwierdzić równoważność źródeł i rewalidować zależności.
Nie nadawano statusów ani nie rozpoczynano równoległej edycji. Następnie pełne uzgodnienie różnic i audyt naprawczy AL-21, a następnie AL-22; zachować zaliczone jednostki, nie rozszerzać zakresu.
