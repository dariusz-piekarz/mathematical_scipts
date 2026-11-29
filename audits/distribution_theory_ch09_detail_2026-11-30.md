# DT-09 — audyt naprawczy (30.11.2026)

- Blob wejściowy: `7392fedcfde8f2ae261d556f0fa2c8f73f1eaecb`; blob po poprawkach: `8aa48b3a9a6e828e59897a9414e4a7767ed7540a`, commit `891b131098cbbcb18a85934c098d7432cdc4d6c3`.
- Odczyt źródła: 12 dowodów, trzy jawne przykłady, konstrukcja Rudina–Shapiro w dowodzie i uwaga o normalizacji. Rozpisano przynależność Gaussa do S, stałą normalizacji, szerokość połówkową, obie całki w przykładzie L1, przypadek zerowy, rozbieżność całki modułu i skończoność całki transformaty wykładniczej. Uzupełniono oznaczenia miary w regularyzacji.
- Lekka kontrola: identyczna lista 17 etykiet, zgodność zagnieżdżenia środowisk. Odczyt tez zależności DT-01 i DT-07; w PDE-08 potwierdzono konwencję nieunitarną i istnienie obu etykiet. Pozostaje kontrola opisowych nazw odsyłaczy i pełna kontrola zależności.
- Status: audyt naprawczy, 0/2 czystych audytów; sceptyczny audyt kontrolny, końcowa kompilacja, wizualna kontrola PDF i odrębny odbiór przykładów pozostają otwarte. Nie oznaczać jako verified/E3.

## Ponowny audyt naprawczy

- Wejście `8aa48b3a9a6e828e59897a9414e4a7767ed7540a`, po korektach `d63b771c798d3908e6fda0405b70e29238c6a0a7`, commit `775405c362abfe0cf51ce68411233525bf305d4f`.
- Zweryfikowano znaki i czynniki normalizacyjne, oszacowania seminorm, argumenty Gaussa, reguły L1, pochodne słabe, odwracanie i różnowartościowość, konstrukcję Rudina–Shapiro i trzy przykłady. Jawnie wyprowadzono drugą tożsamość odwrotności przez odbicie, zmianę zmiennych i splot L1, doprecyzowano iloczyn w przykładzie macierzowym oraz miarę. W uwadze zmieniono mylne oznaczenie RRC-08 na PDE-08 (cel odsyłacza i etykieta historyczna bez zmian).
- Zależności: DT-01 `66c910c9b85aa74463487d8909e076d2fdb71152` (operacje na S i odcięcia), DT-07 `3a7c49fb086bc2ff9da2e3e8923991fc1e294087` (ciągłość translacji i regularyzacja), ME-14 `32ef7dc930eff34051619db7302ecf55e6b71cba` (translacje), AF-11 `74b3ca4bbc8d717ab193330efe94441e7c82e39d` (twierdzenie o odwzorowaniu otwartym dla przestrzeni Frécheta, obejmuje Banacha), PDE-08 `c06391a61cea206c4220bd71f8a1f6d32b30e222` (konwencja nieunitarna, oba cele). Kontrola tez i przywołanych fragmentów, nie pełne ponowne audyty tych rozdziałów.
- Kontrola statyczna: 17 etykiet i 38 odsyłaczy (z kwalifikowanymi) zachowanych w tej samej kolejności, zagnieżdżenie środowisk poprawne, 12 dowodów. Integracja DT/HA [46321246416](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46321246416) PASS dla poprzedniego commitu 891b131, nie stanowi końcowego odbioru nowego źródła.
- Licznik pozostaje 0/2 czystych audytów ze względu na konieczne poprawki szczegółowości i semantyki odsyłacza. Końcowe CI i PDF nadal otwarte.

## Pierwszy czysty audyt merytoryczny (1/2)

