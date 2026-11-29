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
