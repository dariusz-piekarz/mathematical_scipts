# LIE-12 — przygotowanie napraw R3/S3 i DG-01 (08.12.2026)

Przygotowanie na osobnej gałęzi od 526bf3289398d32693b030034201aee944b1f343. Aktywny przydział ITER6 pozostaje LIE-11; nie przejęto ani nie zmieniono odbioru 10–11. Nie scalać ani nie przenosić statusów bez uzgodnienia z LIE-owner. Źródło chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: c9685c4eb2db414904ff47174ca616fe0172ea20 → cb92b4e318eaf393fd96c5fc589f4d849db0611d. Porównanie historyczne AA-67: pięć raportów ch67_iteration_01–05, zgodność 136 wierszy poza komentarzem; historyczne regresje zachowane jako dowody historyczne, nie ponawiane.

## Odczyt naprawczy, nie stabilizacja

| Jednostka | R3 na wejściu | S3 na wejściu | Zakres przygotowanej korekty |
|---|---|---|---|
| Wstęp, kontekst i notacja | brak rozszerzenia kontekstu na moduły dowolnego wymiaru | historyczne numery, niejawne typy i indeksy | jawne działanie, przestrzeń wagowa, generowany podmoduł, algebraiczna suma prosta, przesuwanie wag |
| aa:tw:verma-universal i dowód | jednoznaczność pary, jawna konstrukcja mapy i rozkład wag | typ modułu i T/J, S_ij, wielostopnie, rekurencje | wyraźne kwantyfikatory, surjekcja, dowód jedynego izomorfizmu, odsyłacze |
| aa:lem:verma-simple-quotient i dowód | uzasadnienie projekcji, rozkładu, największego podmodułu | typ operatora i wielomianu, indeksy, przypadek zera | operator T_t, interpolacja na skończonym nośniku, suma podmodułów i jednoznaczność |
| aa:lem:verma-integrable i dowód | dobre określenie izomorfizmu, rozkład i indukcja Leibniza | typy Q, D, indeksy i wykładniki | pełna teza o przestrzeniach wagowych, wybór reprezentantów, dokładne indeksy, indukcje oraz przypadki zerowe |
| aa:lem:integrable-weight-symmetry i dowód | doprecyzowanie zastosowania klasyfikacji sl2 i przejścia do wagi | typ S, potęgi, identyczność operatorowa | jawny skończony moduł, przesuwanie wag, widma symetryczne, inwolucja |
| aa:tw:lie-highest-classification i dowód | doprecyzowanie zbioru klas, działania W i skończonej sumy | N, W, indeksy, klasy izomorfizmu | mapowanie ilorazów, wierność i skończoność W, siatka wielostopni, zastosowanie wcześniejszych wyników |
| aa:cor:verma-integrable-simple i dowód | główna argumentacja poprawna; doprecyzowanie homomorfizmów rzutów | generatory, indeksy, N i R | typy rzutów i niezależność składowych, maksymalność |
| aa:prz:verma-sl2 | historyczne rachunki poprawne; jawny podmoduł i iloraz | standardowa trójka, lambda, omega, klasy, indeksy | niezmienniczość ideału, baza ilorazu, przypadek m=0, odsyłacze |
| Zakończenie | przypadek reprezentacji zerowej | zakres sumy | suma skończona, suma pusta |

Zmiany są przygotowanymi korektami, nie czystym odczytem. Wszystkie sześć zmienionych dowodów 0/2+1, przykład 0/1+1, potwierdzenie DK-01 po korektach otwarte. Bez rozszerzenia tematyki, PBW i nowych przykładów.

## Kontrole statyczne
- 38 zmienionych miejsc (indeksy wierszy źródła wejściowego); 8/8 etykiet zachowanych w kolejności; 23/23 różnych celów ref jednoznacznie znalezionych; środowiska poprawnie zagnieżdżone.
- Odczytane źródła zależności: 01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a; 02 fcf00aa41c4eb011088e651b45d6ccfa54215125; 03 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e; 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 07 a8dbca79570b44f821b61bdb22aeb4be0500eb20; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994.
- Bez lokalnego checkoutu wykonawczego, P2, CI, aktualizacji manifestu i oględzin PDF. Formalne rejestry i inwentaryzacja ITER6 niezmienione. Blokada manifestu AA-01–04 utrzymuje się na wejściowym refie. Następnie uzgodnienie przydziału 12, porównanie aktualnego HEAD i zależności, integracja wyłącznie po uzgodnieniu, pierwsza stabilizacja zmienionego zakresu.
