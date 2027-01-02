# DG4-07 — audyt naprawczy (etap 115)

Data: 02.01.2027. Właściciel: kontynuacja DG/TD, wyłącznie DG4-07. Snapshot `fb087b2390bdaaeac1fb50499b8ecf2a2eb8ba18`. Nie tworzono rozdziału od zera: [zastany kandydat](DG4-07-kandydat-polaczenia-energia-i-instantony.tex), `42cbce5361c94bf593d18a5e324da1489f64b4af` (294 wiersze) → `47582e0f9166b7e3408cd313ee945a30cbec2a8f` (524 wiersze); [przygotowanie etapu 103](DG4-07-R34-zlozenie-2027-01-01.md). R34:15–242, `5d482b3462b16dc02bd1219e11d7b64e0c3f267c` bez zmian.

## Audyt naprawczy

Odczyt obu sekcji, definicji, stwierdzenia z dowodem, obu istniejących przykładów oraz obliczeń w tekście. Naprawy dotyczą uzasadnień i określenia obiektów; żadnego nowego przykładu ani rysunku. Zastosowano „koneksja” z przypomnieniem synonimu „połączenie”, zgodnie z DG-12 i lokalnym planem; nie zmieniano identyfikatorów ani pliku DG4-08.

| Zakres wejściowy | Naprawa |
|---|---|
| Początek, krzywizna | Określono rozmaitość zamkniętą, prawą wiązkę główną, grupę i algebrę, zgodność lokalnych reprezentantów koneksji. Doprecyzowano iloczyn form macierzowych, typ globalnej krzywizny, formy z wartościami w wiązce sprzężonej i jej konwencję. |
| Transformacja cechowania | Wyprowadzono różniczki B i α, wszystkie wyrazy mieszane, równanie Maurera–Cartana i transformację krzywizny. |
| Norma, Hodge, ASD | Uzasadniono niezmienniczość iloczynu, rozszerzenie gwiazdy na formy wiązkowe, ortogonalność, działanie grupy cechowania, sens ilorazu i lokalny zakres określenia instantonu. |
| Przykład lokalny | Jawne współrzędne/metryka/orientacja, jednostka urojona, norma 4 i nieograniczona energia na rosnących sześcianach; nie jest to instanton o skończonej energii. |
| Wariacja energii | Zgodność różnic koneksji i dopuszczalność każdej gładkiej wariacji, miara i iloczyn L², różniczkowanie wielomianu w t, globalny typ D_A i operatora sprzężonego, oba kierunki warunku stacjonarności. Notacja D_A uzgodniona z wyraźnie odmiennym znaczeniem w DG4-08. |
| Liczba Cherna | Wiązka stowarzyszona rangi 2, konwencja wyznacznika i przemienność współczynników parzystych, parowanie i niezależność k od koneksji. Identyfikacja z klasami całkowitymi pozostaje jawnym wynikiem zewnętrznym teorii zespolonej Cherna–Weila, a R27 jest odrębnym wynikiem rzeczywistym. |
| Rachunek energii ASD | Rozpisano ślad w ortonormalnej bazie algebry Liego i znak norm obu części. Minimalność i przypadek równości przy istnieniu ASD, stacjonarność, ograniczenia k=0 i k<0. |
| BPST: krzywizna | Z β=tθ i równania Maurera–Cartana wyprowadzono β∧β=dt∧β−t dβ, a stąd pełną formułę krzywizny; gładkość w zerze, sześć współczynników, orientacja, norma i jawne podstawienia w całce radialnej. Wynik niezmieniony: energia 8π². |
| BPST: sfera | Sklejanie dwóch produktów funkcją h⁻¹ w konwencji s∞=s₀h⁻¹, obliczenie transformacji na przecięciu i w odwróceniu y=q/r², gładkość w nieskończoności, niezmienniczość gwiazdy i gęstości energii przy zmianie konforemnej w wymiarze 4; zachowano orientację i c₂(E)[S⁴]=1. |
 
25 operacji edycyjnych w głównej delcie oraz drobna końcowa korekta fleksji/interpunkcji, nie liczba niezależnych defektów. Odczyt delty utrzymuje oba przykłady, dowód i wnioski; formalny wspólny E3/DG-01 i odrębny DK-01 pozostają do wykonania.

## Rachunek i kontrola techniczna delty

