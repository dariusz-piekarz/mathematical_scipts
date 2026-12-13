# AZ1-25 — pierwsza stabilizacja, partia 1/3 (sekcje 1–2)

10.12.2026. Wejście 15ead6688e9c170a18d4faef13684b0bcbe16ec3; AGENTS 618c1b2f9e100ef6d42383c81d6e18c3a866d656. Przydział AZ I, szkic AZ1-25, plan i raporty. Ponownie pobrano dokumenty §1, DK-01, pilotaż, rejestry i raporty naprawcze. Odrębny odczyt po naprawach: w. 1–504, blob 8e0d4ffef53e6a087cfc66c2c046a9a17f108344 bez zmian. 17 grup i 8 dowodów. 

| Wiersze | Jednostka | R3 | S3 | Wynik kontroli DG-01 |
|---|---|---|---|---|
| 1–18 | Cel i zakres | PASS | PASS | Biholomorfizm przypomniany, wcześniejsze wyniki i granica zakresu jasne. |
| 19–35 | Kontekst i orientacja | PASS | PASS | Przestrzeń rzeczywista C, baza (1,i), iloczyn skalarny i norma zgodne z euklidesową geometrią; S¹ określony. |
| 36–49 | Kąt skierowany | PASS | PASS | Typ A, niezerowe argumenty, wartości w S¹, kąt modulo 2π. |
| 50–64 | Dobre określenie | PASS | PASS | Mianownik dodatni, moduł 1, argumenty istnieją, okresowość; przy równych modułach A=v/u. |
| 65–85 | Konforemność | PASS | PASS | Punktowa różniczkowalność Frécheta, odwracalność, kwantyfikacja po niezerowych wektorach, osobna definicja globalna z przypadkiem pustym. |
| 86–92 | Orientacja i lokalność | PASS | PASS | Nie utożsamia kątów skierowanych z nieskierowanymi ani lokalności z globalną różnowartościowością. |
| 93–154 | Charakterystyka pochodną | PASS | PASS | Różniczka mnożenia przez a≠0 zachowuje A; odwrotnie odwracalność, A(1,i), A(1,1+i) wymuszają b=ita i t=1, C-liniowość i AZ1-02. |
| 155–168 | Konforemność globalna | PASS | PASS | Punktowa równoważność daje holomorficzność, także dla pustego U; bez zbędnego C¹. |
| 169–211 | Skala i wyznacznik | PASS | PASS | Moduł, iloczyn skalarny, macierz [[s,-t],[t,s]], dodatni wyznacznik i granica przez ciągłość modułu. |
| 212–248 | Kąty krzywych | PASS | PASS | Otwarte przedziały, punkt i niezerowe styczne, AZ1-02 stosowalne do rzeczywistej różniczki; aγ'≠0 i zachowanie A. |
| 249–267 | Obszar i biholomorfizm | PASS | PASS | Niepustość, otwartość, spójność, holomorficzność map do obszaru zgodna z AZ1-02; definicja odwrotności. |
| 268–349 | Charakterystyka i odwrotność | PASS | PASS | 1→2→3→1: lokalna różnowartościowość, niezerowa pochodna, lokalna odwrotność z AZ1-09 i zgodność z globalną; g' nie znika, homeomorfizm. |
| 350–381 | Biholomorfizm na obraz | PASS | PASS | U niepusty otwarty zawiera dwa punkty, niestałość, AZ1-10, spójność przez ciągłość i surjekcję, holomorficzna bijekcja. |
| 382–426 | Lokalny biholomorfizm | PASS | PASS | Cztery równoważności, otwarte koło w N, obraz obszar, odwrotna implikacja przez różnowartościowość. |
| 427–445 | Lokalność i globalność | PASS | PASS | Wykładnicza: pochodna niezerowa, okres 2πi; surjekcja na obraz nie wystarcza do globalnej odwrotności. |
| 446–485 | Składanie | PASS | PASS | Zgodne dziedziny i przeciwdziedziny, dwie tożsamości odwrotności, obie reguły łańcuchowe. |
| 486–504 | Identyczność, odwrotność, grupa | PASS | PASS | Identyczność holomorficzna, odwrotność biholomorfizmu, wewnętrzność i łączność składania, element neutralny i odwrotność. |

Bez nowych defektów R3/S3 lub DG-01 w tym zakresie; bez zmian TeX. Sprawdzono 13/13 lokalnych i 18/18 kwalifikowanych wystąpień odsyłaczy sekcji 1–2 (11 różnych kwalifikowanych celów). Zagnieżdżenie środowisk całego szkicu poprawne, 23 etykiet niezmienionych. Bloby bezpośrednich zależności: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85; AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0; AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2; AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65; AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559; AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c. Wykorzystano poprzednią kontrolę kolizji na niezmienionych źródłach. Pełne archiwa, produkcyjny resolver, wykonanie testów i CI/PDF otwarte. Brak nowych przykładów, aktywacji, formalnych awansów i zmian ITER6.

Pierwsza stabilizacja narastająco 17/41 grup, 8/15 dowodów, 2/4 sekcji, 504/1304 wierszy; pełne rundy 0/2. Następnie pierwsza stabilizacja 2/3 — sekcja 3 (10 grup, 5 dowodów).
