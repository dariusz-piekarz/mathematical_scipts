# AZ1-03 — rozliczenie migracji i pierwszy odczyt stabilizacyjny

Wejście 9e252b7d49860d347668f9733f320738eabeecbf, źródło bb1caa9d9db43cb71d977f5132ab1a0f0c49c9c4 → fd13d048fb4b02671de502a11d63c3d855d746af, commit 71c8d50003bfe037808fa0acbc5e37db82424256. ITER6 cf13e660856438b2b841d8b6c0a28fcb2ec3aec9. AGENTS b9180ceb9c8dbc8140749b6c7837749ba1759d59; DK-01 329d00592860053eb14f36216587bfab39434ab5, DG-01 d29b6d25830368620e2779e0f0fdc0c4eae4e36c. Ręczne odczyty i porównanie źródeł; bez CLI pilotażu.

## Zależności

AM1-19 blob 86d78d009448c7fd734a7bd1c85c22112aa5c95a i AM2-11 e44d2457e289f3ddaf34a90d937859e61bdc5c70: zgodne z migracją oraz identyczne na ITER6 i gałęzi integracyjnej. AZ1-02 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c: identyczny z lokalnie odebranym kandydatem. AM2-15 f9998fe334be269035fc0f8191961516a7693aa9 zgodny na obu gałęziach (definicja różniczki oraz reguły złożenia i dwuliniowa istnieją). 29 wystąpień kwalifikowanych, 17 różnych celów — wszystkie obecne w tych trzech bezpośrednich rozdziałach. W szczególności:
- AM1-19: promień wykładniczej nieskończony bezpośrednio po definicji, prawo dodawania, exp bez zer, wzór Eulera i postać biegunowa, logarytm rzeczywisty i jego ciągłość; granice arctan na ±∞ jawnie w cor:inverse-trig-boundary; pierwiastki n-tego stopnia także dla zera; rzeczywiste funkcje odwrotne i arcoth zgodne z użyciem.
- AM2-11: power-derivative obejmuje zespolony iloraz różnicowy wewnątrz koła zbieżności, więc stosuje się do czterech szeregów trygonometrycznych/hiperbolicznych i exp o promieniu nieskończonym.
- AZ1-02: complex-derivative-rules obejmuje regułę ilorazu przy niezerowym mianowniku w punkcie, regułę mnożenia przez skalar i regułę złożenia przy obrazie zawartym w otwartej dziedzinie funkcji zewnętrznej. Zastosowania AZ1-03 spełniają te założenia.

## Porównanie dowodów z archiwum

Numeracja dowodów 1–15 według kolejności źródła (odpowiada formalnym jednostkom 2,5,7,11,13,15,18,22,26,28,30,32,34,37,40 w poprzednim raporcie). Z 12 różniących się dowodów 8 ma wyłącznie zmiany redakcyjne/kwalifikowanie celu bez zmiany matematyki; 4 wymagają odczytu zmienionej argumentacji (1,3 — przeniesienie dowodu do kanonicznego właściciela, 8,13 — także nowe przejścia). 3 identyczne bajtowo. Rozliczenie:
| Dowód | Klasyfikacja i kontrola | R3 | S3 |
|---:|---|---|---|
| 1 | Promień z AM1, pochodna z AM2, obraz i włókna zachowane; warunki spełnione | PASS | PASS |
| 2 | Szeregi i wzory dodawania bez zmian matematyki, odsyłacze potwierdzone | PASS | PASS |
| 3 | Reguła ilorazu: otwartość zbioru niezerowości, pochodne, liczniki 1,-1,1,-1 | PASS | PASS |
| 4 | Konstrukcja Arg; dwa odsyłacze rzeczywiste zamiast numerów, bez zmian argumentu | PASS | PASS |
| 5 | Doprecyzowanie h∈C bez zera; iloraz i limit bez zmiany | PASS | PASS |
| 6 | Identyczny; przesunięcie gałęzi i argument spójności | PASS | PASS |
| 7 | Granice arctan i log z potwierdzonych miejsc AM1; rachunek zachowany | PASS | PASS |
| 8 | Reguła złożenia, przesunięcie L, osobny dowolny z≠0, oba kierunki niezależności wartości; poprawne | PASS | PASS |
| 9 | Identyczny; klasy modulo q, nowe sformułowanie q całkowite dodatnie zgodne | PASS | PASS |
| 10 | Brak globalnego pierwiastka; nowy cel pierwiastków jedności poprawny | PASS | PASS |
| 11 | Równania kwadratowe; nowy cel pierwiastków obejmuje v=0 | PASS | PASS |
| 12 | Identyczny; naturalne dziedziny ilorazów i pominięte wartości | PASS | PASS |
| 13 | Jawne Re Q>0, poprawne argumenty log na B i wykładnicze różnic log; pochodne zachowane | PASS | PASS |
| 14 | Jawne x,y,a,b∈R; otwartość i geometria E,F zgodne, bez zmiany dowodu | PASS | PASS |
| 15 | Rzeczywista arcosh: odsyłacz do aktualnego wzoru poprawny | PASS | PASS |

