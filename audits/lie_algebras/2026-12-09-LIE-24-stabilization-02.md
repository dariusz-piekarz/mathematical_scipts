# LIE-24 — druga czysta stabilizacja (09.12.2026)

Właściciel: LIE-owner. Odrębny ponowny odczyt wszystkich pięciu grup na blobie 3734c30e487ae00a694d1b50faf1248debc34ab4, commit źródłowy 8dcfed796aed67129901ebfe644142ec93f7ff1d. Pierwszy odczyt udokumentowany w cf78ed207f5df45f115de96cf51ac4a5137825fc. Całe źródło `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex` odczytano ponownie w trzech kolejnych zakresach 1–658, 659–1319 i 1320–1765. 27 jednostek formalnych, 19 dowodów i tekst ciągły. Brak nowych koniecznych napraw, źródło bez zmian. Druga stabilizacja czysta; 2/2 odczyty, nie jest to jeszcze sceptyczny odbiór.

| Jednostka | Wiersz początku | R3 | S3 | Wynik kontroli |
|---|---:|---|---|---|
| lie:def:graded-lie | 29 | PASS | PASS | Nie trzeba skracalności monoidu; jedyność rozkładu wynika z sumy prostej, nie z prawa stopni. Zero ma każdy stopień. |
| lie:def:graded-lie-map | 64 | PASS | PASS | Warunek inkluzji wystarcza, bez założenia surjektywności lub odwracalności homomorfizmu. Wspólne ciało i monoid jawne. |
| lie:def:graded-lie-ideal | 74 | PASS | PASS | Przecięcia są K-podprzestrzeniami, jednorodność nie wymaga by składowe były ideałami. |
| lie:lem:graded-ideal-components | 86 | PASS | PASS | Obie implikacje rozkładu skończonego, zerowanie każdego z_m osobno wprost z sumy prostej. |
| lie:thm:graded-lie-quotient | 111 | PASS | PASS | Istnienie, jedyność gradacji i izomorfizm przestrzeni ilorazowej składowej; podniesienie relacji skończonej i jądro q. Obejmuje ideał zerowy i cały. |
| lie:thm:graded-ideal-generated | 174 | PASS | PASS | Generatory iterowanych nawiasów zawierają S, są jednorodne, a ich rozpiętość jest ideałem; minimalność nie używa skończoności S. Zero i pusty S. |
| lie:def:free-lie | 269 | PASS | PASS | Uniwersalność dotyczy wszystkich liniowych f do algebr Liego nad K, nie zakłada injektywności j. |
| lie:lem:free-lie-uniqueness | 283 | PASS | PASS | Złożenia obu homomorfizmów są identycznościami przez jednoznaczność; nie zakłada się generowania. |
| lie:thm:free-lie-tensor | 332 | PASS | PASS | Przeciwobraz iota(h) przez homomorfizm tensorowy jest podalgebrą, a PBW daje odwrotność tylko na obrazie. Równość dwóch homomorfizmów na V przenosi się przez minimalność L. |
| lie:def:free-lie-set | 406 | PASS | PASS | Funkcje o skończonym nośniku, baza kanoniczna i k_X z określoną dziedziną i przeciwdziedziną. |
| lie:cor:free-lie-set-universal | 421 | PASS | PASS | Przedłużenie z bazy jest liniowe i jedyne, przypadek X pustego daje zerową algebrę, nie K. |
| lie:thm:free-lie-enveloping | 460 | PASS | PASS | Oba złożenia są identycznościami odpowiednio z uniwersalności T i U; ograniczenie Psi jest homomorfizmem Liego. |
| lie:thm:free-lie-length | 505 | PASS | PASS | Nawiasy dodatniej długości nie tworzą składnika stopnia zero; rozpinanie składowej przez nawiasy tej długości, L_1=V, V=0 i skończony wymiar. |
| lie:thm:free-lie-multigrading | 559 | PASS | PASS | Wyprowadzenie bazy tensorowej przez funkcjonały współrzędnościowe nie korzysta z konkluzji PBW; mnożenie dodaje wielostopnie; rozkład składowych i ich rozpinanie. |
| lie:def:word-lex-order | 671 | PASS | PASS | Rozłączna suma X^n, puste słowo, konkatenacja, prefiks i sufiks; porządek ścisły i jego nieścisłe odpowiedniki, przypadek prefiksu. |
| lie:def:lyndon-word | 776 | PASS | PASS | Definicja przez wszystkie właściwe niepuste sufiksy; słowo jednoliterowe spełnia warunek pusty. |
| lie:lem:lyndon-concatenation | 787 | PASS | PASS | Jeśli u jest prefiksem v, v=ut i v<t; jeśli nie, rozstrzyga różna litera. Każdy właściwy sufiks uv zaczyna się w u lub v. |
| lie:thm:lyndon-factorization | 830 | PASS | PASS | Najmniejszy niepusty sufiks jest Lyndon, indukcja zapewnia nierosnący porządek, ostatni czynnik jest minimalnym sufiksem również dla k=1. |
| lie:thm:lyndon-standard-factorization | 902 | PASS | PASS | Minimalny właściwy sufiks jest Lyndon; nierosnąca faktoryzacja prefiksu, sprzeczność z jedynością lub minimalnością; oba czynniki krótsze. |
| lie:def:lyndon-bracketing | 967 | PASS | PASS | Rekurencja po długości daje jedyne wartości w L(V), także jedyną funkcję z pustej dziedziny. |
| lie:lem:lyndon-triangular | 991 | PASS | PASS | Jednakowa długość czynników pozwala porównać iloczyny po pierwszej różnej literze; uv<vu i jedyny współczynnik 1, nie wymaga dzielenia w K. |
| lie:cor:lyndon-independent | 1071 | PASS | PASS | Najmniejszy element skończonego niepustego nośnika nie może zostać skasowany przez większe indeksy; pusta rodzina niezależna. |
| lie:thm:lyndon-tensor-products | 1098 | PASS | PASS | Jednoznaczna faktoryzacja daje P_w; pierwsza zmiana czynnika zwiększa słowo, macierz trójkątna z jedynkami. Skończoność X^n, pusta baza dla V=0 i n>0, jedynka dla n=0. |
| lie:thm:lyndon-basis | 1191 | PASS | PASS | Uzupełnienia w skończonych L_n i liniowy porządek B, odwrócony na części Lyndona; PBW daje sprzeczność niezależności z rozpinaniem U(L) przez P_w, bez wzoru Witta. Rozkład według stopni i niezależność dają bazy składowych. |
| lie:thm:witt-product | 1358 | PASS | PASS | Szereg liczy rodziny wykładników o ustalonym stopniu; d=0 i d^0 jako liczba pustych słów; odwracalność geometrycznych czynników i stabilizacja każdego współczynnika. |
| lie:thm:witt-dimension | 1446 | PASS | PASS | Formalna pochodna i odwrotność; mnożenie przez t zachowuje zgodność współczynników do N, odwrotności także. Dodatnie dzielniki, zamiana skończonych sum i dzielenie przez n w Q; charakterystyka K nie ma wpływu. |
| lie:thm:homogeneous-lie-presentation | 1654 | PASS | PASS | Jawna identyfikacja indeksów generatorów z bazą E, D jest addytywne; jednorodność I i jednoznaczność gradacji. F zeruje I wtedy i tylko wtedy gdy zeruje relacje, przejście przez q jest jednoznaczne, zachowanie stopni dla jednorodnych obrazów. |

