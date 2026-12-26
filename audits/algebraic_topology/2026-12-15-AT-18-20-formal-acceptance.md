# AT-18–20 — formalizacja lokalnych odbiorów (15.12.2026)

Baza sprawdzona 3a4dc9a76200e7f562793d796ff8543ff0f8a683; wejście zapisu 476d2fb8316c296e58b53139c3aa6a4bd4c0e7e1. Równoległy commit RTPC dotyczył wyłącznie raportu, bez zmian wejść AT. Bez ponawiania matematyki, E3/DG-01, resolvera ani kompilacji.

## Zakres
| Rozdział | Aktualny blob | Sekcje | Dowody | Przykłady | Fizyczne strony PDF |
|---|---|---:|---:|---:|---|
| AT-18 | 035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d | 11/11 | 12/12 | 8/8 | 450–486 (37/37) |
| AT-19 | 16c7daa329e9b9d2b30f7e5c58a882565fbf319a | 8/8 | 10/10 | 4/4 | 487–508 (22/22) |
| AT-20 | c2658d3e3a0e64260bdfc3b9712668fdafeb7ddb | 7/7 | 6/6 | 5/5 | 509–529 (21/21) |

AT-18: zachowano DK-01 (2026-12-12-AT-18-DK01-sections-09-11.md) i techniczną korektę kwalifikowanego odsyłacza TOP-13 z raportu 2026-12-12-AT-18-central-reference-prefix.md. AT-19: zachowano DK-01 (2026-12-12-AT-19-DK01-section-08-completion.md). AT-20: zachowano DK-01 (2026-12-12-AT-20-DK01-section-07-completion.md); porównanie blobów 07811ccb0552af09a0a839111aca77074c4247d0 i c2658d3e3a0e64260bdfc3b9712668fdafeb7ddb: wyłącznie skład trzech śladów w przykładzie torusa w środowisku aligned, bez zmiany wartości i twierdzeń (por. 2026-12-14-AT-21-31-central-final-technical-reconciliation.md).

## Zależności
Sprawdzono rzeczywiste SHA plików na przypiętej bazie: 15/15 relacji AT-18, 6 identycznych i 1 zmieniona dla AT-19, 9 identycznych i 1 zmieniona dla AT-20. Razem 30 identycznych i 2 rozliczone.
- AT-19 → AT-21: 4c69e1f0710a164d8c77c402e528070b76a3b425 → c5530093e21ae405a55bc6970750477c38e93de0. Brak jawnego odsyłacza do etykiet AT-21 w AT-19; w. 604–614 przyjmuje konkretny wynik pomocniczy o sklejaniu i orientacji, a w. 1411 osobny wynik naturalności Schwarz. Porównano stare i nowe twierdzenia AT-21 thm:morse-broken-compact-v11 oraz thm:morse-gluing-v11: zachowane hipotezy zwartości, Morse’a–Smale’a i różnic indeksów 1+1 oraz wynik o modelu sklejania; zmiana uszczegóławia topologię i kwantyfikację. Nie jest to ponowny audyt dowodów AT-21.
- AT-20 → AT-22: 14986c49843663792c43813c09a119144b354e4e → b92c55ce34fc378e4235b616f74763ea884bbb6b. Odsyłacze w.2054–2055 do lem:field-fixed-v11 i cor:PH-closed-v11 zachowane. Porównano treść stwierdzeń: jawne otoczenie i parametr czasu, izolowane zera, zamknięta zorientowana rozmaitość wymiaru n≥1; zachowane lokalne porównanie przez exp_x(-tX(x)) i suma indeksów równa charakterystyce Eulera. Doprecyzowanie nie zmienia funkcji odsyłacza w AT-20.
Nie twierdzimy, że mapa wszystkich niejawnych zależności jest kompletna.

## Odbiór techniczny
Istniejący przebieg 49400451999: oba zadania resolve i global / validate-complete-book success. Raport 2026-12-14-AT-21-31-central-final-technical-reconciliation.md dokumentuje 221/221 regresji, 9/9 testów audytora i trzy kompilacje. Porównanie kandydata a74c61b4d50545bc5ffe83df03673ee28b2feb79 z bazą sprawdzoną: 106 ścieżek, brak zmian źródeł AT, DG, wskazanej AA-17, shared/, latex/ lub książki AT. Zmiany workflow centralnego AT dotyczą metadanych odbioru; nie utożsamiamy historycznego przebiegu z wykonaniem na późniejszym SHA.
Pobrano istniejący artefakt 16812924156 (883 strony); spis treści potwierdza zakresy stron. Obejrzano cztery montaże miniatur, 80/80 stron fizycznych 450–529, w tym rysunki, listingi i skład wzorów; brak widocznych dużych defektów. Nie jest to ponowny odczyt każdego znaku ani test interakcji w przeglądarce.

Zachowano historyczne E3, verified i źródłowe raporty, M/E linked, historię CI/PDF oraz S/R/J/O. Uzgodniono cztery rejestry tylko w wierszach AT-18–20. Globalna spójność, terminologia, pełna aplikacja, archiwa i PDF PR #67 pozostają osobne. Nie nadawano globalnego PASS.
