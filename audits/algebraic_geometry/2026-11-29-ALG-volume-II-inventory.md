# GA / ALG — inwentaryzacja przed rozbudową tomu II (2026-11-29)

Baza: `6d2ed1279039600ea5b61852811bba4b2af61747`, gałąź biblioteka-matematyczna-iteracja-6. Plan: [26 XI](../../docs/pl/plan_geometrii_algebraicznej.md). Rejestr audytów: [STATUS](STATUS.md). Niniejsza inwentaryzacja opiera się na odczytanych nagłówkach sekcji i środowisk twierdzeń rozdziałów 04–10 oraz pliku książki, nie jest ponownym pełnym audytem dowodów. Zachować stabilny tom I (00–10) i etykiety; nie kopiować rozdziałów.

## Pokrycie i decyzje dla tomu II

| Rozdział planowany | Istniejące pokrycie | Nowy zakres / granica |
| --- | --- | --- |
| 11 — Schematy | ALG-04: sekcje sec:spek-snop, def:O-Spec, lokalizacja, snop strukturalny i schemat afiniczny; ALG-05: sec:ga5-schematy | Sklejanie dowolnych schematów z warunkiem kocyklu i dowodem jednoznaczności, otwarte podschematy, punkty generyczne, redukcja, składowe nierozkładalne, całkowitość, lokalna/globalna noetherowskość, quasi-zwartość. Nie odtwarzać konstrukcji Spec ani aksjomatów snopa. |
| 12 — Morfizmy | ALG-05: def:ga5-morfizm, morfizmy afiniczne, iloczyn włóknisty, zanurzenia zamknięte, gładkość, właściwość, rzutowość, płaska zmiana bazy | Pełna teoria diagonalnej, rozdzieloności, quasi-rozdzieloności, własności lokalnych, skończoności, skończonej prezentacji, płaskości, nierozgałęzienia, étale, kryteriów waluacyjnych i stabilności względem zmiany bazy. Wykorzystać istniejące dowody, jasno oznaczyć cytowane twierdzenia. |
| 13 — Snopy modułów | ALG-04: sec:snopy, moduły, snopy modułów, wiązki liniowe; ALG-09: snopy koherentne i GAGA | Równoważność kategorii modułów i snopów quasi-koherentnych na afinicznym schemacie, koherencja (z warunkami noetherowskości), pullback/pushforward, własności lokalne i wiązki wyższej rangi. |
| 14 — Kohomologia | ALG-04: kompleks Čecha, rachunki afiniczne i na P1, dualność Serre'a dla krzywych; ALG-07: Riemann–Roch; ALG-09–10: GAGA, Hodge | Funktory pochodne, twierdzenie o znikaniu na schematach afinicznych, porównanie Čecha z kohomologią snopów przy jawnych hipotezach, twierdzenia Serre'a, wyższe obrazy proste, kohomologiczna zmiana bazy i uogólnienie dualności. Nie powtarzać rachunku P1. |
| 15 — Dywizory i Picard | ALG-04: dywizory Weila na gładkich krzywych, snopy dywizorów; ALG-05: efektywne dywizory Cartiera; ALG-06–08: przecięcia i klasy numeryczne | Porównanie Weil–Cartier na schematach normalnych i lokalnie faktorialnych, grupa klas, Picard, obfitość, przykłady niecartierowskie. |
| 16 — Proj | ALG-05: sec:ga5-proj, st:ga5-proj-charts; ALG-02: geometria rzutowa | Relatywny Proj, snopy skręcone, zanurzenia przez wiązki liniowe, wielomian Hilberta i jego interpretacja. |
| 17 — Geometria lokalna | ALG-03–05: osobliwości, lokalizacja, wymiar Krulla, normalizacja, ideały prymarne | Głębokość, ciągi regularne, pierścienie Cohen–Macaulaya i Gorensteina, kryteria Serre'a; odsyłacze do algebry abstrakcyjnej. |
| 18 — Rodziny | ALG-04: płaskość modułów; ALG-05: włókna i zmiana bazy; ALG-10: osobliwości w rodzinach | Płaskie rodziny, kryteria płaskości, stałość wielomianu Hilberta (hipotezy), degeneracje, deformacje pierwszego rzędu. |
| 19 — Odmiany abelowe | ALG-04: krzywe eliptyczne | Ogólne odmiany abelowe, jakobiany, izogenie, polaryzacje. |
| 20 — Grupy algebraiczne | ALG-04: prawo grupowe krzywej eliptycznej | Schematy grupowe, działania, grupy liniowe, reduktywność, przestrzenie jednorodne. |
| 21 — Geometria toryczna | ALG-06–08: powierzchnie i stożki krzywych (nie stanowią teorii torycznej) | Kraty, stożki wymierne wielościenne, wachlarze, sklejanie afinicznych odmian torycznych, dywizory, przykłady. |

## Pierwszy rozdział: ALG-11 — projekt szczegółowy

1. Przypomnienie języka Spec przez istniejące odsyłacze; schemat jako przestrzeń lokalnie pierścieniowana lokalnie izomorficzna z afiniczną. Otwarte podschematy.
2. Sklejanie przestrzeni lokalnie pierścieniowanych: dane U_ij, izomorfizmy, warunek kocyklu, konstrukcja ilorazu i snopa zgodnych sekcji; dowód własności uniwersalnej i jednoznaczności.
3. Dwa modele sklejania: P^1_k z dwiema mapami afinicznymi (t oraz 1/t), prosta z podwojonym początkiem; odnotować różnicę rozdzieloności, formalny dowód kryterium w ALG-12.
4. Punkty generyczne i specjalizacje: domknięcie punktu p to V(p); składowe nierozkładalne i ideały minimalne; istnienie i jednoznaczność punktu generycznego nierozkładalnego zbioru domkniętego.
5. Schemat zredukowany, redukcja, schemat nierozkładalny i całkowity; równoważność całkowitości z niepustością, zredukowaniem i nierozkładalnością; przykład k[e]/(e^2), porównanie z k.
6. Quasi-zwartość Spec, lokalna noetherowskość i noetherowskość; rozróżnić topologiczną noetherowskość od noetherowskości schematu. Przykłady Spec Z oraz nieskończonej sumy rozłącznej punktów.
7. Przegląd zależności i przejście do morfizmów.

Nowy rozdział ma otrzymać szczegółowe dowody, diagramy sklejania, przykłady i kontrprzykłady, unikalne etykiety. Przy integracji ustalić osobny plik tomu II, sposób odsyłania do tomu I i synchronizację źródeł monolitycznych, nie łamać regresji tomu I. Numeracja 11–21 pozostaje robocza do uzgodnienia zależności. Nie zmieniano istniejących źródeł ani nie uruchamiano kompilacji/CI; etap rozpoznania zakończony, ALG-11 jeszcze nie napisany.
