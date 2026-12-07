# Blok spektralny AL — audyt naprawczy sekcji 5–7

07.12.2026. Wejście: a8f8366d97171b0982553dbbe74e99635244a99f. Zakres: 3 sekcje, 5 dowodów, rachunki w tekście. Sekcje 1–4 zachowano znak w znak. Odczyt naprawczy, nie stabilizacja.

- Ky Fan: sprawdzono wagi, sumę k, przypadek ujemnych wartości własnych, znak przy -T, k=1,n i pusty układ. Doprecyzowano hipotezy, rozwinięcie formy oraz minimum śladu.
- Minimax osobliwy: A*A ma wymiar n, lista osobliwych ma długość min(m,n); przypadki zerowe są puste. Rozpisano przenoszenie obu zagnieżdżonych ekstremów przez pierwiastek i normy standardowe.
- Suma i iloczyn: sprawdzono wszystkie ograniczenia indeksów, przecięcie wymiarowe, liniowość F, wymiar ilorazu i zastosowanie rank-nullity; nie zakłada się pełnego rzędu. Dodano precyzyjne odsyłacze i uzasadnienia.
- Von Neumann: poprawne sprzężenia, ślad prostokątnego iloczynu po A*B, osobne przestrzenie K^m i K^n, poprawna kontrola wag Bessela bez założenia kompletności układów SVD, teleskopowanie z a_{p+1}=0, osiągalność, oba przypadki p=0. Poprawiono odsyłacz do Cauchy–Schwarza i wyraźnie zastosowano go w C^k także dla danych rzeczywistych; rozpisano przejścia. Nie znaleziono fałszywej tezy.

Korekty: 20 lokalnych zmian. Wszystkie 20 etykiet zachowane, 35 różnych celów odsyłaczy rozdziału istnieje, środowiska poprawnie zagnieżdżone. Bloby zależności:
- chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex: 8a6f013ac7452532378293eb6fc01029806e424b
- chapters/pl/linear_algebra/02-wymiar-sumy-proste-i-przestrzenie-ilorazowe.tex: 1c73ece0e8677c04b029b49effb15c2ee9608454
- chapters/pl/linear_algebra/03-odwzorowania-liniowe-jadro-i-obraz.tex: 640ffe69fe40434bd0fac40e3cd0bf5200ca20ac
- chapters/pl/linear_algebra/04-macierze-odwzorowan-liniowych-i-zmiana-bazy.tex: c075855bcf6add675869b2af83c5b8c16e26f6ca
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508
- chapters/pl/linear_algebra/07-przestrzen-dualna-i-odwzorowania-dualne.tex: a46d4d5447752bef389a711697654c8de3bd95e0
- chapters/pl/linear_algebra/12-przestrzenie-euklidesowe-i-unitarne.tex: 171edf2ced4448e5c4c00f9c111edaaa930e51bc
- chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex: 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: bee81195df7b4f31eac0b4a1c75628bf0e68d3d7
- chapters/pl/linear_algebra/15-rozklady-macierzy.tex: 55a2b5051fed1a4153523e5d5654a546fde466e1

## Niezależnie wykonana kontrola numeryczna

NumPy, ziarno 20261207, tolerancja bezwzględna 1e-10. Macierze rzeczywiste i zespolone. Dla wymiarów 1–8 po 8 losowań: Weyl 3840 nierówności, 576 kompresji, 576 układów Ky Fana, 1152 sprawdzeń przynależności do kół. Dla m,n=0–5 po 4 losowania: 288 nierówności śladowych, 840 nierówności sumy wartości osobliwych, 3136 nierówności iloczynu dla r=1–5. Razem 10408 PASS. Testy sekcji 1–4 zostały faktycznie ponowione w tej sesji; poniższe wyniki stanowią aktualny udokumentowany odbiór pomocniczy, nie formalne CI.

Nie dodano nowych przykładów bez zgody; propozycje dla sekcji 5–7: Ky Fan dla macierzy o widmie zawierającym liczby ujemne, prostokątna suma i iloczyn, ślad dwóch macierzy z różnymi bazami SVD. Odbiór E3/DG-01 i kompilacja otwarte. Pełny audyt naprawczy szkicu 7/7 sekcji, 10/10 dowodów; stabilizacja 0/2.