Cztery zmienione argumentacje po pierwszym czystym odczycie 4/4; dla pozostałych 11 dowodów zachowano udokumentowaną historyczną stabilizację 2/2 w zakresie równoważności matematycznej, bez odtwarzania historycznych rachunków. Nie oznacza to nowego sceptycznego odbioru.

## Sformułowania i kontekst

Odczyt wszystkich 21 formalnych jednostek teorii (bez dowodów), z numeracją poprzedniego raportu: 1,3,4,6,9,10,12,14,17,20,21,24,25,27,29,31,33,36,39,41 — R3 PASS, S3 PASS w tym odczycie. Sprawdzono w szczególności niezależność definicji potęgi od wyboru w, dodatniość q i przypadek α=0, jawne kwantyfikatory gałęzi, zakresy E i F oraz rzeczywiste ograniczenia A,V,H,T; argument Q²=v, Re Q>0 i holomorficzność w kontekście przed 33 są poprawne. Kontekst początkowy, rozwiązania równania wykładniczego, D, definicja gałęzi odwrotnej, Q — R3/S3 PASS.

Jednostka 35 (uwaga po lokalnych gałęziach): R3/S3 defekt wejścia. Oznaczenie A było już przypisane funkcji o dziedzinie B, a w hipotetycznym argumencie użyto A(1), A'(1) bez ustanowienia nowej funkcji na otoczeniu 1. Poprawiono: jawne pary (f,z0), otwarte W zawierające z0, hipotetyczna gałąź J:W→C; wspólny rachunek kwadratu f' dla sin, cos, sinh, cosh daje f'(J(z0))=0 we wszystkich ośmiu przypadkach, sprzecznie z pochodną f∘J=id. Uwaga zmieniona, wymaga odrębnego punktowego pierwszego czystego odczytu, następnie 2+1; nie zeruje odczytu pozostałej teorii.

Przykłady: 8,16 zachowane bajtowo, 23 ma doprecyzowanie zakresu i nowy kwalifikowany odsyłacz bez zmiany rachunku; nie przeprowadzano teraz odrębnego odbioru 1+1. Rysunki identyczne, brak nowego PDF. Wszystkie 21 etykiet i odsyłacze (20 lokalnych, 29 kwalifikowanych) zachowane w poprawce uwagi; środowiska zbilansowane. Pierwszy odczyt teorii: 20/21 sformułowań/uwag czystych, 4/4 zmienionych dowodów czystych, 11/11 zachowanych historycznie. Nie nadawano formalnego DK-01/E3/DG-01; nie uruchamiano CI, nie zmieniano aktywnego katalogu, rejestrów i ITER6. Nie wykonano globalnego resolvera ani kontroli archiwalnych aliasów.

Następnie: punktowe czyste domknięcie jednostki 35 na aktualnym blobie, potem drugi niezależny odczyt zmienionej teorii i odbiór przykładów z wykorzystaniem dowodów historycznych. Przydział wyłącznie AZ1-03, szkic nieaktywny.