- Źródło niezmienione: `d63b771c798d3908e6fda0405b70e29238c6a0a7`. Bloby bezpośrednich zależności DT-01, DT-07, AF-11, ME-14 i PDE-08 zgodne z poprzednim wpisem. Odczyt wszystkich twierdzeń, dowodów, przykładów i uwagi na aktualnym źródle.
- Kontrola rachunków: różniczkowanie pod całką i całkowanie przez części, oszacowania seminorm, normalizacja i znaki Gaussa, obustronna odwrotność i odbicie, iloczyn i splot, diagonalizacja macierzy dodatnio określonej, lemat Riemanna–Lebesgue'a i jednostajna ciągłość, reguły L1 i słabe pochodne, aproksymacja Gaussa i odwracanie, obraz w C0 i Rudin–Shapiro, całki dla prostokąta i funkcji wykładniczej. Nie stwierdzono koniecznej korekty. Dodatkowa kontrola numeryczna tożsamości Rudina–Shapiro dla k=0,...,9 na 64 punktach okręgu: maksymalna odchyłka 2,54e-10 (wyłącznie test pomocniczy, nie dowód).
- Kontrola statyczna wykonana na DT-01–09 i plikach AF-11, ME-14, PDE-08: 17 etykiet, 33 odsyłacze zwykłe, 5 kwalifikowanych, wszystkie cele etykiet istnieją; zero kolizji etykiet DT-09 i błędów zagnieżdżenia środowisk. Kontrola istnienia etykiety kwalifikowanej nie jest końcowym testem resolvera aliasów.
- Stan: 1/2 czystych audytów, drugi audyt i sceptyczny kontrolny otwarte. Końcowe CI i PDF jeszcze niewykonane; E3 niezaliczone. Bez zmian źródła matematycznego.

## Drugi czysty audyt merytoryczny (2/2)

- Źródło `d63b771c798d3908e6fda0405b70e29238c6a0a7`; wszystkie bloby DT-01–08, AF-11, ME-14 i PDE-08 zgodne z pierwszym czystym audytem.
- Powtórny pełny odczyt 12 dowodów, trzech przykładów, konstrukcji w dowodzie obrazu i uwagi, z naciskiem na dziedziny operatorów i warunki stosowalności: całkowalność przekrojów Schwartza, majoranty przy różniczkowaniu, niezależność reprezentantów w L1, odwracalność A i dodatnia określoność macierzy Gaussa, warunek wszystkich momentów do rzędu m, przypadek m=0, odcięcie w dowodzie słabej pochodnej, brak założenia ograniczoności f w punktowej regularyzacji, różnica między równością p.w. i punktową, gęstość i nieciągłość odwrotności. Sprawdzono przypadek xi=0 w przykładzie prostokąta, znaki i czynniki 2pi, sumowanie oszacowań Rudina–Shapiro i rozbieżność szeregu harmonicznego. Nie stwierdzono koniecznej korekty matematycznej lub redakcyjnej.
- Dodatkowe rzeczywiste wyniki CI dla commitu źródłowego `775405c362abfe0cf51ce68411233525bf305d4f`: integracja DT/HA i indeks [46321454179](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46321454179) PASS, polska terminologia [46321454156](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46321454156) PASS. Pełny audyt AF i sprawdzenia aplikacji dla tego commitu anulowane, nie zaliczone. Integracja nie zastępuje końcowej kompilacji TeX i wizualnego PDF.
- Stan 2/2 czystych audytów. Oddzielny sceptyczny audyt kontrolny oraz odbiór techniczny i E3 pozostają otwarte. Bez zmian źródła matematycznego.

## Sceptyczny audyt kontrolny — korekta zakresu stwierdzenia

- Ponownie odczytano pełne źródło oraz przywołane lematy o odcięciach i wygładzaniu. Bloby DT-01–08, AF-11, ME-14 i PDE-08 niezmienione względem 2/2. Sprawdzono w szczególności niekolistość odwracania, znaki i czynniki, wymogi Fubiniego, reprezentantów L1, wniosek o obrazie i przykłady.
- W dowodzie lematu `lem:dt-fourier-gaussian-l1` opis słowny mówił o całce poza dowolną kulą o dodatnim promieniu. Literalnie jest to fałszywe dla kuli nieobejmującej zera: jej dopełnienie zawiera otoczenie zera i masa dąży do 1. Wcześniejszy wzór i dalsze oszacowanie poprawnie używały kul o środku 0. Zastąpiono opis jawnym wzorem z warunkiem |y| >= delta i granicą epsilon w dół do zera, doprecyzowano środek. Usunięto również przecinek przed nowym zdaniem w dowodzie punktowej zbieżności.
- Zmiana źródła `d63b771c798d3908e6fda0405b70e29238c6a0a7` -> `19604981bfd7bdb9f377169abf13b134244628d9`, commit `254616184bc4e03538c4f0c3a3dadffe02b4513c`. Lista etykiet i odsyłaczy identyczna. Dowód i teza lematu pozostają poprawne; korekta usuwa nieprawdziwe literalne uogólnienie.
- Zgodnie z AGENTS.md jest to korekta semantyczna, zatem licznik 2+1 na nowym blobie wraca do 0/2. Poprzednie przebiegi pozostają historią, nie dowodem odbioru nowego źródła. Nie rozpoczęto końcowego CI ani nie oznaczono verified/E3.
