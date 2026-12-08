# AZ1-03 — przygotowanie integracji (bez aktywacji)

Wejście 1ec8d89244e1e3f4b299d20652cf7275d3379001, źródło drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex, blob fd13d048fb4b02671de502a11d63c3d855d746af bez zmian. ITER6 d60167508e4423ed72fe30af01f5f0aa13b3bcc8. AM1-19 86d78d009448c7fd734a7bd1c85c22112aa5c95a, AM2-11 e44d2457e289f3ddaf34a90d937859e61bdc5c70, AZ1-02 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c i AM2-15 f9998fe334be269035fc0f8191961516a7693aa9 zgodne z odbiorem 2/2. AGENTS b9180ceb9c8dbc8140749b6c7837749ba1759d59, DK-01 329d00592860053eb14f36216587bfab39434ab5, DG-01 d29b6d25830368620e2779e0f0fdc0c4eae4e36c.

Archiwum docs/pl/complex_analysis_materials/zespolone-funkcje-elementarne.tex na ITER6 nadal ma blob 521e6759d66da03ec403c7adf3875abc88ba1a58. Zestaw 21 etykiet szkicu jest identyczny z archiwum. Aktualny AM2-12 to teoria aproksymacji (blob c846bf7f73a59bfed77b980705875842e55d5fc4), nie ten rozdział. Porównano wszystkie 21 etykiet z AZ1-01, AZ1-02, AM2-12, AM1-19 i AM2-11: brak kolizji w sprawdzonym zakresie. ITER6 nie ma jeszcze aktywnego AZ1 w catalog/books.json. Gałąź kandydująca zawiera AZ1-01–02. Pełne przeszukanie odwołań całej biblioteki i archiwów nie zostało wykonane; brak podstaw do ogólnego PASS resolvera.

## Mapa proponowanych migracji kwalifikowanych

Historyczny raport identyfikuje dawny rozdział AM2-12. Poniższe 21 propozycji jest warunkowych: centralny właściciel musi potwierdzić aktualną tabelę aliasów, brak konfliktów i ewentualne inne historyczne identyfikatory (w raporcie 37 był numerem docelowym, nie potwierdzonym aktywnym właścicielem). Nie wprowadzano aliasów do produkcji. Nie zmieniać etykiet LaTeX. Resolver label_registry.py (15602aab36bc71cc1ec1e85424e1bc9868b57a6c) wspiera jawny klucz z pustym źródłem dla migracji kwalifikowanej, bez łańcuchów i bez zgadywania. Bezwarunkowe nadanie aliasu AM2-37 nieuzasadnione.

| Dawne wystąpienie | Docelowe wystąpienie |
|---|---|
| AM2-12::ma2:ch:complex-elementary | AZ1-03::ma2:ch:complex-elementary |
| AM2-12::ma2:thm:complex-exp | AZ1-03::ma2:thm:complex-exp |
| AM2-12::ma2:def:complex-trig | AZ1-03::ma2:def:complex-trig |
| AM2-12::ma2:thm:complex-trig-identities | AZ1-03::ma2:thm:complex-trig-identities |
| AM2-12::ma2:thm:complex-trig-zeros | AZ1-03::ma2:thm:complex-trig-zeros |
| AM2-12::ma2:def:log-branch | AZ1-03::ma2:def:log-branch |
| AM2-12::ma2:thm:principal-log | AZ1-03::ma2:thm:principal-log |
| AM2-12::ma2:thm:log-derivative | AZ1-03::ma2:thm:log-derivative |
| AM2-12::ma2:thm:log-branches | AZ1-03::ma2:thm:log-branches |
| AM2-12::ma2:cor:log-strip | AZ1-03::ma2:cor:log-strip |
| AM2-12::ma2:fig:log-strip | AZ1-03::ma2:fig:log-strip |
| AM2-12::ma2:def:complex-power | AZ1-03::ma2:def:complex-power |
| AM2-12::ma2:thm:complex-power | AZ1-03::ma2:thm:complex-power |
| AM2-12::ma2:cor:power-values | AZ1-03::ma2:cor:power-values |
| AM2-12::ma2:thm:no-global-root | AZ1-03::ma2:thm:no-global-root |
| AM2-12::ma2:thm:complex-inverse-solutions | AZ1-03::ma2:thm:complex-inverse-solutions |
| AM2-12::ma2:thm:complex-inverse-ratios | AZ1-03::ma2:thm:complex-inverse-ratios |
| AM2-12::ma2:thm:local-inverse-branches | AZ1-03::ma2:thm:local-inverse-branches |
| AM2-12::ma2:thm:standard-inverse-branches | AZ1-03::ma2:thm:standard-inverse-branches |
| AM2-12::ma2:fig:inverse-cuts | AZ1-03::ma2:fig:inverse-cuts |
| AM2-12::ma2:thm:principal-arcosh | AZ1-03::ma2:thm:principal-arcosh |

## Plan aktywacji

- Skopiować dokładnie odebrany blob do chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex. Szkic pozostawić do odbioru technicznego, bez drugiego aktywnego właściciela.
- Dodać jeden input po AZ1-02 w books/pl/complex_analysis_i.tex (blob 6cfcc70de67db68b388a8f46651bb41bffdfb5c8) oraz jeden wpis w AZ I w catalog/books.json (blob gałęzi 8b781c1fe3779c2cd9394d67c2ba60d924028); nie przenosić zmian wspólnych rejestrów na nieaktualnych blobach.
- Przygotować test lokalny na wzór test_complex_analysis_i_ch02.py: doc.id AZ1-03, 21 unikatowych etykiet, 20 lokalnych i 29 kwalifikowanych wystąpień, 17 różnych celów kwalifikowanych, rozwiązywanie z bezpośrednimi zależnościami; test migracji kwalifikowanych na jawnie wstrzykniętej mapie, brak utożsamiania AM2-12 teorii aproksymacji z AZ1-03.
- Rozszerzyć istniejący .github/workflows/complex-analysis-i-ch01.yml (4af30db0231eaad29aeb5510047a4df8a727b02e) na test AZ1-03 i bieżący PDF trzech rozdziałów, zachowując klucz żądania, testy AZ1-01/02, bramki i trzy przebiegi TeX. Uzgodnić routing z centralnym właścicielem. Nie uruchamiać osobnego redundantnego workflow. 
- Odbiór CI/PDF na aktywowanym kandydacie; sprawdzić dwa rysunki, tabele, odsyłacze, paginację. Dopiero po PASS wycofać szkic i rozliczyć rejestry centralne.

Nie modyfikowano katalogu, entrypointu, workflow, aliasów ani rejestrów. Nie wykonano testu resolvera ani CI/PDF. Kolejny krok: uzgodnienie rzeczywistej tabeli aliasów i przygotowanie testu przed aktywacją. Lokalny odbiór matematyczny z raportów skeptical-01 oraz examples-skeptical-01 pozostaje ważny na niezmienionym blobie.
