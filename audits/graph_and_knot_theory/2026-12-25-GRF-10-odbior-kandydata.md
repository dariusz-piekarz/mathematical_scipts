# GRF-10 — ogólna teoria kolorowań grafów

Bazowy GW-10 `ec5f27cc45d35582af09d62a7b8271ae1463b58d`; GRF-10 `004402d31bffd3da7346b96caa25271cdf04a229`. Fragment TGRF-05 planarność `cae3bd6a91f039923f1d021685ed7269205ac439` (linie 1–1537), fragment TGRF-05 kolorowania planarne `e59d7f1978b726720895d397a67b957f9b945b39` (linie 1538–1540, 1562–1759 oraz 2329–2343). Oba zachowane dokładnie; stary aktywny GW-10 bez zmian.

| Zakres | Dowody | Przykłady | TikZ | Etykiety |
|---|---:|---:|---:|---:|
| Bazowy GW-10 | 29 | 5 | 2 | 41 |
| GRF-10 | 8 | 3 | 1 | 20 |
| TGRF-05 planarność | 16 | 2 | 0 | 18 |
| TGRF-05 kolorowania planarne | 5 | 0 | 1 | 5 |

Zachowano wszystkie 10 definicji, 11 twierdzeń, 4 stwierdzenia, 11 lematów, 2 wnioski, wszystkie dowody i przykłady dokładnie tekstowo. Dwie nowe etykiety organizacyjne `ch:grf-coloring` i `sec:grf-vertex-coloring`. W GRF-10 pozostają definicja kolorowania i liczby chromatycznej, algorytm zachłanny, twierdzenie Brooksa, kolorowania liniowe, twierdzenia Kőniga i Vizinga oraz kolorowania listowe i twierdzenie o zdegenerowaniu. Dla TGRF-05 pozostają planarność, pełny dowód twierdzenia Kuratowskiego, twierdzenie Wagnera, grafy zewnętrznie planarne, dowody pięciokolorowalności i trzykolorowalności grafów zewnętrznie planarnych, a także wniosek o listowych kolorowaniach tych klas. Twierdzenie o czterech kolorach pozostaje uczciwie przywołanym wynikiem zewnętrznym.

## Odczyty delty M/DG-01/R3/S3/E3

Pierwszy odczyt: definicja kolorowania preceduje całą teorię ogólną po rozdzieleniu. Dowód Brooksa ma zachowane wcześniejsze twierdzenie o drzewie bloków w GRF-05; graf liniowy z GRF-01 oraz skojarzenia GRF-06 pozostają wcześniejszymi zależnościami dla kolorowania krawędzi. Wybieralność listowa pozostaje w GRF-10, wniosek o grafach planarnych ma w TGRF-05 obie wcześniejsze przesłanki o małych stopniach. Ogólne definicje minora i subdywizji zachowane obecnie w fragmencie planarnym; przy GRF-13/14 rozliczyć właściciela, nie tworzyć powtórki.

Drugi odczyt: po wydzieleniu nie pozostał żaden lokalny odsyłacz do planarnych etykiet w GRF-10. Jedyny odsyłacz z zakończenia do rozdziału klas grafów zmieniono na kwalifikowany `GW-52::ch:gw-graph-classes` (uczciwy aktywny cel do czasu migracji GRF-13). R3/S3: wszystkie hipotezy dowodów Brooksa/Kőniga/Vizinga i kolorowań listowych identyczne; wstęp jedynie opisuje rozdzielenie. E3: wszystkie 5 przykładów zachowane i rozliczone, bez nowych przykładów lub całek. Nie ponawiano odbioru niezmienionych dowodów.

## Techniczny odbiór i podgląd dziesięciu rozdziałów

Test `grf/test_grf10_split.py`: wszystkie środowiska zachowane i 41 etykiet plus dwie nowe, 3/3 rejestracji HTML rozliczone na TGRF-05 (gw_10_minor.html i gw_10_kuratowski.html w części planarności, gw_coloring.html przy twierdzeniu o pięciu kolorach). 199 etykiet podglądu GRF-01–10, bez duplikatów, wszystkie lokalne odsyłacze rozwiązane; cel GW-52 istnieje. Bramki językowe 0 naruszeń.

Izolowany PDF 93 strony, SHA-256 `736d5f259ce55d9e52523c677e1da15ff19fc069f2ed0968d959359e9dc8bea8`, log bez przepełnień i błędów odsyłaczy/anchorów. Spis treści i wszystkie nowe strony 88–93 przejrzane, rysunek wachlarza bez kolizji. Odbiór merytoryczny migracji i techniczny kandydata PASS. PDF kontrolny dziesięciu rozdziałów, nie wydanie produkcyjne.
