# AP-01–04 — kontrola przedmigracyjna, partia 9

AP-owner; migawka b98f705dde16a17ae9c05a572f7e94c950f6c1ac, uzgodniona z f3c0c6913c7c88fea99b4136105ad1e206bdd088 (zmiany rejestrów DG/E, testu AT, planu AM2 i żądania CI; bez zmian źródeł rozdziałów). Odczytano AGENTS.md, standardy, plan globalny i lokalny, katalog, inwentaryzację oraz trzy rejestry audytowe. Katalog książek nadal blob 8e248f31673aa9ffb7aa38282324f31515f16a0e, inwentaryzacja 0a4bc78e7b6bb44695c7cc77bbfe466c63eafa4d.

## Uzgodnienie zakresu
Zbiór 735 unikatowych ścieżek z books[].chapters jest identyczny ze zbiorem 735 ścieżek chapters[].path inwentaryzacji. Pole books[].supplements obu plików wykazuje dokładnie cztery dodatkowe ścieżki (ME i geometryczna teoria miary po dwa suplementy). Odczytano wszystkie cztery, bloby zgodne z inwentaryzacją:
- chapters/pl/measure_theory/supplements/spis_oznaczen.tex — 85797c0d68db1784998e3e899312bc9ea1573ef0;
- chapters/pl/measure_theory/supplements/indeks_definicji_i_twierdzen.tex — a2c23e5575a0c940caeb88db46715bd676db84e0;
- chapters/pl/geometric_measure_theory/supplements/spis_oznaczen.tex — 1ab63b3a24c840bdf863682bcf5e06eb9379da3c;
- chapters/pl/geometric_measure_theory/supplements/indeks_definicji_i_twierdzen.tex — 660050524ee744bdb2f3273fc2ff989d4cf612ff.

Mianownik 739 uzgodniony z pełnym katalogiem i inwentaryzacją (735 rozdziałów + 4 suplementy), zgodny liczbowo z historycznym skanem drzewa. Brak udostępnionej operacji odczytu pełnego drzewa Git uniemożliwia niezależne potwierdzenie, że na aktualnym HEAD nie istnieje jeszcze inny plik poza katalogiem. Nie utożsamiać pokrycia katalogowego z dowodem kompletności wszystkich plików repozytorium.

## Skan przychodzących
Pełne źródła, dokładny zbiór 93 historycznych etykiet z raportu preflight (blob 8bac7b40ddc631fbe94ab86470eacc1c21f7a70b). Makra atlasref/ref/eqref/autoref/pageref/cref/Cref, opcjonalna gwiazdka, listy przecinkowe, normalizacja kwalifikacji i prefiksu AA-. Bez błędów pobierania.

| Skrypt | Odczyt | Nowe trafienia |
|---|---:|---:|
| Rozszerzona teoria różniczkowania i całkowania | 29/29 | 0 |
| Rachunek ułamkowy | 5/5 | 0 |
| Geometria przestrzeni funkcyjnych | 2/2 | 0 |
| Suplementy ME i geometrycznej teorii miary | 4/4 | 0 |
| Razem | 40/40 | 0 |

Porównanie 567f4ad241d65b39db3173c2e1e7eb2810e69382 z b98f705d wykazało osiem zmienionych źródeł objętych wcześniejszym skanem. Ponowny pełny skan, zero trafień:
- AT-05 — 48b0cbe63af983517b750df1fcc5d74f3963be95;
- AT-10 — a435e431c326dbfb45909d91c86e474ca650fc72;
- AT-11 — 86ce39eb155ae126f3da4c4a03d806e0618a2f0a;
- AT-12 — 95730bb12bdb14b252d32964bdc4dbc3aa5f0923;
- AT-13 — baa937f791cd4c54ee310d1b652bb2758e280c6f;
- AM2-02 — 06ffa6f3b9788710909a6a32c6e58f0911d59f55;
- AM2-03 — 89a54f157f46d4e72229799a66d4b5c027c5745b;
- AM2-04 — 4f1ece7459dbd1748fe2a0c727cae5b220acbcf1.

Narastająco 739/739 ścieżek katalogowych (100%), 82 historycznie zarejestrowane wystąpienia; bez podwójnego zaliczania ponownych odczytów. Skan leksykalny nie jest pełnym resolverem ani kontrolą niejawnych zależności.

Przed zapisem potwierdzono bloby planu AP 28909c04772e097c6903469ad6b2c0f05f6eb2e1, AP-01 e0974bbc289820c3216f0faab4aed2cafee16980 i AP-02 c7c0d89fe89ab6ef9c15a0fbf642da2b52b9a6d2. Bez ponawiania odebranych odczytów matematycznych. Bez zmian źródeł, aliasów, rejestrów i formalnych statusów. CI/PDF i pełny resolver nieuruchomione.

Następnie: konsolidacja mapy 82 wystąpień i 93 etykiet do 82 celów, rozróżnienie odsyłaczy lokalnych, kwalifikowanych, aliasów aplikacji i importów xr-hyper; uzgodnienie aktualnych importerów, testów i właścicieli, kontrola ścieżek poza katalogiem w wykonawczym checkoutcie, potem właściwy resolver i techniczna migracja. Bez przedwczesnego usuwania źródeł AA/ALG.
