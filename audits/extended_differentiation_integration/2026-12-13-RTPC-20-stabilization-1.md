# RTPC-20 — pierwsza stabilizacja (13.12.2026)

Baza e46842a683f9b7df41aea8f3698574a6ebb53aed; źródło przed kontrolą 17a3405565fa9974cae7b1aa37e4d9cce6e7d4a1. Przydział według sections6-9.md. Odczyt AGENTS i standardów oraz całego rozdziału. Potwierdzono zgodność 11/11 blobów zależności z raportami sekcji 1–9 (AM1-29/30, AM2-16/19/35, FA-06, RTPC-04/17/18/19/22); 48/48 istniejących wystąpień odsyłaczy źródłowo poprawne. Dodano odsyłacz do Lagrange'a AM1-22::ma1:thm:lagrange (wcześniej potwierdzony blob 7144941f847ae2510419857f52b5ae1d08f55477 w RTPC-19) i lokalny do def:frechet14; ich aktualny odbiór z deltą. Nie jest to produkcyjny resolver.

| Jednostka | R3 | S3 | Pierwszy odczyt |
|---|---|---|---|
| ma2:def:vector-primitive | PASS | korekta | Jawny t,h i odsyłacz do definicji Frécheta; izometria i odwrotność poprawne. |
| ma2:prop:primitive-uniqueness | PASS | PASS | Oszacowanie przyrostu M=0, stałe, normalizacja; składowe spójności. |
| ma2:lem:primitive-cauchy | PASS | PASS | Konstrukcja P_m i warunek Cauchy'ego dla dowolnych P,T, zupełność, epsilon/2. |
| ma2:thm:primitive-subinterval | PASS | PASS | Wspólne dopełnienie podziałów, złożenie, orientacja, przypadek jednopunktowy, norma. |
| ma2:thm:primitive-ftc | PASS | PASS | Przyrost, stała, względna ciągłość, h obu znaków i jednostronne pochodne. |
| ma2:cor:primitive-exists | PASS | PASS | Odcinek w J obejmujący t0 i x w swoim wnętrzu; ciągłość pochodnej, normalizacja. |
| ma2:thm:primitive-newton-leibniz | PASS | PASS | Realifikacja, skalarne twierdzenie i separacja; wyłącznie korekta gramatyczna. |
| rtpc:prop:riemann-primitive-characterization | PASS | PASS | Obie implikacje, lokalna całkowalność i orientacja. |
| ma2:thm:primitive-operator | PASS | korekta | Rozpisano zupełność C i dobrze określoność V; C1 i jądro ewaluacji, dokładne normy poprawne. |
| rtpc:cor:volterra-iterates | korekta | korekta | m=1, konwencja potęgi zerowej; przedłużenie C^m i Taylor poprawne; dopisano nierówność normy całki z sum, granice i x=a. |
| ma2:thm:primitive-parts | PASS | korekta | Typ B i brakujące orzeczenie; reguła dwuliniowa na otwartym wnętrzu i jawna ciągłość złożenia na odcinku. |
| ma2:thm:primitive-substitution | PASS | korekta | Jawne zastosowanie reguły łańcuchowej na (a,b), całkowalność ciągłej prawej strony, orientacja. |

Przykłady: signed-accumulation — korekta uzasadnienia monotoniczności i jednego przedrostka (R); maksimum i całka 1/2 poprawne. jump — PASS (skok, c_- i c_+, sprzeczne pochodne); discontinuous-derivative — PASS (ograniczenie 3, ciąg t_k, 2sin(1)e); parts — PASS (oba rachunki 2u0+pi u1); nonmonotone — korekta jawnego sprawdzenia pochodnej sin²(t)e/2; scope — korekta przemienności całki z mnożeniem przez e, rachunek nieograniczonej pochodnej zgodny. Dwa tekstowe kontrprzykłady (różne stałe na składowych, okrąg) — PASS, zgodne z wcześniejszymi rachunkami. Łącznie 6 numerowanych przykładów i 2 tekstowe, 5/8 czysty odczyt. Rysunki: współrzędne 2t i t² zgodne; w drugim rysunku 121+121 punktów, maksymalny błąd względem wartości funkcji w zaokrąglonym argumencie odpowiednio 3.846e-6 i 4.340e-6, zgodny z zaokrągleniem x do 5 i y do 6 miejsc. Wizualny odbiór PDF otwarty.

Odczytano 12/12 jednostek teorii (11 dowodów i definicja) i 8/8 jednostek przykładowych. Czysty odbiór teorii 7/12, przykładów 5/8. 18 lokalnych partii korekt; zachowano 21 etykiet. Brak podwójnych (R) i brak nieoznaczonych zwykłych całek oznaczonych w sprawdzonym wzorcu. Zmienione jednostki wymagają czystego odczytu po poprawkach, nie nadano DG-01/E3. Bez nowych przykładów i bez pomiarów wydajności. Następnie lokalny odbiór poprawek, druga stabilizacja i sceptyczny odbiór.
