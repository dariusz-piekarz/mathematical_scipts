# AA-05–08 — ponowny odczyt ostatnich korekt i rozliczenie mapy (08.12.2026)

Właściciel AA-DK01-R3S3-2026-12-08. Przypięte wejście 49f43777722c5c68619196711d0df115abe3cc8c; plan wejściowy 29caf8809fdc0d7c982a0365b577aef0f64d1e86. Cztery bloby AA-05–08 zgodne z raportem 32e813c2c7a1e78de21a5691575f259ebc677bda. Nie powtarzano odczytów AA-05.

## Korekta arytmetyki mapy

Mechaniczny odczyt wierszy tabeli raportu poprzedniego potwierdził 50, a nie 49 pozycji. Liczba 49 w opisie wynikała z omyłkowego zliczenia 20 zamiast 21 pozycji AA-07. Nie dodano żadnej nowej pozycji do tej tabeli. Nie zmieniano raportu historycznego.

| Rozdział | T | E | P | K | O | Razem |
|---|---:|---:|---:|---:|---:|---:|
| AA-05 | 6 | 2 | 2 | 0 | 10 | 10 |
| AA-06 | 3 | 3 | 1 | 3 | 4 | 7 |
| AA-07 | 15 | 0 | 6 | 9 | 12 | 21 |
| AA-08 | 8 | 4 | 0 | 5 | 7 | 12 |
| Razem | 32 | 9 | 9 | 17 | 33 | 50 |

T/E/P to robocze pozycje mapy; część pozycji obejmuje kilka środowisk i nie są to jeszcze formalne jednostki odbioru. K/O to status odczytu poprzedniej iteracji.

## Ponowny odczyt 17 pozycji K

Wiersze na blobach wejściowych tego odczytu. PASS lokalny odnosi się do zakresu korekty, nie do pełnego dowodu wieloetapowego.

| ID | Wiersze | R3 | S3 | Wynik |
|---|---|---|---|---|
| AA06-E01 | 312–352 | PASS | PASS | Dla n≥3 grupa diedralna jest nieabelowa, a C_n×C_2 abelowa; uzasadnienie różności symetrii i działania przez inwersję zachowane. |
| AA06-E02 | 372–413 | PASS | PASS | Definicja F_q poza przykładem ma zakres dla dowolnej pierwszej q; zachowuje się ciało i regułę odwrotności. Wzory afiniczne mają właściwe typy i mnożenie; model 21 elementów nie zmienił się. |
| AA06-T02 | 507–559 | PASS | PASS | Ewaluacja nad dowolnym ciałem, niezerowy wielomian, d=0 oraz d>0, indukcja i pierwiastki pozostałego czynnika; istnieje P rzędu p i jest jedyną taką podgrupą. |
| AA07-P02 | 71–80 | PASS | PASS | Dowolny zbiór S i formalnie rozłączne kopie, inwolucja nie jest jeszcze działaniem grupowym; także S pusty. |
| AA07-T02 | 105–160 | PASS | korekta | Zdanie o stanie stosu r było składniowo niejednoznaczne (prefiks lub jego zredukowana postać). Jawnie r∈W_red(A) jako stan po przetworzeniu liter. Powtórzyć odczyt tej korekty; rachunek i dowody redukcji niezmienione. |
| AA07-P03 | 223–231 | PASS | PASS | Wolna baza jest podzbiorem grupy, z inkluzją spełniającą własność uniwersalną. Rangę definiujemy dla skończonej bazy; nie przesądzamy niezależności rangi od wyboru bazy w tej definicji. |
| AA07-T06 | 348–377 | PASS | PASS | Homomorfizm u ma jawną regułę na iota(s); odwrotny na skończonym nośniku, [s] ustalone, oba złożenia zachowują generatory. |
| AA07-T07 | 444–482 | PASS | PASS | W(B), W_red(B) i sklejenie, redukcja w ustalonym czynniku; wariant stosu zachowuje zredukowanie i nie odwraca kolejności hg. |
| AA07-T08 | 995–1013 | PASS lokalny | PASS lokalny | Kwantyfikacja N i map jest poprawna, rozłączność kul docelowych. Pełny dowód siedmiu etapów pozostaje poza tym odbiorem, nie zaliczać jeszcze T1 całego twierdzenia. |
| AA07-T10 | 1040–1047 | PASS | PASS | Dodatnie k, puste części dozwolone, jeden pusty kawałek dla pustego E. Zwrotność dla pustego zbioru działa. |
| AA07-P05 | 1066–1080 | PASS | PASS | Etykiety I,J skończone, mapa z konkretnej kopii do konkretnej kopii; rozkład bez części dla obu pustych zbiorów, również gdy nie ma etykiet. Utożsamienie z nieetykietowanym przypadkiem zachowuje relację istnienia rozkładu. |
| AA07-T14 | 1239–1254 | PASS | PASS | Wektory F_3^3, iloczyn macierzy rzędu jeden, pusty iloczyn skalarny dla n=1, wszystkie pozostałe czynniki niezerowe z poprzedniej tabeli. Nie ponawiano rachunku tabeli. |
| AA08-T01 | 191–210 | PASS | PASS | Dwie dowolne rodziny w iloczynie, zero, odwrotność i aksjomaty współrzędne; skończone nośniki, I pusty. |
| AA08-T06 | 490–547 | PASS | PASS | Zero w Prüferze, różnica reprezentantów o wspólnym mianowniku; podzielność z rozkładem n=p^sm i odwracalnością m modulo potęga p. |
| AA08-E03 | 549–575 | PASS | PASS | Baza Z-modułu, skończone nośniki i jednoznaczność; niezerowość elementów bazy wynika z jednoznaczności, relacja bc x−ad y=0 oraz x/2 dają sprzeczność. |
| AA08-T07 | 590–649 | PASS | PASS | Typ drugiej pary (T,τ), zbiór relacji z jawnymi kwantyfikatorami, F/N i faktoryzacja, oba odwrotne homomorfizmy. |
| AA08-T08 | 651–710 | PASS | korekta | W dowodzie naturalności pozostawiono niejawne istnienie homomorfizmu na tensorze. Dopisano typ B', indukowaną mapę na ilorazie z f(mB)⊆mB' oraz konstrukcję id⊗f z dwuliniowości. Ponowny czysty odczyt konieczny. |

