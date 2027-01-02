# AA-01–04 — drugi odczyt teorii i sceptyczny odczyt przykładów (08.12.2026)

Właściciel AA-DK01-R3S3-2026-12-08. Przypięty ref 3a555d79da1e8e1dbe3212d86fedc06895f4d27b; plan wejściowy blob 3f2a945f28cd5455262cb9f59511cce619910e4b. Bloby AA-01 21bcc5baacf3af094ee75e096a953b20a2dea58a; AA-02 50cb4f453721f588503084c72d64950b993125f8; AA-03 11b4178f0c6a9959a97d7f23799c1a45c0f58a95; AA-04 bebfe7c0369f575e42a8debdc364ed403b4d573a. Zgodne z poprzednim czystym odczytem.

Mapowanie dotyczy 27 rozłącznych jednostek zmienionych (17 teorii, 10 przykładów), w tym istotnego tekstu ciągłego. Nie jest pełną mapą rozdziałów ani manifestem P2. Jednostki zależne od zmian, ale niezmienione tekstowo, są odnotowane osobno. Porównano dokładne ciągi wierszy z refem 44a8325065dd67480d7dc83308131caf61981e76 (wejście pierwszego odczytu): 19/27 identycznych, 8 zmienionych; dla zmienionych użyto poprzedniego czystego odczytu na aktualnych blobach. Historyczne raporty: 04476a435970e471f6cf51a9ee30e04be2e45013, 8bd60358ecb525a7dee6a8ff651b4fe88f933cc0. Kontekst klas reszt uzgodniony w drugim z nich. Nie wykonano CLI audit_evidence_preservation.

T = teoria, E = przykład. R3/S3 PASS oznacza lokalny wynik obecnego odczytu; faza T2/E+1 oznacza udokumentowany kolejny odczyt lokalny, nie formalne zamknięcie DG-01/E3. Jeżeli wcześniejszy odczyt nie obejmował istotnej treści całej jednostki, obecny odczyt liczy się jako pierwszy. Sam tytuł środowiska nie jest dodatkową jednostką semantyczną.