- Wykorzystano wynik etapu 103 dotyczący sześciu współczynników krzywizny BPST, normy i całki radialnej (dane i rezultat niezmienione). Nowe dokładne testy symboliczne (SymPy 1.14) dotyczą zmienionej metody: dla symbolicznych rzeczywistych współrzędnych q, t=|q|², β_i=Im(conj(q)e_i), sprawdzono 6 par × 4 współrzędne kwaternionowe tożsamości β_iβ_j−β_jβ_i=(∂_i t)β_j−(∂_j t)β_i−t(∂_iβ_j−∂_jβ_i). W mapie odwrotnej q=y/|y|² sprawdzono 4 współczynniki × 4 składowe każdej z trzech identyczności: cofnięcie β, znak Im(dy conj(y)) i Im(y d conj(y)), oraz transformację do A∞ dla niezależnego dodatniego parametru L=λ². **72/72 dokładnych asercji**, nie dowód formalny. Rachunki w tekście uzasadniają tożsamości.
- 10/10 etykiet zachowanych bez kolizji wewnętrznej; 4/4 lokalnych odsyłaczy i 9/9 kwalifikowanych wystąpień identycznych jako multizbiory. Zbilansowane środowiska i klamry. 2/2 przykłady, 1/1 dowód, 2/2 sekcje, 0 TikZ.
- Przypięte skanery: math standards `c5ad8265c6a759780b7f42447ea257a9c890bf1f`, terminology `12e51cec5a3c92ce2e97c7751606dbd6dde02162`, chart `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`. Self-testy math/chart PASS; izolowany skan math i chart 0 naruszeń. CLI terminologii pomija ścieżkę sources, dlatego bezpośrednio zastosowano jego wzorce BANNED i COMPANION_MATRIX na całym kandydacie: 0 naruszeń (nie interpretowano files=0 jako zaliczenia).
- Nie uruchomiono formalnego CI/PDF; nie nadano statusów E3/DG-01 ani DK-01. Nie zmieniano mapy 98, formalnych rejestrów i aktów produkcyjnej migracji.

## Zależności

Wszystkie 8 blobów zachowały wartości ze złożenia etapu 103. 9/9 wystąpień zweryfikowano bezpośrednio: etykieta celu występuje dokładnie raz w przypiętym źródle.

| Cel | Blob | Stan źródłowy |
|---|---|---|
| `DG4-01::sec:hodge-four-manifolds` (2 wystąpienia) | `2dec6bac83201eb9cbf8d5266a86d445d6e88f27` | fizyczny |
| `LA-27::sec:lin31-struktura-spinowa` | `a9707a48758aed713e8fb96018e9d0701cd6ee62` | fizyczny |
| `GLR-01::glr:thm:ortogonalna-unitarna` | `d20341e4966ecfae714cda865aba909716e3f601` | fizyczny |
| `GLR-02::glr:ex:nawias-macierze` | `c91820801ff64bdadbde562bc3f93a3a194f60f5` | fizyczny |
| `DG-12::ch:koneksje` | `f48e3bf423b972633da5ea1c541e955cacf11a0c` | fizyczny |
| `TOP-11::sec:klasy-char-16` | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` | fizyczny |
| `DG-14::thm:chern-weil-26` | `e4685386ab2ad555ad4c175cb2ab6d864d59296d` | archiwalny R27, DG-14 |
| `AA-26::aa:st:binary-quaternions` | `29434f168b60212bce0ec56c4c25914a075053c3` | fizyczny |

Odsyłacz DG-14 pozostaje otwarty dla właściciela podstawowego DG zgodnie z etapem 106. Fizyczna obecność celów nie stanowi PASS produkcyjnego resolvera. 11/11 przychodzących wystąpień w sprawdzonych TD4-07, TD4-08 oraz DG4-08 ma nadal cele w DG4-07:
- `TD4-07-kandydat-formy-okreslone-i-przeszkody-wygladzenia.tex`, `9806ce8fa982dc658671823d89bfcf7762fab04a`: 3 (`sec:donaldson-asd`, `eq:donaldson-c2`, `prz:donaldson-bpst`).
- `TD4-08-kandydat-egzotyczne-struktury-gladkie-r4.tex`, `527eb18557a3a9dbe9d0cda2413afaaca801701d`: 1 (`prop:donaldson-energy`).
- `DG4-08-kandydat-przestrzenie-moduli-asd.tex`, `b0a59202372a419ed869e2b4fe341b055310c229`: 7 (`def:donaldson-asd`, `eq:donaldson-c2`, `prz:donaldson-bpst`, `prop:donaldson-energy`).

**Następnie: etap 116 — jeden wspólny E3/DG-01 DG4-07, oddzielne pokrycie teorii i obu przykładów; następnie S3/R3 i odbiór techniczny, DG4-08 osobno.**
