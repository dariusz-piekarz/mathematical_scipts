# AZ2-02 — przygotowanie materiałowe

27.12.2026. Właściciel: AZ2-owner, wyłączny przydział treści AZ2-02. Baza `08824317e7a18310b9a100d30ce6941582ea383a`, uzgodniony rodzic `69407dc1a5158a50003c6d988b0e505b0e5683cc`.
Szkic `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex`, blob `a99346cee264b1fba5e65da99e97263903605d42` (826 wierszy), cztery sekcje, sześć definicji, pięć twierdzeń, dwa stwierdzenia, dwa wnioski, dziewięć dowodów, jeden przykład.
Zakres planu z 26.12.2026 bez rozszerzenia. Nie zmieniano AZ2-01, które zostało przekazane centralnie w `c4fb533aaa0ebf6b30703481219637c1d8628f1e`.

## Rozpoznanie i kanoniczni właściciele

- Na przypiętej bazie katalog `catalog/books.json` (blob `7a27bc84868f5fc951e9cdffbc29ba4beb6fc09c`) nie zawiera aktywnego AZ II. Katalog szkiców AZ II zawierał wyłącznie AZ2-01 i jego master. Sprawdzono drzewo AZ I w historycznej gałęzi `az1-integration-2026-12-08` (brak rozdziałów 51/52) oraz obecne `drafts/pl/complex_analysis_i` (brak takich plików). Historyczny plan AZ1-51/52 rozliczony już w AZ2-01; nie znaleziono w tych lokalizacjach gotowego AZ2-02 do migracji.
- AZ1-09: `az1:thm:local-power-form`, `az1:cor:local-fiber-cardinality`, `az1:thm:identity-principle`, `az1:thm:local-zero-factorization`. Zachowano dowód płaski; nowa treść to redukcja w mapach, niezależność krotności od dwóch zmian współrzędnych, globalna zasada identyczności dla dowolnego celu, dyskretność, reguła krotności złożenia.
- AZ1-14/15: biegun, holomorficzność w dwóch mapach sfery, lokalny iloraz z granicznym uzupełnieniem, rzędy. Użyto tych dokładnych twierdzeń w mapach. Zaznaczono oddzielnie odwzorowanie stale nieskończone; rząd zera/bieguna odróżniono od krotności odwzorowania. Nie kopiowano płaskiej teorii działań ani nie zakładano globalnego ilorazu.
- AZ1-10, AZ1-17 i AZ1-30 rozpoznane: definicja właściwości, otwartość w płaszczyźnie, argument Rouchégo; AZ2 dowodzi stałości sumy krotności przez modele potęgowe oraz domkniętość właściwego odwzorowania, bez dublowania Rouchégo. Niestałość trzeba jawnie założyć (stałe odwzorowanie zwartej powierzchni jest właściwe). Dodatkowo rozliczono ALG-03/04: algebraiczna krotność i rozgałęzienia, przykłady Riemanna–Hurwitza; nie używano ich do dowodów w AZ II. AT-04, GT-03/05/08/14 odczytano w rozpoznaniu, ale nie są nowymi bezpośrednimi wejściami. Nie wprowadzano dowodu nakryć, Riemanna–Hurwitza, dzielników ani RR.
- Przykład potęgi sferycznej należy do lokalnego modelu z planu: jawnie sprawdzono nieskończoność, stopień, przypadek m=1, włókna i zera/bieguny; nie rozbudowywano przykładów poza uzgodnioną tematykę.
- AM1-19: wpisy E3/DG-01 wskazują blob `86d78d009448c7fd734a7bd1c85c22112aa5c95a`. Porównano jednostkę `ma1:cor:complex-nth-roots` (starszy tekst nieidentyczny); bez awansu statusu odczytano aktualny dowód: wzór de Moivre'a, moduł, okresowość argumentu, reszta z dzielenia indeksu, parami różne pierwiastki, przypadek zerowy. Kontrakt bezpośrednio wystarcza do wykorzystania w AZ2. GT-07 ma E0/pending, ale dwa użyte twierdzenia o trwałości zwartości i zwartych podzbiorach przestrzeni Hausdorffa mają w aktualnym źródle pełne dowody z pokryć; odczytano je i potwierdzono kontrakt, bez nadawania statusów.

