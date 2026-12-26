# AP-05 — pełny audyt naprawczy, partia 3

AP-owner; zakres wyłącznie nieaktywny szkic na ap-05-inactive-draft-2026-12-12. AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan 3002db4c1755fcaffeca7fcfd1bfc06476449317. Wejście d35b4481690d6290f143ff65e08429d9fae9e21d, wynik 8a4f881ac7ab0caa52d9d5620815ed098635ccf1 (commit cec4123c8ed5a01e0e0d514f5451164a70981040). Odczyt wszystkich 4 sekcji, 8 dowodów, 1 historycznego przykładu i tekstu ciągłego. 19 miejsc edycji (nie 19 niezależnych jednostek). Brak nowej stabilizacji.

## Jednostki i kryteria na wejściu

R3/S3 osobno; PASS oznacza ocenę w tym odczycie, nie status formalny. Defekt naprawiony wymaga kolejnego odczytu na wyniku, nie automatycznego PASS. Zakresy wierszy odnoszą się do nowego bloba.

| Jednostka / wiersze | R3 | S3 | Uzasadnienie, naprawa |
|---|---|---|---|
| 9–25 kontekst | defekt | defekt | A: pierścień zerowy, moduły unitarne, indeksowane rodziny |
| ap:def:finite-presentation | PASS | defekt | B: jawne homomorfizmy i moduł zerowy |
| 40–62 macierz prezentacji | PASS | defekt | C: ustalenie prezentacji, współrzędne, identyfikacja z homomorfizmem |
| 63–70 kontekst noetherowski | PASS | defekt | D: odsyłacze do definicji AP-03 |
| aa:tw:noether-finite-presentation | PASS | PASS | zachowany dowód; jądro jest podmodułem R^r, R noetherowski, lemat AP-03 obejmuje r=0; zmieniony odsyłacz rozliczony lokalnie |
| aa:prz:noether-finite-presentation-z6 | PASS | PASS | bez ponawiania rachunku; dopisek o dokładności podaje oba wymagania, niewolność wynika z zerowania przez 6 w M, a nie w Z; zachowano historyczne odbiory |
| 119–151 wyznaczniki | defekt | defekt | E: jawne uogólnienie definicji i własności nad pierścieniem; nie używać twierdzeń AL-06 o ciałach bez sprawdzenia hipotez; naprzemienność przez parowanie składników także przy 1+1=0 |
| ap:def:determinantal-ideals | PASS | defekt | F/G: podmacierz i minor przed użyciem, indeksy, puste wymiary |
| ap:lem:minor-chain | defekt | PASS | H: brakowało uzasadnienia rozwinięcia Laplace'a nad pierścieniem; grupowanie według pierwszej wartości permutacji i znak |
| ap:lem:minor-product | PASS | defekt | I/J: typ wiersza, zakres indeksu i sumowania; k>b daje zero, k<=0 daje R; grupowanie permutacji poprawne |
| ap:cor:minor-invariant | PASS | defekt | K: grupa, jednostka, odwrotność i rozmiar zerowy; oba zawierania przez lemat o iloczynie |
| 286–289 motywacja zmiany | PASS | PASS | dotyczy ustalonej surjekcji, nie dowolnych równoważności macierzy |
| ap:lem:minor-fixed-surjection | PASS | defekt | L/M: typ M i homomorfizmu, kolumny iloczynu, oba kierunki; także s=0 lub u=0 |
| ap:lem:minor-identity-block | PASS | PASS | q<=0, k<=0<q, k>min(r,s), dodatni dopuszczalny k; d!=e zeruje składniki; d=e daje iloczyn bloków, d<=t, malejące D; brak błędu |
| ap:lem:minor-add-generators | defekt | defekt | N/O/P: typy, identyfikacja sumy prostej, liniowość p_C, odwrotność U; oba zawierania jądra/obrazu poprawne |
| ap:thm:fitting-independence | PASS | defekt | Q/R: jawna konstrukcja E i typy argumentów pi; wspólna surjekcja, permutacja P, oba stabilizujące indeksy r+u-i; wszystkie lematy obejmują puste wymiary |
| ap:def:fitting-ideals | PASS | PASS | definicja po dowodzie niezależności, i>=0, R ustalony |
| 529–541 własności w tekście | PASS | defekt | S: jawnie ustalona prezentacja, łańcuch, M=0, s=0, s=r (także r=0) |

18 zakresów; R3: 4 defekty, S3: 12 defektów (wspólne liczone osobno). Wszystkie zgłoszenia objęte zmianami A–S. Nie wykryto fałszywej tezy w rdzeniu; uzupełniono także uzasadnienia konieczne dla prawdziwości dowodu w zadanym ogólnym kontekście.

## Zależności i ochrona historii

AA-13 ca00bd4408ffab1bc6a388b72d408a49b68c25e4; zachowany cały blok twierdzenia, proof i przykładu znakowo identyczny. Historyczny odbiór b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76 (M/E wpisy in_progress/E2 po migracji), raporty 05.12 i 09.12 oraz mapa AP-05 partia 1. W bieżącym odczycie sprawdzono zmianę zależności do AP-03 i dopisek przykładu, nie powtórzono historycznych rachunków. Nie nadawać formalnego E3/DG-01 dla AP-05 ani przenosić statusu całego AA-13. AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07; AA-17 23424638c09ec72769121d685ce96903039d85da; AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9; AL-06 f2365d6008aaa8954edd5170d0934cf9e7ba8b5c. AL-06 zakłada ciało, dlatego w AP-05 jawnie uzasadniono własności wyznacznika nad pierścieniem. Nie uruchomiono pełnego resolvera ani kompilacji.

## Wynik i następny krok

542 wiersze, 8 proof, 13 etykiet zachowanych, 1 historyczny przykład; 12 lokalnych ref i 7 atlasref, cele fizyczne istnieją. Kontrola zagnieżdżenia środowisk i etykiet przeszła, brak nowych przykładów. Brak pełnego checkoutu i wykonania walidatorów/CI/PDF. Audyt naprawczy pełnego szkicu wykonany, 0/2 czystych stabilizacji nowego materiału, sceptyczny odbiór otwarty. Następnie pierwsza pełna czysta stabilizacja 7 nowych dowodów i pozostałych nowych jednostek, z kontrolą wszystkich zmienionych zakresów i zależności; zachować wcześniejsze odbiory AA-13. Bez aktywacji i zmian czterech rejestrów aktywnego katalogu; osobna integracja AP-01–04 pozostaje otwarta.
