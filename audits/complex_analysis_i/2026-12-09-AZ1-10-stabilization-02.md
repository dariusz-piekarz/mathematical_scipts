# AZ1-10 — druga czysta stabilizacja teorii

Wejście bb3a9ca414d839761220d7980f5b3bdafcc3cafe, blob b506b344ca33b8b432a6d1a23c233954abb1695f, identyczny z pierwszą stabilizacją. Drugi odrębny odczyt 15 grup. Weryfikacja hipotez, przypadków granicznych i lokalnych łańcuchów dowodowych.

| Grupa | R3 | S3 | Drugi odczyt |
|---|---|---|---|
| 1. Wstęp | PASS | PASS | Notacja koła, O(U), domknięcia i brzegu ustalona przed użyciem; obszar niepusty. |
| 2. Funkcja całkowita | PASS | PASS | Dziedzina dokładnie C; ograniczoność globalna z jednym M skończonym, w tym 0. |
| 3. Liouville | PASS | PASS | Kwantyfikatory: ustalone n≥1, każde r>0 skończone, to samo M i a_n. Nie całkuje się na nieskończonym okręgu. AZ1-09 zapewnia rozwinięcie na C; oszacowanie na otwartym kole pochodzi z granicy mniejszych promieni w AZ1-08. Nie ma zależności wstecz od Liouville'a. |
| 4. ZTA | PASS | PASS | Odczyt AZ1-03: wzrost modułu wielomianu, minimum na zwartym kole i lemat d'Alemberta, bez Liouville'a i zasady minimum z AZ1-10. |
| 5. Moduł i ekstrema | PASS | PASS | A może być pusty: ograniczoność wtedy automatyczna, żaden punkt maksimum; lokalne ekstrema tylko dla c∈U. Definicje obejmują funkcje stałe. |
| 6. Mocna zasada maksimum | PASS | PASS | Rozdzielono f(c)=0 i niezerową wartość przed dzieleniem. Okrąg o promieniu s=r/2 leży wewnątrz zbioru lokalnego ograniczenia, nie na jego brzegu. Rzeczywista część całki daje całkę H równą 0; ciągłość względna na zamkniętym przedziale i nieujemność wykluczają dodatnią wartość nawet na końcach. Re g=1 i |g|≤1 wymuszają g=1. Punkt skupienia okręgu leży w U; tożsamość z AZ1-09, nie zasada otwartości z późniejszej sekcji. Odczyt dowodu wartości średniej w AZ1-08 potwierdza niezależność od maksimum modułu. |
| 7. Słaba zasada maksimum | PASS | PASS | Wniosek dla niestałej funkcji także nieograniczonej; dodatkowe założenie ograniczoności występuje tylko przy skończonym supremum. |
| 8. Maksimum brzegowe | PASS | PASS | Nie zakłada się gładkości ani spójności brzegu. Domknięcie i brzeg niepuste zwarte. Maksymalizator wewnętrzny daje stałość całej funkcji na domknięciu, nie jedynie stały moduł. |
| 9. Minimum modułu | PASS | PASS | Odwracanie wyłącznie na kole bez zer, nie na całym U; dodatnia wartość minimum lokalnego wystarcza. Holomorficzność odwrotności z AZ1-02, maksimum i identyczność w prawidłowej kolejności. |
| 10. Uwaga o zerze | PASS | PASS | Nie wyciąga się wniosku o stałości przy minimum zerowym; zakres poprzedniego twierdzenia zachowany. |
| 11. Minimum brzegowe | PASS | PASS | Dopuszczono zero na brzegu, wykluczono tylko w U; nie korzysta się z ciągłości 1/f na domknięciu. W przypadku minimizatora wewnętrznego identyczny argument przedłużenia stałości jak wcześniej. |
| 12. Otwartość | PASS | PASS | Definicja GT-03 dotyczy obrazów otwartych w C, nie względnie w samym obrazie. Równoważność dwóch topologii dla A wynika z otwartości U. |
| 13. Otwarte odwzorowanie | PASS | PASS | Dla każdego A i każdego w∈f(A) wybiera się c i następnie W⊂A. Lokalna niestałość na A wynika z identyczności na większym spójnym U. Odczyt lokalnej postaci: rozkład zera, lokalny pierwiastek przez Log, odwracalność współrzędnej z AZ1-02/08; W otwarte jako przeciwobraz koła. Liczba przeciwobrazów z AM1-19 daje równość obrazu z kołem, także gdy m>1. Nie użyto globalnej otwartości ani Rouchégo. |
| 14. Składowe spójne | PASS | PASS | Dowolna liczba składowych, w tym zero; suma otwartych obrazów bez założenia skończoności. Stałe ograniczenie na jednej niepustej otwartej składowej wystarcza do zaprzeczenia otwartości. |
| 15. Lokalna odwrotność i różnowartościowość | PASS | PASS | Warunek f'(c)≠0 dotyczy jednego punktu i otoczenia w U. Nie jest hipotezą globalnej otwartości; oba wcześniejsze wyniki pozostają w AZ1-09. |

Kontrola lokalnej acykliczności: AZ1-08 → AZ1-09 → Liouville; AZ1-08 + AZ1-09 → maksimum → minimum; AZ1-02/03/08 + AM1-19 → lokalna postać i liczba przeciwobrazów AZ1-09 → otwartość AZ1-10. W odczytanych dowodach nie ma użycia późniejszych tez. Skan kwalifikowanych odsyłaczy ośmiu sprawdzonych źródeł nie wykazał odsyłaczy do AZ1-10/11/17. To nie jest globalny audyt cykliczności atlasu.

Statyka PASS: 9 różnych etykiet, 7 dowodów, 7 lokalnych i 18 kwalifikowanych wystąpień (16 różnych kwalifikowanych celów); brak kolizji z ośmioma źródłami, błędów zagnieżdżenia i brakujących lub przyszłych lokalnych celów. Osiem zależności identycznych z repair-01; GT-03 zgodny z ITER6 7648b9e498183cfbd097e88183dc212e90891591.

Druga czysta stabilizacja 15/15, R3 i S3 osobno 15/15; 2/2. Bez zmian TeX, nowych przykładów, CI, aktywacji i formalnych awansów. Pełne archiwa, wykonawczy resolver i formalne odbiory otwarte. Następnie odrębny sceptyczny odbiór wszystkich 15 grup.