| ID | Ścieżka | Blob | Odbiór/kontrakt |
|---|---|---|---|
| AZ2-01 | `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | lokalny odbiór merytoryczny, centralne bramki otwarte |
| AZ1-09 | `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | E3/verified zgodne z bieżącym blobem |
| AZ1-02 | `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` | E3/verified zgodne z bieżącym blobem |
| AM1-19 | `chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex` | `dde8ad26b80227af2527d142bc1c42bb00f629a4` | historyczne E3/verified z innym blobem; odczytano bieżący dowód pierwiastków |
| AZ1-15 | `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` | E3/verified zgodne z bieżącym blobem |
| AZ1-14 | `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex` | `83e42709cd35b5bf7ae58f3d12383da12ad61dbe` | E3/verified zgodne z bieżącym blobem |
| AZ1-30 | `chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex` | `4cd515ed574a6b4398244d5c9714148058ee8d03` | E3/verified zgodne z bieżącym blobem |
| GT-07 | `chapters/pl/general_topology/07-zwartosc.tex` | `68938a73015cb1857de29369f0d6939d0420fb18` | E0/pending; sprawdzony dokładny kontrakt i dowody dwóch twierdzeń |

## Tanio sprawdzone

- Lexical-0.2 (blob `5c582c0b7b16ba2f94eb6df56d98e00b826c9b13`), bezpośrednia funkcja scan na dokładnym blobie szkicu: 55 segmentów, pełna rekonstrukcja znakowa, 0 diagnostyk; 6 definicji, 5 twierdzeń, 2 stwierdzenia, 2 wnioski, 9 dowodów, 1 przykład, 2 węzły strukturalne. Self-test 21/21. Nie uruchomiono pełnego CLI dla nieaktywnego źródła.
- 21 unikalnych etykiet, wszystkie 16 lokalnych wystąpień mają cel, 23 kwalifikowane wystąpienia, 19 różnych celów, każdy ma dokładnie jedną deklarację w przypisanym bloku źródłowym. AZ2-01 pozostaje szkicem, więc jego cele są potwierdzone w przypiętym szkicu, nie w wykonawczym resolverze.
- `check_chart_terminology.py` (blob `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`) i `check_terminology.py` (blob `12e51cec5a3c92ce2e97c7751606dbd6dde02162`): oba 1 plik, 0 naruszeń, na identycznej niepublikowanej kopii w chapters/pl. Git hash-object zgodny z podanym blobem. Brak CI/PDF i wykonawczego resolvera na etapie przygotowania.
- Uzgodnienie współbieżności: dwa nowe commity RRC i TD4; nie zmieniają planu AZ II, źródła AZ2-01, innych odczytanych wejść ani użytych standardów/validatorów. Zmiany wspólnego routera CI nie dotyczą bieżącego statycznego sprawdzenia; przyszły odbiór techniczny ponownie rozliczy rzeczywisty routing. Ponownie odczytano 4 rejestry/inwentaryzację: `catalog/audit_registry.json` `c3123c7edce340b1dcaa0fde57786a198da0ada9`, `catalog/example_detail_audit.json` `8d7213f1259a1171ff8addc9669c58ff9f59dca3`, `catalog/global_detail_audit.json` `0c3fe2b85f24e52d4de8ad369381b19bf7eb83c1`, `catalog/global_library_inventory.json` `ac4fdc5e3bae0cae51b4150c5020c52d61bf7448`. Rekordy 7 aktywnych właścicieli bez zmian, AZ II nadal nieaktywna. Bez zmian katalogu, rejestrów i wspólnej infrastruktury.

**Wynik: przygotowanie zakończone.** Nie jest to audyt naprawczy, E3/DG-01 ani DK-01. Następnie jeden audyt naprawczy całego AZ2-02 na blobie `a99346cee264b1fba5e65da99e97263903605d42` (826 wierszy, 4 sekcje), a później jeden wspólny E3/DG-01 i jeden wspólny S3/R3 zgodnie z procedurą.
