# ALG-24 — druga stabilizacja 03 i sceptyczny odbiór 01 (07.12.2026)

Drugi odczyt §11–12, sceptyczny odczyt §1–4 i dwóch przykładów. Źródło 615c7407e5321976c1b82251fc647e16899b9c45, bez zmian. 43 etykiety, 17 środowisk proof. Zależności ALG-16 be2c6dc74a77c5958f813b2b8f46c142f45676f7, ALG-20 858838fd5b94ac132e5f94320e3febdce69ae0d0, ALG-23 1ea1820d0509e6698f9c6d24161eb2278bea3f9c, AA-13 b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76 zgodne z ostatnimi odczytami.

## Druga stabilizacja
- §11 PASS: wniosek o zależności półstabilności od linearyzacji ma oparcie w różnych zbiorach półstabilnych w tym samym działaniu; c=1 odróżnia dobry iloraz od geometrycznego.
- §12 PASS (2 dowody): sprawdzono naturalność na dowolnej bazie, zachowanie płaskości i wielomianu Hilberta, kolejność składania dla działania lewego. Izomorfizmy pełnych przestrzeni sekcji wyznaczają zmianę bazy przez g=α₂⁻¹φₘα₁, a równość odwzorowań z wolnego snopa wynika z ich wartości na bazie. Argument o skalarach działa również funktorialnie. Poprawione podsumowanie oddziela hipotezy §8 i §9, nie utożsamia bijekcji orbit z reprezentowalnością.

## Sceptyczny odbiór teorii
| Sekcja | Wynik | Próba podważenia i rozstrzygnięcie |
|---|---|---|
| §1 | PASS | Działanie na funkcjach nie jest utożsamione z prostym cofnięciem lewego działania; odwrotność zapewnia właściwą kolejność i tożsamość dla wszystkich algebr testowych. Liniowa niezależność współczynników i kojednostka wystarczają do wydobycia podkomodułu, bez skończonego wymiaru B. |
| §2 | PASS | Rzut nie zależy od wybranego rozkładu ani od skończonego podkomodułu: naturalność względem obu zanurzeń w sumę rozstrzyga zgodność. Dokładność niezmienników nie jest przyjmowana kołowo, lecz wynika z naturalności rzutu. R-liniowość nie jest mylona z multiplikatywnością. |
| §3 | PASS | Skończone generowanie A nie wymaga jednorodnych generatorów; stopniowanie jest wprowadzone dopiero na Sym(V). Surjekcja na niezmienniki wykorzystuje dokładność, a nie samo zachowanie działania. W indukcji dodatnie stopnie f_i zapewniają ścisły spadek, przypadek pustego układu generatorów dodatnich nie powoduje luki. |
| §4 | PASS | Faktoryzacja nie wymaga reduktywności w twierdzeniu uniwersalnym. Surjektywność na wszystkich ideałach pierwszych, nie tylko maksymalnych, wynika z lokalizacji i R-liniowego rzutu; nie potrzeba całkowitości rozszerzenia A/R. Rozdzielanie podschematów używa niezmienniczości ideałów oraz sumy dwóch niezmienników równej 1. |

## Sceptyczny odbiór przykładów
Oba środowiska przyklad porównano znak w znak z wersją 69cb57d6eaf556d94f47f5a086ee2cd0077718bc z pierwszej stabilizacji, są identyczne. Wykorzystano rachunki z repair-01/02 oraz czyste odczyty 1-01 i 1-03; nie liczono od nowa.
- ga:ex:git-opposite-weights PASS: konwencja wag funkcji zgodna z §1, uzasadniona algebra niezmienników, opis włókna niezerowego i trzech orbit włókna zerowego; przykład rzeczywiście ilustruje identyfikację orbit o przecinających się domknięciach.
- ga:ex:git-torus-linearization PASS: sprawdzono zakres całkowitych c, rozróżnienie przypadków granicznych i pustego zbioru, zgodność opisu stabilizatorów ze stabilnością, Proj i znaków HM z §10. Trzy wyróżnione linearyzacje c=-1,0,1 uzupełnione opisem pozostałych. Nie znaleziono nowej wątpliwości rachunkowej.

Łącznie: pierwsza i druga stabilizacja 12/12 sekcji, 17/17 dowodów; sceptyczny odbiór 4/12 sekcji, 5/17 dowodów; przykłady czysty 2/2, sceptyczny 2/2. DG-01 in_progress, formalne E3/DG-01 oraz CI/PDF otwarte. Następnie sceptyczny odbiór §5–10.
