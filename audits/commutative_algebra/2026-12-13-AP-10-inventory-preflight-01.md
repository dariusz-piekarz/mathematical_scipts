# AP-10 — inwentaryzacja wstępna, partia 01 (13.12.2026)

AP-owner; osobna nieaktywna gałąź od 25bb9d14fcd57847962ab353b0ddb6250dc0123a. AP-09 PR #34 pozostaje niescalony: mergeable=true, lokalny CI/PDF potwierdzony, 7 niezależnych zatwierdzeń provenance na bazie PR nadal brak. Nie modyfikować przypiętego kandydata AP-09 ani aktywnych AA/ALG z tej gałęzi. AGENTS §2.1 dopuszcza przygotowanie odrębnych prac poza kandydatem. Standardy i plan odczytano. Właściwa numeracja v2 (raport AP-inventory-04): AP-10 = rozkład pierwotny, ideały pierwsze stowarzyszone i nośnik, nie Buchberger.

## Aktualne źródła i granice

| Źródło | Blob | Odczyt | Kandydaci |
|---|---|---|---|
| AA-13 | d86a7a1278197474403dc79d4083d72d23e65387 | 1–85 | aa:def:primary-ideal, aa:lem:primary-radical-prime, aa:prz:primary-decomposition-explicit |
| ALG-04 | f651403adf7059bb40803f0e6dae53b39d872faf | 588–720 | tw:primary-kx (663), nieetykietowana definicja i dowód pierwszości pierwiastnika, geometryczny przykład punktu pogrubionego |
| ALG-17 | afa5955de3ffc871b0740060cc713cf8ed5d3ac1 | 677–760, 1219–1518 | 11 etykiet jednostek z poniższej listy |

ALG-17: ga:lem:local-minimal-primes-finite (691), ga:lem:local-prime-avoidance (731), ga:def:local-associated-prime (1231), ga:lem:local-max-annihilator (1247), ga:lem:local-ass-exact (1269), ga:thm:local-ass-finite (1300), ga:thm:local-zero-divisors-ass (1335), ga:thm:local-ass-localization (1357), ga:def:local-module-support (1405), ga:lem:local-support-min-ass (1422), ga:ex:local-embedded-associated-prime (1474). Sekcyjna etykieta ga:sec:local-associated-primes wymaga odrębnej decyzji nawigacyjnej. Zachować zastosowania geometryczne i odsyłacze w ALG, nie przenosić automatycznie całej sekcji ani usuwać przykładu punktu pogrubionego.

Razem 15 etykiet wyników i przykładów jako kandydaci do migracji, nie kompletna mapa importerów. AA-13 jest wciąż właścicielem aktywnych trzech jednostek; nie wycofywać przed odbiorem. Definicję i lemat ALG-04 porównać z AA-13: ten sam warunek, bez dublowania dowodu. Przykład AA-13 i przykład zanurzonego pierwszego ALG-17 dotyczą tego samego ilorazu, lecz mają różne konkluzje; zachować oba rachunki i etykiety, rozliczyć zależność zamiast zastępować jeden drugim.

## Wstępne kwestie R3/S3 (nie pełny audyt)

- Jawny pierścień bazowy, ciało k, typy J, p_i, indeksy i kwantyfikatory w lemacie unikania pierwszych i w przykładzie ALG-17. Terminologia: ujednolicić pierwotny/prymarny zgodnie z przyjętym słownictwem AA, bez zmiany etykiet; stowarzyszony zamiast skojarzony.
- Lokalizacja Ass: sprawdzić przypadek 0 w S względem przyjętej definicji multiplikatywności AP-02; rozliczyć typy i skończoność generatorów kontrakcji. Filtracja: jawny zakres s i podmodułów, przypadek M=0.
- Nośnik i wymiar: wskazać AP-01 i AP-09, nie polegać na historycznym odsyłaczu AA-23 bez rozliczenia aliasu; definicję wymiaru topologicznego i jego identyfikację przez łańcuchy sprawdzić przed użyciem. Nie nadawać wymiaru modułowi zerowemu bez jawnej konwencji.
- Przypadek k[x]: jawnie indeksy, f jednostka, konwencja pustego przecięcia i iloczynu, wykorzystać istniejące CRT z AA. Brak pełnego dowodu Laskera–Noether w dotychczas rozpoznanych źródłach jest odrębną propozycją rozszerzenia, nie zgodą na nową teorię ani przykłady.
- ALG nie miała R3/S3: wszystkie przenoszone jednostki wymagają dowodu obu osi DK-01. Historyczne E3/DG-01 wykorzystać tylko po sprawdzeniu blobów i zależności. Przy naprawie kompletności odebranej jednostki jeden lokalny odczyt, bez ponawiania historycznych rachunków. Nie nadano PASS żadnej jednostce AP-10.

Następnie: porównać archiwa, raporty i rejestry AA-13/ALG-04/17 oraz zależności AP-01/02/03/09; sporządzić dokładny nieaktywny szkic istniejącego zakresu z zachowaniem etykiet. Przed aktywacją wymagana odrębna migracja, uzgodnienie właścicieli, domknięcie AP-09 i DK-01 AP-10. Nie zmieniano aktywnego TeX, rejestrów, CI, aliasów ani statusów.
