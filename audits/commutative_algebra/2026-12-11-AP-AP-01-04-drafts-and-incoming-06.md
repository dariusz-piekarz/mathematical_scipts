# AP-01–04 — kontrola przedmigracyjna, partia 6

AP-owner; migawka faf578f6947e1bd3ee99ea2e6314f6458b069743, uzgodniona z 424b414b88b33b151a3b6b920f66760df2798fa1 (wyłącznie raport i plan LIE, bez zmian aktywnych źródeł). Kontynuacja partii 5. Odczytano AGENTS.md i aktualne standardy, plan globalny, lokalny, katalog, inwentaryzację i trzy rejestry audytowe. Katalog książek nadal blob 8e248f31673aa9ffb7aa38282324f31515f16a0e. Porównanie poprzedniej migawki 99875545501f9511da1fa389f2c1492f67881691 z faf578f6 ujawniło zmianę AT-13; ponowny pełny skan AT-13 na blobie f8349a1fd613e07bd1de70127b0f3a5f71812477, zero trafień. Pozostałe zmiany dotyczyły raportów i planów.

## Skan przychodzących
Pełne źródła katalogowe, dokładny zbiór 93 historycznych etykiet z raportu preflight (blob 8bac7b40ddc631fbe94ab86470eacc1c21f7a70b). Makra atlasref/ref/eqref/autoref/pageref/cref/Cref, opcjonalna gwiazdka, listy przecinkowe, normalizacja kwalifikacji i prefiksu AA-. Bez błędów pobierania.

| Skrypt | Odczyt | Nowe trafienia |
|---|---:|---:|
| OP | 28/28 | 0 |
| TO | 26/26 | 0 |
| GKT | 42/42 | 0 |
| Teoria sterowania | 7/7 | 0 |
| LTM | 23/23 | 0 |
| Razem | 126/126 | 0 |

Narastająco 436/739 ścieżek (59,00% po zaokrągleniu), 82 historycznie zarejestrowane wystąpienia, 303 ścieżki pozostają według mianownika drzewa. Ponowny odczyt AT-13 nie zwiększa licznika. Różnica 735 pozycji katalogu i 739 plików drzewa pozostaje do rozliczenia. Brak trafień nie wyklucza zależności niejawnych ani odsyłaczy do wyników spoza pierwszej migracji (w szczególności Fitting/Koszul); nie jest semantycznym resolverem ani CI.

Przed zapisem potwierdzono bloby planu AP fba6667f6ba86dbe47399bd6d8b4bd6f5b9bc2e1, AP-01 e0974bbc289820c3216f0faab4aed2cafee16980 i AP-02 c7c0d89fe89ab6ef9c15a0fbf642da2b52b9a6d2. Bez ponawiania czystych odczytów, bez zmian szkiców, aktywnych źródeł, aliasów, rejestrów i formalnych statusów. CI/PDF i pełny resolver nieuruchomione.

Następnie: MM, NL, ME, geometryczna teoria miary, MOD, RRC i dalsze nieprzejrzane skrypty; uzgodnienie mianownika z drzewem, importy, testy, resolver i właściciele przed aktywacją. Bez przedwczesnego usuwania źródeł AA/ALG.
