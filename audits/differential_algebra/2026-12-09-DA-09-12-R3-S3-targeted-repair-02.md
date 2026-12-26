# DA-09–12 — lokalna rewalidacja pierwszej partii i naprawy DA-11–12

Data: 2026-12-09. Właściciel DA. Gałąź da-r3-s3-09-12-repair-20261209. Kontynuacja [pierwszej partii](2026-12-09-DA-09-10-R3-S3-targeted-repair-01.md). Historyczne odbiory zachowane; odczyt wyłącznie zmienionych jednostek oraz odpowiednich fragmentów dowodów, bez ponawiania obliczeń.

## Dowody wcześniejszego odbioru

Rejestr M (blob 5f5793d68cedf0bca62c8ba32e2c148c315a1354) i E (blob cfab4a6c906e5ce0de209eae4f792c9783f8b80e) wskazują dla DA-09–12 zgodne historyczne reviewed_blob z pierwszą diagnostyką oraz statusy lokalnie odebrane (M verified, E3). Dla DA-09 i DA-10 odczytano również raporty 2026-12-08-DA-09-stabilization-02-skeptical-examples.md i 2026-12-08-DA-10-stabilization-02-skeptical-examples.md. W pierwszym odnotowano dokładne rachunki dla n=6,12, w drugim 34/34 asercje dla 7 przykładów. Nie wykonano ich ponownie.

## Odczyt zmienionych grup DA-09–10

PASS w tabeli oznacza wyłącznie lokalny odczyt danej grupy, bez pełnego pokrycia DK-01 i bez awansu w rejestrach. Defekt wykryty podczas odczytu został poprawiony i wymaga jednego odczytu na ostatnim blobie.

| Grupa | R3 | S3 | Uzasadnienie / wynik |
|---|---|---|---|
| 09-01 | PASS | PASS | K, D i q ustalone, T formalna, pierwiastki algebraiczne przy spełnieniu końcowego warunku; zgodne z lematami transportowym i o pierwiastkach. |
| 09-02 | PASS | PASS | Niezerowe q, względnie pierwsze a,b, jednoznaczne współczynniki Laurenta w zadanych punktach. |
| 09-03 | otwarte | otwarte | Doprecyzowano przyporządkowanie A4→4, S4→6, A5→12. Reprezentacja na V w rozszerzeniu PV; stałość wyznacznika i przejście do PSL zgodne z DA-05. |
| 09-04 | PASS | PASS | Warunki na q oddzielone od list; wybór znaku pierwiastka nie zmienia listy dzięki symetrii indeksu, e_c dla każdego c, egzystencjalna teza o P związana z dopuszczalną kombinacją. Rekurencja przytoczona jako część wyniku klasycznego, nie nowy dowód kompletności. |
| 09-05 | PASS | PASS | Dane q, n, d, S, theta i P ustalone; mnożniki Sθ i S²q są wielomianami, a rekurencja wyznacza wszystkie P_i jednoznacznie. |
| 09-06 | otwarte | otwarte | Uzupełniono dowód dla i=n (brak niedozwolonego (-1)!) i i=0 (A_{-1}=0, prawa strona po przeskalowaniu jest P_{-1}). Weryfikacja ostatniej korekty otwarta. |
| 09-07 | PASS | PASS | Separowalność nierozkładalnego czynnika w char. 0 i jednoznaczne przedłużenie D zapewniają niezerowy mianownik i zachowanie wniosku. |
| 09-08 | otwarte | otwarte | Wybór całkowitego x0 zgodnie z dowodem oraz afiniczność po ustaleniu moniczności P; dotychczasowe wyprowadzenie zarodka i rozwiązania pozostaje ważne. |
| 09-09 | PASS | PASS | Formalne potęgi z zespolonym wykładnikiem; podstawienie t=1/x zmienia znak wykładnika. Bez zmiany rachunku równania indycjalnego. |
| 09-10 | otwarte | otwarte | Związano w, doprecyzowano indeks m i zależność E_c od potencjału i n. Nie przeliczano rachunków historycznych. |
| 10-01 | PASS | PASS | Zbiór formalnych pochodnych, porządek i indeksy jawne; porównanie leksykograficzne zachowuje oba warunki. |
| 10-02 | otwarte | otwarte | Typ B_k i pierścień współczynników zgodne z indukcją; poprawiono zgodność gramatyczną sformułowania o istnieniu B_k. |
| 10-03 | PASS | PASS | Zmienna t i współczynnik wiodący ustalone; przypadki f=0 i d=0 zachowane w dowodzie. |
| 10-04 | PASS | PASS | M,L,r należą do R, wykładniki nieujemne całkowite; uzupełnienie do H^N nie wymaga faktoryzacji; pusty zbiór obsłużony. |
| 10-05 | otwarte | otwarte | Dodano definicję ewaluacji w rozszerzeniu E/Q oraz jawne zastosowanie (DA)(a)=D(A(a))=0 w dwóch przykładach. |
| 10-06 | PASS | PASS | Porównanie ciągów rang i równość ustalone, długość ograniczona m; argument minimum i przypadek pusty niezmienione. |
| 10-07 | PASS | PASS | Dla każdej reszty r z algorytmu; dowód korzysta wyłącznie ze świadectwa Mf-r i charakterystyczności. |
| 10-08 | PASS | PASS | Lokalne pierścienie i derywacje ustalone, a=0 w dowolnym rozszerzeniu E/Q; nasycenia i ilorazy pozostają zgodne z wcześniejszymi rachunkami. |

