# RU-01–12 — trzy globalne audyty i rewalidacja (23 XII 2026)
Baza `b45ab856185813fb93e77d4f4a948886ebdaea79`. Wszystkie 12 rozdziałów odebrane wcześniej niezależnie (2M, 2DG-01, E3, R3/S3). Nie powtarzano już odebranych pełnych audytów rozdziałów.

## 1. Spójność merytoryczna
Osobny audyt 12/12: 211 etykiet, 256 odsyłaczy lokalnych (89 zależności między rozdziałami), bez braków i duplikatów. Weryfikacja hipotez, dziedzin operatorów, definicji, kolejności: całki → pochodne → Grünwald–Letnikov/Marchaud/Riesz → równania/Laplace → Mittag-Leffler → Sobolew → potęgi operatorów → realizacje przestrzenne → PDE → metody numeryczne. Nie stwierdzono błędnej implikacji ani cyklu. Dodano precyzyjniejszy odsyłacz do definicji miar subordynujących. Weryfikacja źródłowa 95 jawnych odsyłaczy zewnętrznych (80 różnych, 39 plików). Canonical 51439858398 wskazał 1 usterkę routingu: historyczny prefiks AF-13 zamiast aktywnego FA-13; poprawiono przy zachowaniu tego samego twierdzenia Riesza i sprawdzono jego hipotezy. Końcowy odbiór Reader w CI pozostaje osobną bramką.

## 2. Notacja
Osobny pełny audyt 12/12: 381 zapisów całkowych w bazie, po dopisaniu jawnej całki funkcjonału K_2 382/382. Każda ma jawny obszar/obie granice, zmienną oraz miarę/różniczkę; niezależna rewalidacja delty. Usunięto konflikt λ_j,λ_1 z miarą Lebesgue'a w RU-10, wprowadzając η_{D,j},η_{N,j} z rozróżnieniem obu widm. Ujednolicono B (beta), χ, N_0, λ_n, konwencję iloczynu skalarnego, Caputo/RL, Fourier. Dodano regresję źródłową dziedzin całek i różniczek. Test leksykalny 2/2; semantyka całek wynika z audytów, nie tylko testu.

## 3. Język polski
Osobny pełny odczyt 12/12: poprawiono fleksję, terminologię przedstawicieli klas funkcji, ciągłość bezwzględną, normę wykresu, ograniczenia funkcji, nadpoziomice, literówkę „polskiej półosi”, ujednolicono sformułowania i korekty przykładów. Δ sprawdzona niezależnie; poprawiono także wykrytą przy rewalidacji komendę alphaB i drobny błąd składniowy.

## Odbiór delty i technika
Niezależna rewalidacja matematyczna, notacyjna, językowa: wszystkie opisane poprawki zachowują sens matematyczny. Lokalne kompilacje i test regresji; formalny odbiór po dedykowanym workflow RU i kanonicznym indeksie. Nie przypisujemy PASS CI przed wynikiem z GitHuba.
