# OP28 — audyt merytoryczny 01, 2026-11-29

## Zakres
Kandydat blob c3ca44cd89e071babb0ee962dd76318650554bf4; kompilacja pełnego kontekstu: run 46309756192 (PASS, trzy testy, diagnostyka logu bez błędów). PDF 176 stron, OP28 na stronach pliku 166–176 (drukowane 160–170). Wszystkie 11 stron obejrzano na renderach zbiorczych; nie stwierdzono nachodzenia wzorów, obciętych bloków ani pustych stron. Odbiór dotyczy tej wersji, nie automatycznie kolejnej.

## Kontrola matematyczna
- Definicje i monotoniczność: prawidłowe klasy układów, normy na domknięciach, dołączanie zerowych współrzędnych/bloków.
- Redukcja unitarna: wiersze z jądra mapy współczynników, zachowanie sumy T_j T_j*, wymiar przestrzeni górnotrójkątnej; przypadki r=0, q=0 i nieskończonej stałej.
- Przykład 4x4: komutowanie, jawne sumy T_j T_j*, norma produktu 1/sqrt(2), supremum 1/2.
- Schwarz–Pick: inwolucja kuli sprawdzona w bazie z a=(r,0), dodatniość form 2x2 i aproksymacja bloku Jordana.
- Gęstość 3x3: rozkład na uogólnione przestrzenie własne, przypadek cyklicznej macierzy nilpotentnej, przypadek wszystkich iloczynów zerowych; dokładne testy dwóch zaburzeń macierzowych.
- Redukcja trzech węzłów: tożsamość automorfizmu dla dwóch argumentów, kongruencja przez odwracalną macierz diagonalną, aproksymacja wielomianowa funkcji wymiernej.
- Kontrprzykład HRS: dokładne macierze K, G, formy 355/204 i -448/2125, iloraz 49751/44375; test Fraction PASS.
- Polidysk: inwolucja operatorowa, niezmiennicza podprzestrzeń kowymiaru jeden, teleskopowy rozkład funkcji i indukcja.
- Skończone kompresje: niezależność wektorów reprodukujących, powtarzane węzły, dodatniość iloczynu Schura; dokładność tylko w zadeklarowanych klasach.

## Bibliografia
Potwierdzono HRS, Math. Z. 301 (2022), 3877–3894, DOI 10.1007/s00209-022-03044-1, stwierdzenia 3.1 i 3.5 oraz twierdzenie 1.1; Knese, BLMS 48 (2016), 53–57, DOI 10.1112/blms/bdv087; Piekarz, Israel J. Math. 266 (2025), 487–497, DOI 10.1007/s11856-025-2740-3 (metadane UJ/NCN, treść arXiv:2310.12908v2, tw. 1.2). Oszacowania numeryczne przytoczono jako takie. Pełne dowody HRS i Knese odłożone do AZ/SCV, jawnie oznaczone.

## Poprawki
Uściślenie normy testowej Schura–Aglera i zakresu układów, atrybucja charakterystyki skończonych kompresji oraz status szacunków numerycznych. Nie wykryto błędu wymagającego zmiany udowodnionej tezy. Aktualizacja wymaga ponownego CI i dwóch czystych audytów stabilizacyjnych; kandydat nieaktywny. Nie zalicza się automatycznie audytu niezależnego.