12/18 grup bez kolejnej korekty (lokalny odczyt); 6/18 wymaga odczytu po ostatnich zamianach. Pełne pokrycie DK-01 nadal otwarte. Zależności sprawdzono celowo: DA-05 (0ef9cc1170e2b18b4582edd1788fda6fb99cc9d1) równanie Abela, DA-06 (198ea91818a471c83147d88461ff723a7eed6ed7) klasyfikacja, DA-07 (fe72acde3379541b5b5b4e0b632f837cfd11c1cc) efektywne dane, DA-08 (d2e1eceadeed9992b19aa781904562a02bf4188e) druga gałąź, DA-02 (d6e54d234be6b40d971b64cdc09662ce69fe6ed6) własność uniwersalna, AA-12 (4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e) nasycenie dla zbioru multiplikatywnego bez zera. Są to nowsze bloby niż w historycznych raportach. Nie deklaruje się pełnego uzgodnienia wszystkich zależności.

## Naprawy DA-11–12

| Grupa | Zmiana | R3 | S3 |
|---|---|---|---|
| 11-01 | m i indeksy, pierwiastek, pojedynczy generator, notacja {S,a} | otwarte | otwarte |
| 11-02 | typ a,b, derywacja D_B, zakres i,j | otwarte | otwarte |
| 11-03 | nasycenie h=0, dziedzina f i konwencja potęgi zerowej | otwarte | otwarte |
| 11-04 | r, typy ideałów, zbiory charakterystyczne i H_i | otwarte | otwarte |
| 11-05 | lokalne pierścienie i derywacje w przykładach, powrót do ogólnego R | otwarte | otwarte |
| 12-01 | definicja ewaluacji w dowolnym rozszerzeniu, związanie S,X | otwarte | otwarte |
| 12-02 | m=1, R=K{y}, t formalne przestępne nad Q, derywacja i typ p/q | otwarte | otwarte |
| 12-03 | topologia na X, jednoznaczność zbioru składowych | otwarte | otwarte |
| 12-04 | dziedzina i przeciwdziedzina ewaluacji w E | otwarte | otwarte |
| 12-05 | osobny pierścień R_z, I_K(Y), K{Y}, typ współrzędnych i klas, przypadek pusty | otwarte | otwarte |
| 12-06 | m=n=1, dwa pierścienie, niepustość X,Y, kierunki homomorfizmów | otwarte | otwarte |

W DA-11 wykonano 14 zamian, w DA-12 18 (17 pierwszych i 1 redakcyjna), razem 32. DA-09 i DA-10: dodatkowe 7+3 zamiany. Wszystkie 29 pierwotnych grup mają zapisane poprawki, ale nie są jeszcze w pełni odebrane.

## Kontrola strukturalna i bloby

| Rozdział | Historyczny blob | Blob końcowy | Etykiety |
|---|---|---|---:|
| DA-09 | cd7f029141563e040410b8cc56381a50992a7047 | 8c06f950bace38b5366dc7a0a04290200176bb3c | 25 |
| DA-10 | 229900dd337ee902eab58ceb6a691c7e476d272a | 82d2dd7cba2e6f314954775a06ee726e7f8a81c4 | 24 |
| DA-11 | 600e0f718351243dc29565b7248215cd5553e8e4 | 9d1ef5da9b31b4b56e0d64279995cc202cc33a8d | 15 |
| DA-12 | e406b578c81391f2b2bf1f3bd7f7bb39e654c82f | 525b6b5db3ed01b01fe3d58f380b5c6945fa3ce5 | 18 |

Kontrola statyczna 82/82 etykiet zachowanych, bez duplikatów wewnątrz plików, wszystkie środowiska domknięte. Nowe cele odsyłaczy DA-11→da:thm:differential-reduction i DA-12→da:def:kolchin-zero-set istnieją w sprawdzonych źródłach. Bez lokalnego checkoutu, wykonawczego P2/P3, kompilacji, nowego CI, aktualizacji manifestu i rejestrów formalnych lub integracji z ITER6.

Następnie: jeden lokalny odczyt 6 ostatnio poprawionych grup DA-09–10 i 11 grup DA-11–12, uzupełnienie diagnostyki tekstu ciągłego oraz konstrukcji z uwzględnieniem m.in. jednoznaczności notacji generowania i kolejności wprowadzenia ewaluacji; uzgodnienie zależności i pełnego pokrycia DK-01. Nie ponawiać 12 czystych odczytów, o ile źródła i istotne zależności pozostaną zgodne.
