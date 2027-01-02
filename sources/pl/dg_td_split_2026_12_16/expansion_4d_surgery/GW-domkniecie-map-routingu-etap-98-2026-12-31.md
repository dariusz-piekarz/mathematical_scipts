# Etap 98 — rozliczenie fizyczne residualnego GW i mapa przyszłego routingu (31.12.2026)

Migawka ITER6: `f748e17b6cfe0715ef215222e06e515160eda9c5`. Nieaktywna [mapa routingu](routing-residualnego-GW-kandydat-2026-12-31.json) z dowodami ścieżka/blob/wiersz. Nie zmieniano TeX, aktywnego katalogu, rejestrów odbiorów ani konfiguracji aliasów.

## 1. Źródła i właściciele

- 16/16 źródeł residualnych nadal zgodnych z przypiętymi blobami manifestu; 254/254 unikatowych etykiet deklarowanych po jednym razie w aktualnych niesupersedowanych kandydatach.
- 27/27 bloków TikZ identycznych bajtowo z oryginałem, każde dokładnie w jednym miejscu. 27 plików kandydatów/wsparcia, etykiety residualne u 20 właścicieli.
- 254/254 proponowanych aliasów kwalifikowanych, w składni produkcyjnej; 0 konfliktów kluczy z istniejącymi 6343 aliasami kwalifikowanymi (1388 dawnych GW). Nie wprowadzano aliasów niekwalifikowanych opartych wyłącznie na nazwie.

| Właściciel | Etykiety GW |
|---|---:|
| DG4-01 | 1 |
| DG4-09 | 13 |
| DG4-10 | 25 |
| DG4-11 | 15 |
| DG4-12 | 3 |
| DG4-14 | 4 |
| DG4-15 | 2 |
| TD4-02 | 2 |
| TD4-03 | 16 |
| TD4-04 | 2 |
| TD4-06 | 2 |
| TD4-07 | 2 |
| TD4-09 | 24 |
| TD4-10 | 24 |
| TD4-12 | 39 |
| TD4-14 | 20 |
| TD4-17 | 27 |
| TG3-03 | 3 |
| TG3-04 | 15 |
| TG3-08 | 15 |

## 2. Odsyłacze — zakres źródłowy

547/547 lokalnych wystąpień sprawdzonych statycznie (ref/eqref/autoref/cref/Cref/pageref, w wybranych 27 plikach). 549 wystąpień atlasref (298 różnych kwalifikowanych celów):

| Klasa | Wystąpienia |
|---|---:|
| Dokładne cele kandydatów | 293 |
| Dokładne cele aktywnych rozdziałów | 203 |
| Istniejący alias z potwierdzonym fizycznym celem | 1 |
| Dawne GW — cel przez alias z nieaktywnej mapy | 20 |
| AT→TOP — korekta prefiksu, cel fizyczny | 22 |
| Tylko archiwum, do złożenia pełnego właściciela | 10 |
| Razem | 549 |

Odczytano 32 fizyczne pliki zależności z aktywnego katalogu i 6 plików archiwalnych. Wykonano aktualną funkcję Python `label_registry.resolve` z pulą właścicieli zakresu: dla każdego z 254 aliasów przed usunięciem GW wynik dokładny do starego źródła, po usunięciu wynik aliasowy do pojedynczego przyszłego właściciela. W symulacji 549 wystąpień: 496 dokładnych, 21 aliasowych, 32 brakujące. To **nie jest globalny odbiór produkcyjnego resolvera** ani kompilacja; kandydaci w sources/ pozostają poza indeksem, a identyfikatory docelowe wymagają kanonicznej instalacji. Zapisano każde wystąpienie z plikiem źródłowym ustalanym przez ID i przypiętym blobem oraz fizycznym celem dla zależności zewnętrznych. 

**AT→TOP:** 22 wystąpienia, 15 różnych celów; każdy wskazany label istnieje w aktualnej topologii algebraicznej pod prefiksem TOP. Resolver nie przekierowuje sam na podstawie równej nazwy; zalecana precyzyjna korekta źródła nowego kandydata i techniczna rewalidacja, nie globalne aliasy ad hoc.

**Archiwa:** wszystkie 10 celów znalezione dokładnie raz w źródłach R30/R30a/R30b/R32/R33/R34. Trzy w niekompletnych TD4-06/07 (KS, klasyfikacja Freedmana, wniosek Donaldsona o 2E8); pozostałe siedem w TG3-06/07, TD4-05 i planowanym rozdziale o potoku Ricciego. Aktualny aktywny DG-18 dotyczy teorii Morse’a; nie nadpisywać go i nie uznawać dawnego ID za gotowe.

