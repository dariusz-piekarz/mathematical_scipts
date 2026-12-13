# AP-13 — domknięcie lokalnego DK-01 i mapa migracyjna, partia 03

Odczyt napraw 02 na 5c3d7c4f2eefcdfbfd3a2d4653b5a0c0fa328f0b; lokalne doprecyzowania kontekstu i dowodów w 0d5394c3aeefec522f89e3341b24a0fd6e573a3f, blob 6f94b4be566c2eaeb61267d2771c7e36b4518936. Odczyt po zapisie zmienionych zakresów: zgodnie z wyjątkiem AGENTS §5.1, bez ponawiania historycznych audytów ALG-16.

| Zakres | R3 | S3 | Dowód lokalnego odbioru |
|---|---|---|---|
| Kontekst gradacji | PASS | PASS | Rozkład prosty, typy indeksów, gradacje podmodułu i ilorazu: suma prosta w ilorazie z jednorodności L, działanie i przesunięcie zachowują stopnie. |
| ga:def:proj-saturated-ideal | PASS | PASS | Kolony są ideałami, potęgi maleją, kolony rosną; rozkład jednorodny daje przynależność wszystkich składowych, suma mnogościowa zawiera I. Obejmuje m=0 oraz S_+=0. |
| ga:def:proj-hilbert-function | PASS | PASS | A_j=0 dla j<0 przed użyciem; jednorodne generatory i przesunięcia zapewniają ograniczenie z dołu oraz skończoność wymiaru, formalny szereg Laurenta. |
| ga:thm:proj-hilbert-series | PASS | PASS | Na czas indukcji A ma q zmiennych, q=0 ma skończony wymiar, K i C są skończenie generowanymi modułami nad A/(z), dokładność oraz przesunięcie -1 daje mianownik q. Wniosek Hilberta dla wielu zmiennych zweryfikowany w AP-03. |
| ga:lem:proj-graded-prime-filtration | PASS | PASS | Anihilator jednorodny, maksymalność w rodzinie anihilatorów jednorodnych elementów, pierwszość z najniższych stopni; izomorfizm cyklicznego modułu, przeciwobrazy i ilorazy stopnia zero; ACC z AP-03. |
| ga:lem:proj-graded-noether-normalization | PASS | PASS | Podalgebra S' ma s-1 generatorów stopnia jeden, stopień zero k, algebraiczna niezależność pozostaje w S; skończoność modułowa przechodzi przez B. |

Pozostałe 5 jednostek zachowuje PASS z partii 02: definicja i generowanie Veronese'a, wielomian Hilberta, addytywność, przykład hiperpowierzchni. Doprecyzowany kontekst nie zmienia ich hipotez. Bilans 10/10 przejętych jednostek R3 oraz 10/10 S3, dodatkowo wprowadzający kontekst. 6 historycznych dowodów, 1 historyczny przykład; nowy kontekst stanowi uściślenie używanych wcześniej struktur, bez nowych twierdzeń. Nie przyznano formalnego E3/DG-01 na nieaktywnym szkicu; technika otwarta.

## Zależności i scalenie AP-12

PR #44 scalony, merge d7562040b4159f1dc9e9eff4a8aae68cc9aa2031; wszystkie 6 workflow success. Pięć wspólnych rejestrów i katalogów zmienionych przez obie gałęzie porównano per id książki względem 9baa4b4: AP/DA i AZ I rozłączne. AP-12 na ITER6 ma właściwy blob 69bd7e6e8c49d3ebfa6166620f2310fed44ac02f. AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9; ALG-16 9a550408185710ac8361c158683d2cd7cbcfe3c4. Na przypiętym merge potwierdzono 6/6 fizycznych wystąpień odsyłaczy szkicu (5 kwalifikowanych, 1 lokalne; nie wykonano resolvera). Przykład AP-13 odsyła do geometrycznej stożkowej ALG-16, która korzysta z lematu Veronese'a AP-13, nie z przykładu hiperpowierzchni; brak cyklu dowodowego w tej parze.

## Projekt migracji

Donor ALG-16: 73 etykiety, przeniesienie 10 etykiet jednostek, 63 zachować w ALG-16. Granice według źródła 9a55040: 290–301, 362–381, 434–449, 666–837 (wyłącznie jednostki i dowody), 993–1022, 1176–1224. Zachować sekcję 648–665 albo adaptować do przypomnienia z AP-13; jej etykieta pozostaje w ALG. Zachować przykład 839–862 o nasyceniu, poprzedni przykład stożkowej oraz wszystkie geometryczne twierdzenia, w tym 1024 i 1225. Zastąpić usunięte definicje jawnymi przypomnieniami/odsyłaczami przed pierwszym dalszym użyciem, uwzględnić nieetykietowane odwołania do P_M, h_M, addytywności, przesunięć i S^(d).

Jawne odwołania na migawce merge:
- ALG-16 598,1057,1142,1240,1437: 5 pozostających lokalnych -> kwalifikowane AP-13 z zachowaniem etykiety.
- ALG-16 738: przeniesiony dowód -> lokalny ref w AP-13, zachowany.
- ALG-17 (257c3866d21f16ccfe49d2858435dc97717d8c5e) 561 oraz ALG-18 (9a1303d5795b1211279f6f327da18776f2b2b74d) 376: kwalifikowane odwołania do ga:thm:proj-hilbert-polynomial -> AP-13.
- Zaprojektować 10 bezpośrednich aliasów ALG-16::etykieta -> AP-13::ta sama etykieta i rozliczyć istniejące aliasy, importerów oraz globalne wystąpienia; wymaga wykonawczego resolvera po aktywacji.

Nie modyfikowano aktywnego ALG ani wspólnych rejestrów AP-13. Następnie przygotować nieaktywny preview ALG-16 z zachowaniem 63 etykiet, porównać wszystkie pozostałe dowody i kontekst, uzgodnić przekazanie właścicielskie, atomowo aktywować AP-13 na aktualnej ITER6. Bez powtarzania odebranej matematyki.
