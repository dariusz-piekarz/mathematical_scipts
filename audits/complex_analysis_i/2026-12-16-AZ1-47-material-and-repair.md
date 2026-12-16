# AZ1-47 — przygotowanie materiału i jeden audyt naprawczy

16.12.2026. Przydział AZ I, nowy ograniczony zakres 38,39,47–50. AZ1-47 jest stabilnym identyfikatorem, w planie ma pozycję 40. Punkt wejścia ITER6 6db59af643b3be617f78958de6878dda0b08105b, zawiera globalną decyzję o skróconej procedurze. Bez aktywacji i bez powtórzenia AZ1-38/39.

## Rozpoznanie

AM1-35 posiada rzeczywistą teorię Gamma i Beta, całkę Gaussa z wartością Gamma(1/2), wzór graniczny Eulera i stałą Eulera–Mascheroniego w dowodzie poligamma. AZ1-11 posiada holomorficzność całek parametrycznych i zbieżność lokalnie jednostajną, AZ1-09/15 zasady identyczności, AZ1-16 residua, AZ1-36 zbieżność iloczynu kanonicznego. Wykorzystano istniejące dowody, nie kopiowano teorii rzeczywistej. Celowane wyszukiwanie gałęzi AZ1-47 nie znalazło innego przydziału; wyszukiwanie kodu w gałęzi domyślnej nie ujawniło gotowego zespolonego rozdziału. Ostatnie rozpoznanie ścieżek archiwalnych w AZ1-39 nie wskazało źródła AZ; nie jest to kompletny przegląd historii Git.

## Przygotowanie: 4/4 sekcje

Całka Eulera i przedłużenie meromorficzne; iloczyn Weierstrassa, brak zer i wzór graniczny; Beta i przedłużenia przy ustalonym parametrze; wzory odbicia i podwojenia. Nie wprowadzano nieuzgodnionych dodatkowych przykładów; Stirling zespolony i dodatkowe funkcje specjalne nie są częścią tego zakresu. Przy Beta nie przyjmowano teorii meromorficzności w wielu zmiennych; wskazano dokładną dziedzinę iloczynu oraz przedłużenia jednowymiarowe.

## Jedyny odczyt naprawczy

- Gamma: jawna konwencja potęg dodatniej zmiennej rzeczywistej, bezwzględne majoranty obu ogonów z logarytmami, niezależne przejścia do granicy. Sprawdzono kontrakt Weierstrassa AZ1-11 i rekurencję na całkach obciętych. Uściślono wartości mianowników oraz indeksy przy m=0 (pusty iloczyn).
- Przedłużenie: sklejenie zgodnych półpłaszczyzn, obliczenie residuum z m+1 i wszystkie bieguny; zasada identyczności dla meromorficznych. Iloczyn: dokładnie czynniki E_1(z/(-j)), szereg kwadratów, uzasadnienie granicy Eulera przez rzeczywistą dodatnią Gamma, następnie tożsamość meromorficzna i brak zer.
- Beta: usunięto nieużywaną stałą, obie majoranty na połówkach, dwa kolejne zastosowania jednowymiarowej zasady identyczności. Jawny zbiór parametrów bez biegunów; brak nieuzasadnionych wartości przy z lub w w P, z+w może należeć do P dzięki F całkowitej.
- Odbicie: gałąź logarytmu z argumentem (0,2π), ścisłe obliczenie indeksu -1 i zerowego indeksu poza dziedziną, orientacje promieni i łuków, najpierw granica kąta na ustalonych odcinkach, potem niezależne granice promieni. Sprawdzono znak residuum i czynnik 1−exp(2πiz).
- Podwojenie: dwa rzeczywiste podstawienia z odpowiednimi granicami, dokładne czynniki 2, dodatniość Gamma i odsyłacz do wartości Gamma(1/2), identyczność meromorficzna.

11 jednostek, 9 dowodów, 0 samodzielnych przykładów. 12 etykiet, wszystkie 15 atlasref znaleziono w źródłach ich właścicieli, lokalne ref bez braków. Dwa lokalne draftmode przebiegi z uproszczoną preambułą i atrapą atlasref zakończone bez niezdefiniowanych odsyłaczy i overfull. Nie jest to produkcyjny CI/PDF.

## Zależności
- AM1-35: `chapters/pl/mathematical_analysis_i/35-funkcje-specjalne.tex` — `ce8f40ece57be8591bc63454696748098dbfe00a`
- AZ1-11: `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex` — `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
- AZ1-15: `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` — `3069de24d94968db4b7f016c192c1badbea7f516`
- AZ1-16: `chapters/pl/complex_analysis_i/16-teoria-residuow.tex` — `d1a4fdb4883d3250f72366190751fe294fb2c04e`
- AZ1-36: `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex` — `1e646c4b27adfb1de2d23f45969f8b704c361a0d`
- AZ1-09: `chapters/pl/complex_analysis_i/09-analitycznosc.tex` — `a4d65eb2a4b36b2d7c34be313b291b8da818c559`
- AZ1-03: `chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex` — `6a7235de1819226b60878f91af8cbda40b2aefe2`

SHA256 nieaktywnego źródła: e6db74e5418902a943522838b29938f1de212e38977a0876b49957bc02363dd5.
