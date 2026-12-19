# AT-00–36 — globalne S: odbiór odzyskania archiwum i kandydaci AT-32–36

15.12.2026. Przypięte wejście 0fa17849965f183e9bc237f1efb703b680151d2a. PR #72 merged; f3352fdb8d5215c7b9207c6006dbcaafc05b7143 uzgadnia jego status, następny commit zmienia wyłącznie graf krytyczny. Nie ponawiano 287 relacji, matematyki, E3/DG-01, resolvera ani kompilacji.

## Monolit i odzyskany kandydat
Monolit sources/pl/topologia_algebraiczna(2).tex: blob 16aec93ec6786de10d559621e77489b2c71d25fa. Odczyt 20151–20177 i aktywnego AT-24:994–1114, blob 2dcf32c8c5cf2cb7550e73a66e3d37c92cdd6171, potwierdza odzyskanie definicji, wyniku o acykliczności względem Gamma_c i przykładu form. Argument przez c-soft zastępuje historyczny szkic przez kompleks Čecha. Odbiory lokalne i centralne: 2026-12-15-AT-24-fine-sheaves-material-acceptance.md oraz 2026-12-15-AT-10-24-central-technical-acceptance.md; PR #72 scalony. Tym samym 214/214 kandydatów heurystycznego skanu rozliczonych także na aktywnym ITER6. Zachowane historyczne 528/528 etykiet monolitu; nie jest to dowód kompletności semantycznej całego archiwum.

## Dodatkowe archiwum kandydatów AT-32–36
Drzewo źródeł: 37 aktywnych plików i 5 historycznych kandydatów w sources/pl/algebraic_topology_candidate. Pełny odczyt obu wersji każdego pliku: liczba unikatowych etykiet, porównanie nazw środowisk teorii/przykładów/uwag, różnice linii. Brak utraconych etykiet lub tytułów w zastosowanym wzorcu.

| AT | Blob kandydata | Aktywny blob | Etykiety zachowane | Wiersze kandydat/aktywny |
|---|---|---|---:|---:|
| 32 | d3af05b8 | 3abd14bb | 43/43 | 573/603 |
| 33 | e3135093 | 9bd15bcf | 54/54 | 1878/2149 |
| 34 | 1d1f9137 | c40d47af | 51/51 | 2467/2469 |
| 35 | 22a1e4bb | c94d9d81 | 64/64 | 2501/2502 |
| 36 | 267a7d12 | c15affe2 | 62/62 | 3454/3455 |

274/274 etykiet. AT-34: jedyna różnica treściowa w 2088–2090, zmiana układu zdania wprowadzającego dane z def:at-group-local-system. AT-36: tylko dodanie polecenia newpage przy 3413 (porównanie linii). AT-35: różnice w odsyłaczach AT→TOP (te same etykiety), sformułowaniu rozszerzenia skalarów 1620–1621, terminologii gradacji 2305, redakcji cytowania Greenlees–May i końcowym wniosku o pierścieniu współczynników 2476–2487; zachowano twierdzenia, bez ponawiania dowodów. AT-32/33 wymagają jeszcze grupowej klasyfikacji różnic: odpowiednio 72 i 152 nieidentycznych długich linii kandydata (>=45 znaków po normalizacji białych znaków i komentarzy, porównanie zbiorów linii); nie są to stwierdzone braki, nie są liczbą twierdzeń ani dowodów.

## Graf i pozostałe bramki
Odczyt aktualnego 2026-12-15-AT-critical-proof-dependency-extension-36.json (commit 0fa178499): 182 unikatowe węzły, 174/174 unikatowe krawędzie, 0 brakujących końców. Niezależne sortowanie topologiczne od przesłanek objęło 182/182 węzłów. Osiem nowych relacji AT-24 już zapisanych równolegle; nie dublowano. Graf nadal zakresowy, nie pełny graf wszystkich zależności dowodowych. Otwarte: pozostałe świadectwa kompletności grafu, semantyczna klasyfikacja różnic AT-32/33, decyzje o właścicielach nakładek DG/AT (w tym przekazanie DG-17), ręczna przeglądarka, globalne S. Nie zmieniano rejestrów ani źródeł.

**AT-32/33 — Następnie:** klasyfikacja różnic kandydatów z istniejącymi odbiorami i uzupełnienie brakujących lokatorów grafu; bez powtarzania odebranych zakresów.
