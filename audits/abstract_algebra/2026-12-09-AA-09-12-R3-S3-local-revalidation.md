# AA-09–12 — naprawy R3/S3 i jednorazowa rewalidacja

Właściciel AA-DK01-R3S3-2026-12-08. Wejście 36c95a34eff317b568ff7874e62f8db377c6e8c2. Diagnostyka ab69d6c0545cb37797c3451ba8fd7687d177db48 (blob fb221c65dbd50d26243a8aefd17252d4a2ee47fd). Obowiązuje decyzja 09.12.2026 (AGENTS.md §5.1): jeden lokalny odczyt zmienionej jednostki po naprawie, bez ponawiania historycznych E3/DG-01 i bez stabilizacji 2+1/1+1. Oba rejestry na wejściu potwierdzają E3 i verified dokładnie na wszystkich czterech blobach diagnostycznych.

| Rozdział | Blob uprzednio odebrany | Blob po naprawie | Commit źródła |
|---|---|---|---|
| AA-09 | ee2571b14268c5b02146afc91da7cea83eb03fa7 | 8942c64cfaeb7bff5570e19f5d1052242afff12d | e38049f14b72b32da4b89e460cd243e101420be9, 20c590cca7b46c28d51f922a962e453cf79f4cac |
| AA-10 | 5fa370873608b7ff6220eb9c90ebb7d2fa6a21bc | e7a13ad6524df53e714e6a92c4d5f7c3aa6e8690 | 819ff67fd7a7fee689ae1298707231e6dedec860 |
| AA-11 | 2f2acd42686a863c26294c0dcdf44ccad76a0954 | b8c48771938d580e89fa2ee156f26ee61efec402 | a8b5bab43019f86dcfad771193a796cfc191a998 |
| AA-12 | 3b434de8c555b8ed7c86141e4f25947a94a77f74 | 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e | 4737467bd06e86bd701d74c34d2382ef45a8d6ba |

## Rewalidacja na zapisanych źródłach

Wiersze końcowe na powyższych blobach. Zakresy łączą sformułowanie z odpowiadającym mu dowodem lub rozwiązaniem. PASS oznacza lokalne potwierdzenie poprawności i usunięcia zgłoszonego defektu, nie nowy pełny audyt DK-01 rozdziału. 

