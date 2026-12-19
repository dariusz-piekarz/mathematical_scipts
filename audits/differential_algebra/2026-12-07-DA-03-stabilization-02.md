# DA-03 — druga stabilizacja zmienionego zakresu

Data: 2026-12-07. Źródło 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f; DA-01 88b323410312d10d60d9fd39bf99ce2b6f4002b7. Porównanie całych uporządkowanych tekstów historycznego AA-44 (9edced10d90537b7466f9bf2d94f4b9a439b63eb) i DA-03 przed korektą (0ca1b84): po usunięciu komentarzy i dokładnie jednego bloku aliasu eq:liouville teksty są identyczne. W aktualnym DA-03 wszystkie środowiska definicja, lemat, twierdzenie, uwaga i proof są identyczne z wersją przed korektą. Z sześciu przykładów zmieniono dokładnie cztery. Zachowano historyczne audyty niezmienionego zakresu.

## Kontrola połączeń z teorią
- Norma: wielomian stopnia 2 bez pierwiastka w K daje separowalne rozszerzenie stopnia 2. Drugi pierwiastek -alfa należy do L; nie jest równy alfa, ponieważ charakterystyka 0 i alfa niezerowe. DA-01 dopuszcza dowolne skończone rozszerzenie algebraiczne i niezerowy argument normy; założenia spełnione.
- Krok logarytmiczny: w K=C(x) z Dx=1 przeszkoda resztowa wyklucza dokładną pochodną 1/x; t jest z założenia przestępny. Zastosowano obie właściwe hipotezy lematu DA-01. Krok jest logarytmiczny w definicji wieży, z u=x.
- Kontrprzykład nowych stałych: a=1 należy do K i ma funkcję pierwotną x w K. Nowy element stały t-x nie może należeć do K. Nie wynika stąd zakaz każdego rozszerzenia pierwotnego; wyłącznie brak zachowania stałych w tym przykładzie.
- Reszta: lokalna faktoryzacja funkcji wymiernej jest dostępna po przejściu do C(x); h ma holomorficzną odwrotność w otoczeniu a, więc Dh/h nie wnosi bieguna. Działa dla wszystkich całkowitych rzędów, także u stałego. Rozszerzenie skalarów służy wyłącznie ocenie reszt; nie zmienia hipotezy o współczynnikach w Q w rozpatrywanym przedstawieniu.

Druga stabilizacja: PASS, bez zmian TeX. Sprawdzono rzeczywiste definicje rozszerzenia elementarnego, twierdzenia o śladzie i normie oraz przykładu wykładniczego w DA-01. Nie powtarzano dowodów historycznych ani rachunków przykładów. CI 47922954597 PASS na tym samym źródle; wizualny odbiór PDF osobno.
