# RTPC-19 — pierwsza stabilizacja i odbiór przykładów (13.12.2026)

Przydział zgodny z section3.md. Baza 556cd219d8a97e28bf730e6036f72adc7e1e23f3; źródło przed kontrolą 7900416cd77a4a67f75fc7494601a218208b636c. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DG-01 9dd68d40cbea4105bd1e4686c3b3a039d30d6d82, E3 ec7f5e36a0542c077beaf0e4786f6ca21383ae1d. Odczyt całego rozdziału. RTPC-17 72208e8feab3dc4efc91b63307376c4ea37b93b6 zawiera lem:ftc-banach14, def:frechet14 i ma2:thm:frechet-chain; RTPC-21 dafe32ff3c4c72efd46255533518a5ead7933b97 zawiera thm:riemann-existence15a. Cele pozostałych odsyłaczy rozliczone w poprzednich raportach; produkcyjny resolver pozostaje otwarty.

| Jednostka teorii | R3 | S3 | Wynik |
|---|---|---|---|
| ma2:thm:vector-riemann-uniform | PASS matematyka | korekta | Cauchy całek, zupełność, ograniczoność f, epsilon/3; doprecyzowano ciało, ciąg i typ granicy, podział. Czysty odczyt delty potrzebny. |
| ma2:cor:termwise-integral | PASS | PASS | S_N całkowalne przez liniowość, zastosowanie do ciągu sum, oszacowanie reszty. |
| ma2:lem:vector-increment | PASS | PASS | Hahn–Banach nad R dla niezerowego przyrostu, Lagrange na odcinku; nie wymaga zupełności ani ciągłości pochodnej. |
| ma2:thm:uniform-derivative | PASS | PASS | Odcinki z punktem normalizacji, D skończone, jednostajny Cauchy, przejście m→∞, epsilon/3 dla ilorazów, oszacowanie błędu bez globalnego ograniczenia f_n'. Tekst ciągły wariantu lokalnego poprawiono. |
| ma2:cor:termwise-derivative | PASS | PASS | Liniowość i oba warunki dla S_N, pochodne na wnętrzu; ciągłość S na I. |
| rtpc:thm:uniform-frechet-limit | PASS matematyka | korekta wprowadzenia | Wypukłość, rzeczywiste typy, reguła łańcuchowa, zupełność wyłącznie E, Cauchy i reszta epsilon/3, A(x) ciągły liniowy. Typ X,E,U przed definicją; czysty odczyt delty potrzebny. |

| Przykład | Wynik pierwszego odbioru | Rozliczenie |
|---|---|---|
| ma2:ex:termwise-geometric-integral | korekta | Skończona suma geometryczna, reszta N+1, Riemann dla ciągłych wyrazów, przypadek r=0, błąd po całkowaniu; delta do odczytu. |
| rtpc:ex:riemann-pointwise-spike | PASS | Przedział nośnika, dwa trójkąty o polach 1/4, t=0 i t>0, całka granicy zero. |
| rtpc:ex:riemann-incomplete-range | korekta | Wcześniejszy rachunek c00 zachowany: ogon 2^(-N-1), pole 2^(-2j-1), sprzeczność. Doprecyzowano ciągłość f_N i f oraz typ psi_j; delta do odczytu. |
| ma2:ex:uniform-limit-cusp | PASS | Poprzedni rachunek i współrzędne wykresu zgodne; granica pochodnych nieciągła w 0. |
| ma2:ex:derivative-mismatch | PASS | Zachowane rachunki sin(nx)/n i x/(1+nx²); rozróżnienie punktowej zbieżności pochodnych od pochodnej granicy. |
| ma2:ex:derivative-anchor | PASS | Stałe n i x/n, brak wartości granicznej i brak zbieżności jednostajnej na R. |
| tekst ciągły x^n | korekta | Jawnie wskazano granicę na [0,1) i w 1; zgodny dowód lokalnej jednostajności pochodnych. |
| tekst ciągły nx^n | korekta | Dopisano uzasadnienie n2^(-n)→0 i precyzyjny zakres podprzedziałów. |

Wykonano odczyt 6/6 dowodów i 8/8 jednostek przykładowych. Czysty wynik bez korekt: teoria 4/6, przykłady 4/8; zmienione fragmenty wymagają lokalnego odczytu, nie powtórzenia wszystkich rachunków. Zachowano 14 etykiet. 11 lokalnych korekt, bez nowego materiału, bez formalnego E3/DG-01 i bez wydajnościowego CI. Następnie odczyt delt pierwszej stabilizacji, druga stabilizacja i sceptyczny odbiór. Wzrokowy PDF nadal otwarty.
