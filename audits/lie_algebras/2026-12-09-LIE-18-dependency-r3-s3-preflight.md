# LIE-18 — wznowienie po naprawie regresji AA: zależności i preflight R3/S3 (09.12.2026)

Szkic drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex, blob 345bb948899fe7f5afeb6530775abd174b14824d, zgodny z merytorycznym odbiorem 2+1 teorii (9 dowodów) i 1+1 przykładów (2). Raport 2026-12-08-LIE-18-skeptical-theory-review.md. Na polecenie użytkownika wracamy do 18 i kolejnych rozdziałów planu po naprawie regresji AA. Wspólny CI 48289634170 zaliczył regresje i manifesty; kompilacja/PDF jeszcze otwarte.

## Aktualne zastosowania zależności (8/8)
Wszystkie osiem blobów zmieniło się względem raportu z 08.12.2026; sprawdzono tylko rzeczywiste użycia i aktualne wypowiedzi.
| Zależność | Aktualny blob | Uzgodnione zastosowania |
|---|---|---|
| LIE-02 | 185d0df723aa0fea74bfe9782bbe824f105e7e2c | Alternujący nawias, Jacobi, algebra komutatorowa i reprezentacja nad dowolnym K; Heisenberg char. zero z relacjami x,y,z zgodnymi z przykładem. |
| LIE-05 | b5b68e3ded6467214fa4012decc77bc2fb960f02 | aa:tw:root-dim-reduced, jednowymiarowość przestrzeni korzeniowych, hipotezy ostatniej sekcji. |
| LIE-06 | 503dadfefe755b62e34237a834c4329ce44ce1f1 | aa:tw:lie-triangular-decomposition, aa:tw:lie-simple-generators, aa:lem:lie-simple-root-basis; te same hipotezy, n±, b⁺, generatory e_i i baza h_i. |
| LIE-12 | 9bc75d67cb910f72920df49aa20a638275be8075 | aa:tw:verma-universal: dowolny funkcjonał lambda, cykliczny moduł docelowy; indukowany moduł jest cykliczny i spełnia relacje. |
| LIE-17 | e568b6d885c1c6ec65603f7f79d3b70ffd549618 | aa:def:kostant-partition, dziedzina P, rodziny krotności korzeni; poza P rozliczenie osobno, nie rozszerzać definicji. |
| AL-10 | f85a9195b0ac27177a3a4b3bb1a003cd969b7b8d | thm:lin10-wielokrotny, skończona liczba czynników o dowolnych wymiarach; przestrzeń docelowa K i wieloliniowość funkcjonału współrzędnościowego. |
| AL-11 | 569958d13750da3a2c9b71d2fb2a898e44127988 | def:lin11-tensorowa, thm:lin11-tensorowa-uniwersalna, def:lin11-symetryczna, thm:lin11-sym-baza, thm:lin11-sym-uniwersalna. Skończony wymiar w twierdzeniu o bazie symetrycznej stosowany wyłącznie do skończonego nośnika; uniwersalność bez ograniczenia wymiaru. |
| AA-18 | e7569717f17b0b5c40307406b5f783a444989aa4 | aa:tw:tensor-universal, prawy i lewy moduł nad niekoniecznie przemiennym pierścieniem; grupa abelowa i zbilansowanie, osobna konstrukcja działania K i U(g). |

17 różnych zewnętrznych celów i 8 wewnętrznych (25 łącznie). Nie stwierdzono zmiany hipotez podważającej użycie; nie ponawiano rachunków ani pełnych audytów. Historyczne dowody przypisane do wcześniejszych blobów pozostają w archiwalnym raporcie.

## R3/S3 — zakres koniecznych doprecyzowań przed integracją
Odczyt szkicu wykazał, że wcześniejsze odbiory merytoryczne nie zawierają jawnego bilansu DK-01 według aktualnego standardu. Nie awansujemy szkicu. Do lokalnej naprawy i sprawdzenia:
- 5–9, konstrukcja T/I (12–26), własność uniwersalna (29–45), odpowiedniość modułów (48–60): zakres pola i wymiaru, wszystkie typy map i argumentów, całkowite indeksy, V/W jako moduły nad K.
- PBW (65–128), zanurzenie (131–136): typ funkcjonałów współrzędnościowych, pozycji i liter, skończony nośnik, słowo puste, N i konteksty L/R, kwantyfikatory; zachować indukcję i argument Jacobiego w dowolnej charakterystyce.
- Filtracja (141–152) i gr (155–166): odróżnić mapę ilorazową q od indeksu q, typ podprzestrzeni i ilorazów nad K, zakres indeksów, argumenty mnożenia, stopień zero, domeny homomorfizmów. 
- Konwencja 170 i oba przykłady (173–192): stosować zanurzenie do każdej rozważanej algebry, jawnie wymagać niezależności x,y w przykładzie dwuwymiarowym (R3/S3); ustalić U=U(n3) w przykładzie Heisenberga, stopień filtracji i wykładniki. Zachować rachunki.
- 196–198, definicja indukcji (201–217), izomorfizm PBW (220–235), uniwersalność (238–249): typy baz i ich indeksów, skończony nośnik współrzędnych, prawa/lewa struktura modułu, typ argumentów tensorów i map, jawna postać restrykcji homomorfizmu.
- 253–258, moduł Verma (261–276), baza wagowa (279–294), krotności (296): h* jako Hom_K(h,K), lokalna baza korzeni, indeksy i typy generatorów, odróżnienie generatora K_lambda i M(lambda), domena P funkcji partycji i przestrzeń wagowa, jawny zakres kwantyfikatorów.

Zachowano szkic bez zmian i wcześniejsze odbiory w niezmienionym zakresie. Nie przypisujemy pełnego PASS R3/S3 przed naprawą i lokalnym odczytem; nie nadano E3/DG-01 ani nie aktywowano rozdziału. Następnie naprawy kompletności, rozliczenie DK-01, integracja LIE-18 z katalogiem/manifestem/importami AA/AL, właściwy odbiór techniczny. LIE-19: kohomologia Chevalleya–Eilenberga, potem 20 itd. wg planu.