| Jednostka | Wiersze aktualne | Typ | R3 | S3 | Faza | Uzasadnienie |
|---|---|---|---|---|---|---|
| AA01-T01 składanie funkcji | 14–18 | T | PASS | PASS | T2 | Dziedziny i przeciwdziedziny kompatybilne, kolejność i argument jawne. |
| aa:prz:monoidy | 29–51 | E | PASS | PASS | E+1 | Zbiór jednoelementowy ma tylko identyczność; przy dwóch punktach funkcja stała nieodwracalna. Nie użyto pojęcia grupy przed definicją. |
| aa:lem:jedynka-odwrotnosc | 70–104 | T | PASS | PASS | T2 | Sprawdzono stronę mnożenia w obu równaniach i jednoznaczność z odpowiedniej skracalności. |
| AA01-T02 grupa permutacji | 183–191 | T | PASS | PASS | T2 | n,k całkowite, parami różne argumenty, cykl jest bijekcją; transpozycja zdefiniowana. |
| aa:lem:znak | 281–334 | T | PASS | PASS | T2 | Kontekst z 269–279; mnożenie z prawej zamienia sąsiednie pozycje, nie wartości. Sortowanie kończy się przez malejącą liczbę inwersji; n=1 daje pusty iloczyn. |
| aa:prz:d4 | 411–475 | E | PASS | PASS | E+1 | Odwrócenie porządku cyklicznego i trzy niewspółliniowe punkty uzasadniają relacje; cztery obroty i cztery odbicia rozróżnione. |
| aa:def:rzad-elementu | 561–570 | T | PASS | PASS | T2 | Skończona lub przeliczalna liczność podgrupy cyklicznej; poprzedni czysty odczyt 562–652 obejmował etykietę i całą treść definicji, bez samego tytułu. |
| AA01-T03 kongruencja i klasy | 572–588 | T | PASS | PASS | T2 | d dowolne dodatnie całkowite; równoważność, klasy i dodawanie niezależne od reprezentantów; d=1. |
| aa:tw:grupy-cykliczne | 624–652 | T | PASS | PASS | T2 | Użycie lematu 590–619 dla skończonego i nieskończonego rzędu; mapa dobrze określona, homomorfizm, bijekcja. |
| AA02-E01 rząd elementu i podgrupy | 195–209 | E | PASS | PASS | E+1 | Odróżniono brak elementu danego rzędu od niecykliczności podgrupy; nie twierdzi się, że brak elementu wynika wyłącznie z niecykliczności podgrupy. |
| AA02-T01 mnożenie klas | 230–246 | T | PASS | PASS | T2 | Oba reprezentanty dowolne; rozdzielność wobec dodawania; jedynka. Wcześniejsze ramy nie wymagają formalnej definicji pierścienia. |
| aa:def:jednostki | 248–257 | T | PASS | PASS | T2 | Typy n,a, ograniczenie mnożenia klas; niezależność gcd wykazana w następującym lemacie. |
| aa:lem:jednostki-grupa | 259–297 | T | PASS | PASS | T2 | Bézout daje zamknięcie, dowolna jednostka ma odwrotność w tym samym zbiorze. n=2 objęte bez wyjątku. |
| AA02-T02 uwaga Fermata | 388–396 | T | PASS | PASS | T2 | m≥2 i a całkowite. Kongruencja nie implikuje pierwszości, podany kontrprzykład wystarcza. |
| AA02-E02 wyznacznik | 459–471 | E | PASS | PASS | E+1 | K ciało, n dodatnie całkowite, grupa K× i mnożenie jawne, obraz przez diagonalną macierz. |
| aa:tw:izo-drugie | 684–710 | T | PASS | PASS | T2 | Normalność N w HN, jądro H∩N; mapa h(H∩N)↦hN wynika z pierwszego izomorfizmu. Nie zakłada się normalności H w G. |
| AA02-T03 sprzężenie, centrum, komutator | 789–798 | T | PASS | PASS | T1 | Wcześniejszy odczyt starego blobu 780–799 nie obejmował początku definicji 778–779. Obecnie odczytano całą treść; nie zaliczamy fikcyjnej drugiej stabilizacji. |
| aa:def:dzialanie | 13–24 | T | PASS | PASS | T2 | Typ G×X→X, lewy aksjomat i notacja G↷X. |
| aa:prz:akcja-c4-dwa-punkty | 90–126 | E | PASS | PASS | E+1 | u≠v, niezależność parzystości, homomorfizm do Sym(X), jądro i obraz orbity; rysunek zgodny z regułą. |
| AA03-E02 jądro sprzężenia | 397–413 | E | PASS | PASS | E1 | Wcześniejszy zakres 399–413 nie obejmował wprowadzenia w 398. Obecnie kompletny odczyt; sprzężenie jest automorfizmem, jądro to Z(G), faktoryzacja ma właściwy typ. Sceptyczny odbiór odroczyć. |
| AA03-E03 dwie grupy rzędu cztery | 501–515 | E | PASS | PASS | E+1 | Zachowanie rzędu przez izomorfizm w zapisie addytywnym, rozróżnienie zer i typów G₁,G₂. |
| aa:prz:cauchy-z6 | 131–158 | E | PASS | PASS | E+1 | Przesunięcie zachowuje sumę, p=2,3; działanie zgodne z Cauchym. Dane liczbowe bez zmian. |
| aa:lem:dwumian-p | 185–241 | T | PASS | PASS | T2 | Formalna zmienna i splot współczynników; redukcja w R, nie w zbiorze funkcji. Indukcja od a=0, m≥1 zapewnia współczynnik j=1, p∤m daje tezę. |
| AA04-E02 podziały S4 | 505–552 | E | PASS | PASS | E+1 | Działanie na nieuporządkowanych parach, stabilizator i jego sprzężenia; wcześniejszy 485–536 obejmował całą treść (bez samego tytułu 484). |
| AA04-E03 grupa afiniczna | 642–684 | E | PASS | PASS | E+1 | Działania klas i odwracalność 2^i, jednoznaczność parametrów, złożenie i odwrócenie; podgrupa translacji i sprzężenia. Zachowano wcześniejszy rachunek 21 bijekcji/441 złożeń. |
| AA04-T01 lokalne pojęcie grupy prostej | 686–689 | T | PASS | PASS | T2 | Nietrywialność, normalne podgrupy, stabilna etykieta właściciela AA-05. |
| aa:tw:30-not-simple | 691–722 | T | PASS | PASS | T2 | Zliczenie elementów różnych rzędów nie nakłada się, sprzeczność 44>30. |

Wynik obecnego odczytu: 17/17 teorii i 10/10 przykładów lokalnie R3/S3 PASS, bez nowych korekt. Na podstawie mapowania i wcześniejszych odczytów: 16/17 lokalnych T2, 1/17 T1 (AA02-T03); 9/10 lokalnych odbiorów E+1, 1/10 E1 (AA03-E02). To dowód odczytów wskazanej partii, a nie formalny odbiór rozdziałów. Otwarty sceptyczny odczyt całej zmienionej teorii; AA02-T03 najpierw T2, AA03-E02 E+1. Nie powtarzać zaakceptowanych lokalnych odczytów tylko dla wyrównania liczników.

Odczytane dodatkowe konteksty: AA-01 20–27,53–68,269–279,590–619,621–623; AA-02 225–229,299–314,644–682,800–831; AA-03 26–50,129–158. Definicja pustej półgrupy jest konsekwentna logicznie w AA-01, ale jej zgodność z konwencją biblioteki pozostaje do uzgodnienia. Nie zmieniano jej na podstawie samej preferencji.

Pełne pokrycie konstrukcji w pozostałych dowodach nadal otwarte. Nie wykonywano pełnego audytu poprawności dowodów historycznych, nie nadano E3/DG-01/DK-01, nie zmieniano źródeł TeX, manifestów ani formalnych rejestrów i nie zlecano dodatkowego CI. Kolejny krok: uzupełnić dwa brakujące odczyty, wykonać odrębny sceptyczny odbiór teorii z zachowaniem rozdzielności faz, następnie domknąć mapę pełnego DK-01.
