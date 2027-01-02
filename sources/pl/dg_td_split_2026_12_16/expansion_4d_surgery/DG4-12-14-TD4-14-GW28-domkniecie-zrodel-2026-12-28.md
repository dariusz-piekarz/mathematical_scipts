# Etap 75 — domknięcie migracji źródeł GW-28–30 (28.12.2026)

Zakres: GW-28, wiersze 427–935; wcześniejsze partie etapów 73–74 niezmienione. Odczyt na `948d4ebb2f2b6af65d8c706145b69365850c0c93`, baza zapisu `f2d45e5fd473e15b2e45569b592f66e0d17bfc7f`; zmiany między nimi dotyczą DT i jego CI, nie tego zakresu. Źródła przypięte do blobów:

- GW-28: `b3526526cf642ec40a86e81898cfd0966fd1a12b`
- GW-66: `a3214d07f7fd2b33b399576b10421cf2aaa3dd9e`
- TD4-09: `a7183f14aaf435700d835aa52e72806ca9bb0ac8`
- DG4-01: `b4c28ff54afab961687bfaf31506131e88229aa8`
- DG4-04: `aa6461568d24db81be71dd4a7bf3df2450680914`
- TD4-02: `8e0208cdc2e3977c3f03b096a503c8517d604293`
- DG4-09: `214853db7ec8f96df7630b11f3c8b6579ab46023`
- DG4-10: `4b6756d32bb6b300509fe003c2114d4735427bd9`
- DG4-11: `fbd2742de33841ac703856b5eab97f4465720710`
- TD4-12: `5eda9c6ff80081c57ac907264b216a9b190476b9`
- R36: `50020b7831c790ed449d2c007e639a1dc23206f6`
- DG4-13: `685e70d3edf35c972a129a31fbe4c4a5295bf888`
- DG4-15: `2ec3033a1a1b354fd6527549a392b4351e7e6489`
- TD4-17: `b797b54508854d00dcf1bba552c8ebacca8103f3`

## Właściciele i granice zakresu

| Właściciel | Etykiety GW-28 | Zakres |
| --- | --- | --- |
| DG4-12 | `sec:tg-sw-basic`, `thm:tg-sw-psc`, `thm:tg-sw-taubes` | klasy podstawowe wymiaru zero, znikanie przy dodatniej krzywiźnie skalarnej, twierdzenie Taubesa |
| DG4-14 | `sec:tg-sw-rb`, `thm:tg-sw-rbprinciple`, `prop:tg-sw-general-index-pairing`, `lem:tg-sw-c2-admissible-pairing` | kontrakcja wymierna i SW, formuła indeksowa i przykład E(4) |
| TD4-14 | `sec:tg-sw-exotic` | fragment o rozróżnianiu struktur gładkich, oryginalny TikZ |

DG4-12 odróżnia definicję klas podstawowych wymiaru zero od szerszego typu prostego w DG4-13. Twierdzenia Taubesa i o sprzężeniu struktur Spin^c przywołano jako wyniki zewnętrzne; dowód znikania wykorzystuje wcześniejsze kontrakty DG4-09–11. DG4-14 oddziela topologiczne dane kontrakcji (TD4-09) od twierdzenia Fintushela–Sterna i rachunku indeksowego. Nie duplikuje dowodów TD4-09 ani DG4-13/15. TD4-14 jest fragmentem do włączenia przy GW-34, nie pełnym rozdziałem. Dokładna przyszła trasa kontekstowego odsyłacza do GW-66: TG3-08 (kotwica `ch:gw66-open-books` unikatowa w historycznym GW-66, jeszcze nie w aktywnym właścicielu); bez zależności dowodowej i bez odbioru GW-66.

## Zmiana odsyłaczy DG4-13

Dotychczasowy blob `685e70d3edf35c972a129a31fbe4c4a5295bf888`, nowy `9f92ba7b3fc161502f76144b6429385f0f022bd5`. Zachowano wszystkie 18 etykiet i dowody; 10 zmian istniejących kwalifikowanych wystąpień oraz jeden nowy jawny odsyłacz do definicji struktury Spin^c. 14 pozostałych wystąpień bez zmian, bez ponownego odbioru.

- `GW-28::sec:tg-sw-equations` → `DG4-09::sec:tg-sw-equations`
- `GW-28::thm:tg-sw-dimension` → `DG4-09::thm:tg-sw-dimension`
- `GW-30::prop:tg-sw12-hom-orient` → `DG4-11::prop:tg-sw12-hom-orient`
- `GW-30::prop:tg-sw12-count` → `DG4-11::prop:tg-sw12-count`
- `GW-28::sec:tg-sw-basic` → `DG4-12::sec:tg-sw-basic`
- `GW-28::thm:tg-sw-taubes` → `DG4-12::thm:tg-sw-taubes`
- `GW-29::prop:tg-sw-wall` → `DG4-11::prop:tg-sw-wall`
- `GW-29::thm:tg-sw-wallcross` → `DG4-11::thm:tg-sw-wallcross`
- `GW-32::lem:tg-park14-no-wall` → `TD4-12::lem:tg-park14-no-wall`
- `GW-32::thm:tg-park14-taubes` → `TD4-12::thm:tg-park14-taubes`
- nowy: `DG4-04::def:dg4-spinc-data`.

## Kontrola zakresu

- DG4-12: `2c460653343602ab1287e62eb582710e33b584d1`; 4 etykiet (3 GW), 0 lokalnych i 13 kwalifikowanych wystąpień, 0 TikZ.
- DG4-14: `15e5ea524fb54c51765570bda299bcc19b9811a7`; 5 etykiet (4 GW), 3 lokalnych i 11 kwalifikowanych wystąpień, 0 TikZ.
- TD4-14: `873eb11fb3c56a44e760649e0edcf12e9cff1664`; 1 etykiet (1 GW), 0 lokalnych i 6 kwalifikowanych wystąpień, 1 TikZ.
- 8/8 etykiet historycznych, 10/10 etykiet nowych kandydatów unikatowych, 3/3 lokalne wystąpienia; 30/30 kwalifikowanych odnalezionych źródłowo (29 fizycznych nieaktywnych, 1 przyszły właściciel GW-66); środowiska i zagnieżdżenie sprawdzone statycznie. 1/1 blok TikZ identyczny.
- DG4-13: 18/18 etykiet bez zmian, 15/15 lokalnych, 11/11 nowych lub zmienionych wystąpień kwalifikowanych z 25; cele sprawdzono w rzeczywistych nieaktywnych źródłach. Nie zmieniono DG4-15. Kotwica DG4-14 używana już przez TD4-12 jest teraz fizyczna.
- Łącznie GW-28–30: 62/62 historyczne etykiety, 4/4 TikZ w nieaktywnych kandydatach; GW-28: 16/16, GW-29: 20/20, GW-30: 26/26. Łącznie w migracji residualnej: 9/16 całych źródeł, 169/254 etykiet i 18/27 TikZ.
- Historyczne odbiory GW-28 dotyczą wyłącznie starego blobu. Aktualne jednostki nie mają nowego formalnego odbioru; nie uruchomiono CI/PDF, nie zmieniono produkcyjnego resolvera ani manifestów aktywacji.

## Następny krok

GW-34 (blob `d7d003795af81eaeff4d95f5bda23844cb64b263`) → TD4-14, uzgodnienie fragmentu GW-28 i kotwicy R36; potem audyt naprawczy delty i brakującego pokrycia. Pełny program DG4-12/14 wykraczający poza przeniesione partie pozostaje otwarty. 