| ID | Wiersze | R3 | S3 | Wynik jednorazowego odczytu |
|---|---|---|---|---|
| AA09-01 | 16–49 | PASS | PASS | Reguła mnożenia klas i formalnych par ustalona przed obliczeniem; epsilon=(0,1), kwadrat zero, równanie redukuje się do a²=1 i 2ab=0. Identyfikacja z ilorazem jest zapowiedziana po definicjach, reguła odpowiada obcięciu wyrazów od stopnia 2. |
| AA09-02 | 228–276 | PASS | PASS | Zachowanie jedynki, typy indeksów, addytywne wielokrotności. Niezależność od reprezentanta i jedyność, reguła mnożenia zachowana, także dla R zerowego. |
| AA09-03 | 309–319,337–345 | PASS | PASS | Typ odwrotności, niezerowych dzielników, dodatnie całkowite potęgi. Przy odczycie wskazano brak jawnego nazwania R w definicji dziedziny; dopisano R i odczytano raz tylko tę definicję na 20c590c, bez ponawiania pozostałych. |
| AA09-04 | 363–393 | PASS | PASS | Macierze E_ij mają określone rozmiary i wpisy; rachunki zachowują poprawność, w iloczynie współrzędnym oba idempotenty niezerowe i mają iloczyn zero. |
| AA09-05 | 421–432,509–529 | PASS | PASS | Kwantyfikatory homomorfizmu, skończona suma z pustym przypadkiem; dowód ideału generowanego zachowuje poprawność (różnice i mnożenie przez skalar zachowują zbiór skończonych sum). |
| AA09-06 | 702–720,742–783 | PASS | PASS | K jest ciałem; jądro ewaluacji i maksymalność/pierwszość zachowane. CRT na iloczynie z działaniami współrzędnymi, s całkowite, nie zmienia konstrukcji e_i, surjekcji ani indukcji. |
| AA10-01 | 60–71 | PASS | PASS | Dodatni NWD tylko dla niejednocześnie zerowych, przypadek (0,0) zgodny z wcześniejszym lematem. |
| AA10-02 | 123–150 | PASS | PASS | g niezerowy, f=0 osobno, odejmowanie wiodącego wyrazu ma sens, reszta zerowa nie wymaga stopnia, suma czynników daje iloraz, terminacja po nieujemnych stopniach. Dotychczasowy rachunek zachowany. |
| AA10-03 | 362–397 | PASS | PASS | Kwantyfikatory podzielności, rozkład w UFD, skończona niepusta rodzina, jednostki jako puste listy czynników; porównanie krotności poprawne. |
| AA10-04 | 487–518,521–562 | PASS | PASS | Hipotetyczny generator jest niezerowy, pomocnicze u,v rozłączne oznaczeniowo, stopnie całkowite niezerowych wielomianów, f_i w K[x,y]. Norma na Z[sqrt(-5)] ma wskazany pierwiastek i typ; wcześniejsze rachunki norm zachowują ważność. |
| AA11-01 | 12–31 | PASS | PASS | Formalne ciągi i splot, nieujemne całkowite indeksy, skończony zapis także zera; nie zmienia reguł działań używanych w dotychczasowym dowodzie aksjomatów. |
| AA11-02 | 175–192,254–267 | PASS | PASS | Istnienie q zamiast nieokreślonej podzielności, R zerowy osobno, dzielenie przez unormowany czynnik w pozostałych przypadkach. Wskazane klasy [2]_8 i [4]_8 są niezerowe, ich iloczyn zero. |
| AA11-03 | 214–252 | PASS | PASS | Interpolant i dwa porównywane wielomiany mogą być zerowe. Ograniczenie stopnia i liczby pierwiastków stosowane tylko do niezerowego wielomianu; jądro bez zmian. |
| AA11-04 | 295–313,421–500,576–621 | PASS | PASS | Jawne zanurzenie współczynnikowe, działa ze splotem i jest iniekcją. W powiązanych zastosowaniach usuwania mianowników, stowarzyszenia, Gaussa i Eisensteina równości między R[x] i K[x] mają określone znaczenie; historyczne dowody poprawne. |
| AA11-05 | 502–561,623–640,790–803 | PASS | PASS | Odsyłacz do iterowanej konstrukcji; n dodatnie całkowite, skończone F wielowskaźników, pusta suma. Dowód Gaussa przez iterację bez zmian; minimalny unormowany nierozkładalny wielomian określony, jedyność przez Bézouta. |
| AA12-01 | 19–26,94–114,210–238 | PASS | PASS | R zerowy dopuszczony jak AA-09, I=R i iloraz zerowy, przecięcie pustej rodziny R; istniejące dowody obsługują przypadki. Lokalizacja i ideał pierwszy same wykluczają odpowiednie degeneracje. |
| AA12-02 | 240–254 | PASS | PASS | K ciało, m,n dodatnie całkowite, I ideał określonego pierścienia. V_K(I) jawne, obie inkluzje wynikają z definicji i braku niezerowej nilpotentności. Korespondencja dla ciała algebraicznie domkniętego ma właściwą dziedzinę i przeciwdziedzinę. |
| AA12-03 | 284–308 | PASS | PASS | R,S i pełna relacja na parach; przykład modulo 6 nadal obala przechodniość, bez zmiany rachunku. |
| AA12-04 | 478–506 | PASS | PASS | Istnienie reprezentanta z licznikiem w I; dowód zamknięcia przez wybór takich reprezentantów, mianowniki w S; nie narzuca warunku każdemu reprezentantowi. |
| AA12-05 | 692–782 | PASS | PASS | Jawne typy a,s, naturalna mapa na ciele reszt. Niezerowy mianownik i skrócenie modulo P, surjekcja i jądro jak w istniejącym dowodzie. Diagram komutuje na a przez (a+P)/(1+P). |
| AA12-06 | 913–937 | PASS | PASS | Skończone sumy formalne o skończonych nośnikach, zgodność operacji przy dołączaniu zmiennych; podstawienie zerowe jest homomorfizmem na pierścień pozostałych zmiennych, daje sprzeczność x_{n+1}=0. |

21/21 zgłoszeń pierwotnych z zastosowaną poprawką i lokalnym odczytem. 46 operacji zamiany (16 AA-09 z ostatnim doprecyzowaniem, 11 AA-10, 10 AA-11, 9 AA-12). Porównanie całych znaczników label/begin/end na 4737467: 140 etykiet (41+26+37+36) i sekwencje zachowane. Ostatnia zamiana AA-09 zmienia jedynie nazwanie R bez zmiany etykiet/środowisk; odczyt zwrotny zgodny. Cztery nowe cele ref istnieją. Nie ponawiano E3, DG-01 ani rachunków historycznych, nie uruchamiano CI/PDF. Nie odświeżano manifestu ani formalnych rejestrów: dawne odbiory merytoryczne pozostają ważne, aktualne wejścia techniczne do rozliczenia zbiorczego. Nie przypisujemy dawnym przebiegom CI nowych blobów. Nie deklarujemy formalnego pełnego DK-01 wszystkich niezmienionych jednostek na podstawie tych odczytów.

Bilans kampanii: 70/145 pierwotnych zgłoszeń z zastosowanymi naprawami. Następna partia AA-13–16 (22 zgłoszenia) według raportu 56c11d9fa74e8ebabb1c258eb6615089236b2170; tylko naprawa i jeden lokalny odczyt.