## Tekst ciągły, konteksty i przypadki brzegowe

| Zakres | R3 | S3 | Wynik |
|---|---|---|---|
| 1–258 | PASS | PASS | Globalny zakres K i alternujący nawias, lokalne M i g, filtracja z gradacji N0; żaden krok nie wymaga skracalności. |
| 259–658 | PASS | PASS | Realizacja tensorowa i uniwersalna, porównanie z wcześniejszą konstrukcją Serre'a ograniczone do jej hipotez; przeniesiona gradacja U(L) odróżniona od filtracji PBW. |
| 659–953 | PASS | PASS | Skończony alfabet i konwencja prefiksów, rozszerzenie porządku przez symbol bot, zgodność konkatenacji z porządkiem w odpowiednich przypadkach, wielostopień i utożsamienie słów z bazą. |
| 954–1319 | PASS | PASS | Dziedzina b, poprawność rekurencji i uporządkowanych iloczynów, brak zależności od przyszłej formuły wymiarowej. |
| 1320–1591 | PASS | PASS | Typ R[[t]], współczynnikowy charakter rachunku, szereg Hilberta, d=0 i d=1, odwracanie Möbiusa w Q. |
| 1592–1765 | PASS | PASS | Zmiana kontekstu na dowolny X, odróżnienie E i X, określenie D, zgodność stopni z relacjami, puste X i R, most do LIE-25. |

## Zależności i kontrola statyczna

Ponownie pobrano i porównano 9/9 bezpośrednich zależności; wszystkie bloby zgodne z pierwszą stabilizacją: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd, LIE-18 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a, AL-01 c23cdc57f12d5737669fab1ef4cbd558e4bd9424, AL-10 4914539f93225e5a5af56eb6e6d122787408a420, AL-11 569958d13750da3a2c9b71d2fb2a898e44127988, AA-15 19bf1b22781d3e440d7963e5824959e8530512a3, TG-10 462033d9e6ffebe738c4367e6ad4f1e801824e26, TR-03 e5b1265c3025b297b1531df5a8dcdbb91837c40e. Hipotezy PBW, uniwersalności tensorowej i obwiedniej, uzupełniania bazy skończonej i sumy funkcji Möbiusa pozostają spełnione.

34 etykiety, 19 środowisk proof, 62 wystąpienia ref, 34 różne cele ref i 3 kwalifikowane atlasref, wszystkie cele znalezione w źródłach. Kontrola stosu środowisk PASS. Pełny resolver i skan archiwów otwarte, bez CI/PDF/P2, walidatorów lokalnych, formalnego DK-01/E3/DG-01, aktywacji i zmian rejestrów produkcyjnych. Nie dodano przykładów. Pierwsza i druga stabilizacja 27/27, sceptyczny odbiór 0/27. Materiał napisany 24/27, odebrany matematycznie 23/27.

Następnie odrębny sceptyczny odbiór wszystkich pięciu grup LIE-24, na zgodnych źródle i zależnościach; integracja LIE-18–23 niezależnie.
