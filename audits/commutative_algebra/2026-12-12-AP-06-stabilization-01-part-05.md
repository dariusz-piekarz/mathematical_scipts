# AP-06 — pierwsza stabilizacja, partia 5 (sekcje 1–6)

AP-owner; zakres wyłącznie nieaktywny szkic. Punkt wznowienia defe74009d287c6866ba470d1dfeae2dbd0cdac0, AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan d8fdcb5c8525e7b5a334285f09af02a708490b09, raport naprawczy 97114a270ef64a036fd1ed58e9acd2c06fcc6c44. Wejście źródła 8335ec6694b85d449d76106f438585b8cec51a03, wyjście 334d93a86b97f8b49c2a0c1fc069d4bca7cc438e (commit 3966cf9d18b4eafd2022e9243e1eac4698db6f44). Odczytano sekcje 1–6, wiersze 1–673 końcowego źródła. Nie przypisuje się odbioru sekcjom 7–10.

| Zakres | R3 | S3 | Wynik |
|---|---|---|---|
| Kontekst rozdziału i podstawy tensora/płaskości | PASS | PASS | typy, prawostronna dokładność, pierścień zerowy |
| ap:lem:flat-injections | PASS | PASS | ciąg z kojądrem, oba kierunki, dokładność po tensorowaniu |
| ap:thm:flat-ideal-criterion | PASS | PASS | skończony ideał zawierający czynniki, indukcja dla podmodułów R^d, skończony nośnik, podniesienie do wolnego i usunięcie obrazu jądra |
| Kontekst lokalizacji | PASS | PASS | typy M,N, kryterium zerowości i lokalizacja homomorfizmów |
| tw:lokalizacja-plaska | PASS | PASS | niezależność reprezentantów w obu mapach, odwrotności, naturalność i 0 w S |
| ap:lem:flat-base-tensor | PASS | PASS | działania A, zbilansowanie po obu pierścieniach i naturalność w obu zmiennych |
| ap:thm:flat-base-change | PASS | PASS | oba zastosowania zachowania iniekcji i zgodność identyfikacji tensorów |
| Kontekst ideałów pierwszych i maksymalnych | PASS | PASS | właściwość, dopełnienie multiplikatywne, lokalizacja R i M |
| ap:lem:flat-local-zero | PASS | PASS | anihilator właściwy, lemat Zorna, sprzeczność przy zerowości ułamka |
| ap:thm:flat-local | PASS | PASS | zmiana pierścienia, lokalizacja jądra tensorowanej iniekcji, wykrycie modułu zerowego |
| ap:thm:flat-local-ring-map | PASS | PASS | przeciwobraz pierwszy, dobrze określona mapa lokalna, zbilansowanie przez jednostki, lokalizacja po stronie A, A=0 |
| ap:def:faithfully-flat | PASS | PASS | wierność w kategorii modułów, warunek dla homomorfizmu pierścieni |
| ap:thm:faithful-flat-criteria | PASS | PASS | identyczność modułu zerowego, iloraz tensorowy, anihilator, faktoryzacja różnicy, przypadek R=0 |
| Kontekst PID i ciała ułamków | PASS | PASS | definicja AA-17, lokalizacja AP-02 |
| ga:thm:family-pid-flat | PASS | defekt S3 usunięty; PASS lokalnie | historyczna rewalidacja zamiast ponownej stabilizacji, szczegóły poniżej |

9 dowodów oraz definicja i konteksty w sekcjach 1–5: czysty odczyt 1. Sekcja 6: zachowany odbiór historyczny i lokalna rewalidacja R3/S3. Łącznie 10/18 dowodów rozliczonych na tym etapie, 6/10 sekcji; pozostałe 8 dowodów otwarte. Weryfikacja semantyczna nie jest formalnym DG-01 ani odbiorem technicznym.

## Historyczny wynik PID

ALG-18 blob 974c9e0b9f9134f498789319f0b907cd36e4335d: rejestr M 6d45da09a29b39c520572368635d3db0aaca6cdc zawiera verified, 34/34 dowodów i 13/13 przykładów, raport formalny audits/algebraic_geometry/2026-12-07-ALG-12-14-18-19-formal-acceptance.md, końcowy techniczny odbiór 43a2de4227e27d2f441c72994918b0169766f1aa, CI 48019529335, PDF 16149457620. Porównano dowód z aktualnym ALG-18: przed niniejszą poprawką był identyczny znakowo. Doprecyzowanie kwantyfikacji w tezie w partii 4 zachowuje jej znaczenie. W bieżącej partii uzupełniono wzór n->1 tensor n, definicję d jako wymiaru nad K oraz jawne oznaczenie rzutu pi:R^d->R i typu generatora a ideału pi(L). Nie zmienia to argumentacji ani hipotez. Po zapisie odczytano zmienione fragmenty: naturalna mapa jest lokalizacją, wymiar skończony wynika z generatorów N, rzut istnieje dla d>0, obraz podmodułu jest ideałem głównym. Wszystkie następne zastosowania d, pi, a zachowują poprawność, R3/S3 PASS w lokalnym zakresie. Bez powtórzenia 2+1 i bez zmiany aktywnego ALG-18.

## Zależności i technika

Ponownie odczytano AA-09 8942c64cfaeb7bff5570e19f5d1052242afff12d, AA-17 23424638c09ec72769121d685ce96903039d85da, AA-18 e7569717f17b0b5c40307406b5f783a444989aa4, AP-01 e3d64f8e2fcc48ece1747bbde75e5d6351a7048c, AP-02 8e3db6109456cea2e30f50360be24672cff09d8e; zgodne z raportem 04. Definicje i twierdzenia o tensorze, ideałach, zbiorze multiplikatywnym, dokładności i własności uniwersalnej lokalizacji mają zgodne hipotezy. Nie ma zmiany źródła przed sekcją 6 ani po niej. 1329 wierszy, 20 unikatowych etykiet, 26/26 lokalnych ref, poprawne zagnieżdżenie środowisk. Cele atlasref bez zmiany względem 04. Nie wykonano CI/PDF/produkcyjnego resolvera. Nie nadano nowych statusów, nie zmieniano aktywnych źródeł i rejestrów.

Następnie AP-06: sekcje 7–10, 8 pozostałych dowodów (w tym osobne rozliczenie historycznych ALG-18), konteksty i bloby zależności; domknięcie pierwszej stabilizacji. Potem druga stabilizacja wyłącznie zakresu wymagającego nowych odbiorów.
