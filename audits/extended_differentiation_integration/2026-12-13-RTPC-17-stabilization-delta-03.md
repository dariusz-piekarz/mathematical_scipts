# RTPC-17 — stabilizacja delty 3 (13.12.2026)

Przydział: RTPC-17, kontynuacja delty 2, sekcje 1–6. Baza 0a6d52260bd0eb5b4849e64bbd92a380831b472c, wejściowy blob ba1ae6c5509691c95182ea089fcc7718714a2078, nowy blob 5d0f92c23cfc2664075eaa38dba145e85887e53c. Odczyt AGENTS, standardów DG-01, DK-01, E3, CI i raportów partii 1–6; nie zmieniano AM2 ani innych rozdziałów. Odczyt historycznych raportów AF-14/24 i /25, porównanie 47 aktualnych środowisk z 37 historycznymi (normalizacja białych znaków i deklaracji label). Pięć jednostek tekstowo zgodnych na wejściu: def:directional14, def:gateaux14, rem:completeness14, rem:quantifiers14, thm:l1-gateaux14. Nie przenosimy PASS bez kontroli kontraktu.

## Odrębny sceptyczny odbiór jednostek (bez zmian tych jednostek)

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| def:directional14 | PASS | PASS | Dwustronna granica dla niezerowych t; otwarta dziedzina zapewnia istnienie ilorazu w otoczeniu zera, także dla h=0. Nie wymaga się liniowości ani ciągłości. |
| def:gateaux14 | PASS | PASS | A ograniczony, rzeczywiste ciało i wszystkie kierunki; dwa takie operatory są równe na każdym h, w tym w przestrzeni zerowej. |
| rem:completeness14 | PASS | PASS | Definicje i granice w przestrzeni unormowanej, nie konstrukcja granicy dowolnego ciągu Cauchy'ego; późniejsze całkowanie wektorowe z zupełnością. |
| rem:quantifiers14 | PASS | PASS | Ustalenie kierunku przed granicą nie zapewnia jednostajności; kontrprzykład AM2 pozostaje w niezmienionym kontekście. |
| rtpc:prop:directional-homogeneity | PASS | PASS | Po dwóch czystych odczytach: ujemne skalary nie zmieniają dwustronności, zerowy skalar nie wymaga dzielenia, obie trajektorie w jednym otoczeniu Lipschitza; oszacowanie nie implikuje addytywności. |
| ex:quadratic14 | PASS | PASS | Po odczycie delty 2: norma maksimum i skalowanie wykluczają nieuzasadnione założenie o ograniczoności B; dla niesymetrycznego B dwa różne składniki pochodnej, przypadki zerowe, kwadrat normy tylko rzeczywistego H. |
| ex:derivative-noncontinuous14 | PASS | PASS | Po odczycie delty 2: pochodna w 0 i w każdym punkcie niezerowym; ciąg dodatnich x_n ma prawidłowy indeks, nieciągłość pochodnej nie przeczy różniczkowalności w 0. |

Cztery historyczne jednostki teoretyczne: zachowane dwa odczyty AF-14, uzupełnione sceptyczne potwierdzenie na zgodnym kontekście. Jednorodność: 2+1. Dwa przykłady: 1+1 na aktualnych jednostkach, bez ponawiania historycznych rachunków. Z wcześniejszymi dwoma przykładami delty 2 i przejętym przykładem AM2-15 daje to 5/11 jawnych przykładów z rozliczonym odbiorem merytorycznym; E3 nadal otwarte, także rachunki w tekście. To odczyty lokalne, nie niezależna recenzja ludzka.

## Korekty konieczne i otwarte odczyty

- thm:l1-gateaux14: S3 — funkcja znaku i ciągi e_n zdefiniowane przed użyciem, t rzeczywiste niezerowe; R3/DG-01 — jawny argument jednostajnego oszacowania ogona i skończonej sumy zamiast alternatywnego nieudokumentowanego odwołania do zbieżności zmajoryzowanej. Nie zmieniono tezy ani historycznego rachunku. Uwaga o zerowej współrzędnej korzysta z jawnie zdefiniowanego e_n. Odbiór po zmianie otwarty.
- lem:ftc-banach14: S3 — jawnie F'=L(F,R) z normą operatorową przed zastosowaniem Hahna–Banacha; zachowany cały argument o sumach i całce. Odbiór zmienionego fragmentu otwarty.
- prop:chain-fails14, prop:sum-linear14, thm:chain14, thm:bilinear14, def:c1-14, thm:mean-value14 i jednostki sekcji 6: w tym odczycie sprawdzono kontrakty odpowiednio ciągłości funkcji poza zerem, reszt w przestrzeniach unormowanych, przypadku k=0, normy maksimum, ciągłości Df oraz całkowania tylko w przestrzeni Banacha; nie przypisano im fikcyjnego pełnego 2+1. Pozostałe delty sekcji 7–9 i rachunki w tekście otwarte.

## Technika

57 deklaracji etykiet, identyczne uporządkowane listy etykiet, odsyłaczy i znaczników środowisk przed/po. Brak lokalnego checkoutu. Przebiegi na poprzednim commicie źródła 4970392: 49118746319 (FA-14 migrated), 49118746325 (regresje migracyjne), 49118746321 (resolver) completed/success; 49118752497 (grading terminology) completed/failure, krok kontroli zmienionych polskich źródeł TeX; inny przebieg tej bramki 49118746315 completed/success. Przyczyna nieustalona, nie przypisano jej RTPC. Nie nadawano nowego PASS CI/PDF na zmienionym blobie, ani E3/DG-01.

Następnie: celowany odczyt dwóch poprawek, brakująca stabilizacja i sceptyczny odbiór pozostałych jednostek RTPC-17 (zwłaszcza sekcje 7–9), następnie odbiór techniczny i PDF. Nie ponawiać odebranej matematyki AM2 ani rozliczonych jednostek.
