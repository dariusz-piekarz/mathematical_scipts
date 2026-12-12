# AP-01–04 — kontrola przedmigracyjna, partia 8

AP-owner; migawka b4a2ea5914154a6bc27a9edc1bc48ad3504560ca, uzgodniona z 567f4ad241d65b39db3173c2e1e7eb2810e69382. AGENTS.md, standardy, plan globalny, inwentaryzacja, trzy rejestry audytowe i katalog książek mają te same bloby co w partii 7. Porównanie e40f2b0671520d7db0c4ee4ca4aae6c4744c7a2c z b4a2ea5 ujawniło zmiany AM2-02/03, objęte niniejszym skanem.

## Skan przychodzących
Pełne źródła katalogowe, dokładny zbiór 93 historycznych etykiet z raportu preflight (blob 8bac7b40ddc631fbe94ab86470eacc1c21f7a70b). Makra atlasref/ref/eqref/autoref/pageref/cref/Cref, opcjonalna gwiazdka, listy przecinkowe, normalizacja kwalifikacji i prefiksu AA-. Bez błędów pobierania.

| Skrypt | Odczyt | Nowe trafienia |
|---|---:|---:|
| RP I | 16/16 | 0 |
| RP II | 15/15 | 0 |
| RP III | 17/17 | 0 |
| RP IV | 33/33 | 0 |
| AM I | 37/37 | 0 |
| AM II | 40/40 | 0 |
| Razem | 158/158 | 0 |

Ponowny skan wszystkich czterech źródeł zmienionych między migawkami b4a2ea5 i 567f4ad:
- AT-07, blob 219564f485aa8370427054f4be40b0207358a199;
- AT-11, blob 77b21bb2e20518bfd58b104a3ad6a4930a6d3912;
- AT-12, blob 7db7b5a7c01ed7f5358dd2b31106b4ed2fbc15b8;
- AM2-04, blob 628df3174407eea672d98d287b2e269359526b05.

Zero trafień, bez podwójnego zaliczania plików. Narastająco 699/739 ścieżek (94,59%), 82 historycznie zarejestrowane wystąpienia; 40 ścieżek pozostaje według mianownika drzewa, w tym 36 pozycji katalogu: rozszerzona teoria różniczkowania i całkowania (29), rachunek ułamkowy (5), geometria przestrzeni funkcyjnych (2). Różnicę 4 należy rozliczyć, nie zakładając z góry tożsamości drzewa i katalogu. Skan leksykalny nie jest pełnym resolverem ani kontrolą niejawnych zależności.

Przed zapisem potwierdzono bloby planu AP 6aeaf7fdb87cbaa5444274d020ea01556a2f2762, AP-01 e0974bbc289820c3216f0faab4aed2cafee16980, AP-02 c7c0d89fe89ab6ef9c15a0fbf642da2b52b9a6d2 i katalogu 8e248f31673aa9ffb7aa38282324f31515f16a0e. Nie ponawiano odebranych odczytów matematycznych. Bez zmian źródeł, aliasów, rejestrów i formalnych statusów. CI/PDF i pełny resolver nieuruchomione.

Następnie: pozostałe trzy skrypty (36 pozycji katalogu), uzgodnienie mianownika z drzewem, importy, testy, resolver i właściciele przed aktywacją. Bez przedwczesnego usuwania źródeł AA/ALG.
