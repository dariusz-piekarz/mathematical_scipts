# AP-01–04 — kontrola przedmigracyjna, partia 5

AP-owner; migawka 4a2bbf605efb6e6a99d1c9c5adc6fab982f481b3, uzgodniona z 99875545501f9511da1fa389f2c1492f67881691 (ponowny odczyt zmienionego AT-13, blob 8640ca3125a789ce78677bba1d38a68e897874df, 0 trafień). Kontynuacja partii 4. Przed zapisem potwierdzono aktualność planu i obu blobów AP.

## Skan przychodzących
Pełny odczyt źródeł katalogowych 124 nowych rozdziałów, dopasowanie dokładnego zbioru 93 historycznych etykiet z raportu preflight (blob 8bac7b40ddc631fbe94ab86470eacc1c21f7a70b). Makra atlasref/ref/eqref/autoref/pageref/cref/Cref, opcjonalna gwiazdka, rozdzielenie list przecinkowych, normalizacja kwalifikacji i prefiksu AA-. Bez błędów pobierania.

| Skrypt | Odczyt | Nowe trafienia |
|---|---:|---:|
| AT | 37/37 | 0 |
| DG | 20/20 | 0 |
| DT | 26/26 | 0 |
| HA | 25/25 | 0 |
| AF | 16/16 | 0 |
| Razem | 124/124 | 0 |

KAT był już objęty partią 3; dodatkowy szeroki odczyt kwalifikacji nie jest nowym pokryciem. KAT-02 i KAT-09 korzystają z lokalizacji, KAT-03 ze spektrum. Odsyłacze do snopu, źdźbła i różniczek Kählera nie należą do 93 etykiet pierwszej migracji; nie zmieniać ich mechanicznie. Porównanie ec533abd7d2fe95cea803c34939999d813002979 z 4a2bbf605efb6e6a99d1c9c5adc6fab982f481b3 nie wykazało zmian aktywnych źródeł 186 wcześniej przeskanowanych rozdziałów; jedyna zmiana aktywnego źródła dotyczyła AT-13, objętego niniejszą partią. Różnice do 9987554 ponownie rozliczono dla AT-13.

Narastająco 310/739 ścieżek (41,95%), 82 wystąpienia, 429 ścieżek nieprzejrzanych według historycznego mianownika skanu drzewa. Aktualny katalog książek wskazuje 735 pozycji rozdziałowych; różnicę 4 względem 739 plików drzewa trzeba uzgodnić przy pełnym skanie, nie utożsamiać tych zakresów. Skan leksykalny, nie semantyczny resolver, nie kontrola niejawnych zależności, nie pełne CI.

## Lokalny czysty odczyt AP-01–02
AP-01: poprzedni blob 7558d9c83bcbc9a0f6f43371df8018ffa25c3188, aktualny e0974bbc289820c3216f0faab4aed2cafee16980; 390 wierszy, 13 etykiet. AP-02: poprzedni blob 336aadb051da11155a60e1033f67f4d3de7804a3, aktualny c7c0d89fe89ab6ef9c15a0fbf642da2b52b9a6d2; 1094 wiersze, 23 etykiety. Zakres po naprawach z partii 4; nie powtarzano odebranych rachunków.

| Jednostka / zakres | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| AP-01 295–351, ga:def:prime-spectrum i tekst | PASS | PASS | V(0), V(A), przecięcia dowolnej rodziny, suma skończona przez iloczyn ideałów; pusta rodzina, D(f) jako dopełnienie, każdy otwarty jako suma D(f); homomorfizm unitalny gwarantuje właściwość przeciwobrazu, pierwszość, ciągłość przez IB, identyczność i składanie. |
| AP-01 353–389, podstawowe otwarte | PASS | PASS | D(fg), kryterium pierwiastnika dla dowolnej rodziny, skończona reprezentacja potęgi, pokrycia podprzestrzeni, przypadki puste; odczyt dotkniętego kontekstu. |
| AP-02 778–836, rho, różniczki i epsilon | PASS | PASS | Typy A, M, r, J, K, f_J; lokalizacja także przy nilpotencji; wspólny mianownik i dobry określony obraz; składanie, identyczność rho, różniczki naprzemienne, d²=0, d epsilon=0. |
| AP-02 838–863, tw:affine-cech-exact | PASS | PASS | Jawne r=0, r=1, r≥2; generowanie ideału jednostkowego, dokładność dla dowolnego unitarnego modułu. |
| AP-02 913–1000, identyfikacje i odwrotność rho | PASS | PASS | Lokalizacja skończonego iloczynu i iterowana lokalizacja, wspólny warunek równości, zgodność z rho; v jednostka, odwrotność x/(gv)^n ↦ v^{-n}x/g^n, poprawne przemnożenie przez v^{-(k+n+m)}, oba złożenia i zgodność kwadratu; nie potrzeba regularności g. |
| AP-02 1002–1094, homotopia i końce | PASS | PASS | Typy C^q, d^r=0, h^q; rozszerzenie naprzemienne, rozdzielenie j∈I i j∉I, znoszenie znaków, h^0 epsilon=id, stopnie 0 i r, dokładność po lokalizacji i lokalne kryterium. |

Brak nowych defektów w dotkniętym zakresie. Czysty lokalny odczyt po poprawkach, nie nadanie DK-01 całym szkicom ani E3/DG-01. Tam, gdzie istotna zmiana wykracza poza lokalną rewalidację historycznie odebranego materiału, pozostałe wymagane etapy 2+1/1+1 pozostają otwarte. Bez zmian źródeł matematycznych, aliasów, katalogu, rejestrów i formalnych statusów. AP-03 i AP-04 nieotwierane ponownie. Nie uruchomiono CI/PDF ani testów resolvera.

Następnie: OP, TO, GKT i dalsze nieprzejrzane skrypty, dokładny skan 93 etykiet z preflight; uzgodnienie mianownika z drzewem, importy, testy, resolver i właściciele przed aktywacją. Bez przedwczesnego usuwania źródeł AA/ALG.
