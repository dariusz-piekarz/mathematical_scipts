# AP-01–04 — kontrola przedmigracyjna, partia 7

AP-owner; migawka 240b2ac3f996fbd44c716b0b321ff5439fe77d67, uzgodniona z e40f2b0671520d7db0c4ee4ca4aae6c4744c7a2c (zmiana AM2-01 poza dotychczasowym zakresem skanu, pozostałe zmiany raportów i planów). Odczytano AGENTS.md, standardy, plan globalny i lokalny, katalog, inwentaryzację oraz trzy rejestry audytowe. Katalog książek nadal blob 8e248f31673aa9ffb7aa38282324f31515f16a0e. Porównanie poprzedniej migawki 424b414b88b33b151a3b6b920f66760df2798fa1 z 240b2ac3 ujawniło zmianę AT-13; ponowny pełny skan AT-13 na blobie b2a99442b0cd4983e7b2527c0c7802709131576c, zero trafień. Pozostałe zmiany dotyczyły raportów, planów i żądania CI.

## Skan przychodzących
Pełne źródła katalogowe, dokładny zbiór 93 historycznych etykiet z raportu preflight (blob 8bac7b40ddc631fbe94ab86470eacc1c21f7a70b). Makra atlasref/ref/eqref/autoref/pageref/cref/Cref, opcjonalna gwiazdka, listy przecinkowe, normalizacja kwalifikacji i prefiksu AA-. Bez błędów pobierania.

| Skrypt | Odczyt | Nowe trafienia |
|---|---:|---:|
| MM | 16/16 | 0 |
| NL | 10/10 | 0 |
| ME | 23/23 | 0 |
| Geometryczna teoria miary | 7/7 | 0 |
| MOD | 16/16 | 0 |
| RRC | 33/33 | 0 |
| Razem | 105/105 | 0 |

Narastająco 541/739 ścieżek (73,21%), 82 historycznie zarejestrowane wystąpienia, 198 ścieżek otwartych według mianownika drzewa. Ponowny odczyt AT-13 nie zwiększa licznika. Różnica 735 pozycji katalogu i 739 plików drzewa pozostaje do rozliczenia; w katalogu pozostały 194 pozycje: RP I–IV (81), AM I–II (77), rozszerzona teoria różniczkowania i całkowania (29), rachunek ułamkowy (5) i geometria przestrzeni funkcyjnych (2). Skan nie obejmuje zależności niejawnych ani pełnego resolvera, nie jest CI.

Przed zapisem potwierdzono bloby planu AP a768bc1809c07611eec4e3618252892bdc744f92, AP-01 e0974bbc289820c3216f0faab4aed2cafee16980 i AP-02 c7c0d89fe89ab6ef9c15a0fbf642da2b52b9a6d2. Bez ponawiania czystych odczytów, bez zmian szkiców, aktywnych źródeł, aliasów, rejestrów i formalnych statusów. CI/PDF i pełny resolver nieuruchomione.

Następnie: RP I–IV i AM I–II, potem pozostałe trzy skrypty oraz uzgodnienie mianownika z drzewem, importy, testy, resolver i właściciele przed aktywacją. Bez przedwczesnego usuwania źródeł AA/ALG.