Zatem 15/17 pozycji K przeszło ponowny odczyt lokalnie bez dalszej zmiany (w tym AA07-T08 tylko sformułowanie), 2/17 wymagało korekty S3. Nie jest to pełne T1 dla wszystkich pozycji.

## Zależności i pokrycie

- AA06-T03: dodatkowy odczyt 735–762 domyka brakujący koniec dowodu o nilpotentności iloczynu Sylowa; c=max c_i, niepusty zbiór czynników w przypadku nietrywialnym. Bez korekt.
- AA07-T03/T04: odczyt 162–209 potwierdza zgodność sklejania, jednoznaczności redukcji i konstrukcji grupy z regułą stosu. Zmiana oznaczenia r nie zmienia funkcji red ani wcześniejszych rachunków. Uzgodnienie zakresu przy czystym odczycie AA07-T02.
- AA07-T05: 223–240, liczba liter i długość zgodna z definicją F_r; nie zmienia się wzór.
- AA07-T11/T12/T13: 1051–1102. Składanie zwykłych rozkładów i rozkładów etykietowanych, przecięcia przy zgodnych etykietach. Dla E=∅ warunek paradoksalności jest spełniony (m=n=1 i dwie puste części; obrazy puste), zgodnie z konwencją. Żadna teza nie przypisuje nieskończoności pustemu zbiorowi.
- AA08-E04: 712–730 (wejście), wartości tensorów i strony działania nad nieprzemiennym R zachowane. Nowa konstrukcja naturalności nie zmienia tych wartości. Nie ponawiano historycznych obliczeń.
- AA07-T08: do pełnego odbioru pozostała kontrola granic i powiązań etapów dowodu, w tym założenia aksjomatu wyboru i konstrukcje grafowe we wcześniejszej części rozdziału. W tej iteracji nie przeprowadzono pełnego odczytu wszystkich środowisk proof.
- AA-05: blob niezmieniony; zachowano dowód poprzednich 10 lokalnych odczytów, bez automatycznego formalnego T1. Nie powtarzano tych jednostek.

## Zapis

| Rozdział | Blob wejściowy | Blob końcowy | Commit |
|---|---|---|---|
| AA-05 | ed23e18a5b4947121cc7789d950df6199cb2bff1 | bez zmian | — |
| AA-06 | a007898e9e1234058c027042ba7590767a237257 | bez zmian | — |
| AA-07 | 2fd7f0d4eea8cf08bf97cac8f84e0286f95008e0 | dbc49abd23774b62a6e7ea849c0abe8db9ffb90b | 3ec1cb761255e57222b62acd0f0dcce9cfabafd2 |
| AA-08 | dc82cdc3c9bc78ee9817744a6a4ac33c029489c3 | 8e16cc48f736f3e73b86622af13b7a57c9d3424d | 03f548b76be5f7b1aacbc425751e46b48bac6330 |

Dwa nowe zapisy odczytano zwrotnie, dokładna zgodność 2/2. Na refie 03f548b76be5f7b1aacbc425751e46b48bac6330 porównano 173/173 etykiet i sekwencje begin/end z wejściem, zachowane; żadnego nowego celu odsyłacza. Globalny mianownik 145 pierwotnych zgłoszeń i 49 z zastosowanymi poprawkami bez zmian. Nie wykonano CI/PDF, nie zmieniono formalnych rejestrów i manifestu. Następny krok: czysty odczyt AA07-T02/AA08-T08, uzgodnienie brakujących granic dowodów (zwłaszcza AA07-T08) i rozliczenie pierwszej stabilizacji na poziomie jednostek; bez powtarzania odebranych rachunków. Nie nadawano formalnego DK-01.