## 3. Kolejka odbiorów (bez ponawiania odebranych dowodów)

- **TD4-05, TD4-06, TD4-07:** R32, R33, R34 — złożyć pełne rozdziały istniejącego materiału; TD4-06/07 włączyć aktualne fragmenty GW23, zachować wszystkie etykiety, rozdzielić analitykę gauge od topologii. Rozdział na iterację.
- **TG3-06, TG3-07, DG-18 (tylko planowany materiał potoku Ricciego):** R30b, R30a, R30 — uzgodnić docelowych właścicieli i złożyć istniejący materiał; obecny DG-18 to teoria Morse’a, nie nadpisywać go. W razie zmiany identyfikatora wykazać dokładny cel.
- **DG4-01, TG3-03, TD4-01, TD4-02:** Korekta faktycznych wystąpień AT→TOP według wskazanych fizycznych celów (nie dopisywać globalnych aliasów tylko dla błędów nowych kandydatów). Wykonać techniczną rewalidację zmienionych odsyłaczy i kontraktów; zachować wcześniejsze odbiory merytoryczne, gdy treść identyczna.
- **TD4-01, TD4-02, TD4-03, TD4-04, TG3-04, TG3-08:** Etapy 94–97: złożone, do audytu naprawczego/stabilizacji i lokalnych bramek. TD4-02 zachować odbiór wcześniejszego fragmentu charakterystycznego (etap 81) dla niezmienionych jednostek.
- **DG4-01, DG4-04, DG4-09, DG4-10, DG4-11, DG4-12, DG4-14:** E3/DG-01 lokalnie odbyte na blobach z etapów 81–83b; pozostałe S3/R3, DK-01 i techniczny, nie ponawiać odebranych rachunków. Rewalidacja tylko faktycznych zmian kontraktów.
- **DG4-13:** Etap 83c — E3/DG-01 delty 11 odsyłaczy; DK-01 i techniczny delty, zachować wcześniejsze osiem dowodów.
- **TD4-09, TD4-10:** Etap 67 — rewalidacja delty źródła, technicznego tu nie wykonano; sprawdzić wcześniejsze odbiory i domknąć wyłącznie brakujące lub zmienione wejścia.
- **TD4-17, DG4-15:** Historyczny izolowany PASS na poprzednich blobach; nowe delty 95/97 oraz zmienione kontrakty, bez powtarzania odebranych jednostek.
- **TD4-12, TD4-14, TG3-03, TD4-18, TD4-19:** Wskazane aktualne bloby lokalnie technicznie odebrane (72/86/91/37/46), nie ponawiać pełnych audytów. Sprawdzić zmienione cele, ewentualną deltę AT oraz odbiór produkcyjny.
- **TD4-15, TD4-16:** Wcześniejszy techniczny PASS (bloby aed90f83… i db92bd7d…); obecne bloby inne, ustalić dokładne delty względem odbioru przed zatwierdzeniem (nie resetować historii).
 
## 4. Bramka aktywacji

Nie usuwać 16 źródeł GW ani nie publikować aliasów osobno. Po domknięciu rozdziałów, odbiorach i sprawdzeniu delt: przygotować wspólną zmianę kanonicznych ścieżek, masterów, katalogu, identyfikatorów parsera, aliasów oraz wycofania residualnego GW; sprawdzić pełny resolver przychodzący/wychodzący, zregenerować manifesty/rejestry, CI/PDF i kontrola wizualna. Dopiero wtedy formalny odbiór. Ograniczony test nie dowodzi kompletności globalnych odsyłaczy; nie wykonywano w tym etapie nowych E3/DG-01, S3/R3, DK-01 ani produkcyjnego CI.

**Następnie etap 99:** TD4-05 (R32: dyski Whitneya i uchwyty Cassona) — złożyć istniejące źródło, bez tworzenia od zera; zachować etykietę `sec:casson-disk-theorem`, rozdzielić zakres twierdzeń o zanurzaniu dysku i uchwycie Cassona, sprawdzić odsyłacze. Potem TD4-06 i TD4-07, każdy osobno.

Zapis po wznowieniu na bazie `4386727d135b4fd11bf92a9ec4a6f152615b38b2`: 83/83 przypiętych plików (źródła GW, kandydaci/wsparcie, sprawdzone zależności aktywne i archiwalne, resolver, konfiguracja aliasów) w 12 katalogach ponownie potwierdzono po SHA. Manifest i plan przed etapem 98 zachowały poprzednie bloby. Równoległe ANI1/ANI2 zachowano; nie nadpisano zmian spoza zakresu, migawka dowodowa pozostaje pierwotna.
