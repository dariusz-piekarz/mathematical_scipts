# AP-08 — kandydat migracji, partia 07

Ograniczone przekazanie potwierdzone przez k użytkownika po partii 06. Wpisy koordynacyjne ITER6: AP 262b357, AA ef30eca, ALG 30bc66c. Podstawa gałęzi ap-08-atomic-migration-2026-12-13: 30bc66c8ba72fe7a7cfd77dcbb14d20bbc69b23b. 7/7 wejściowych blobów zgodnych. Żadnej zmiany aktywnych źródeł na ITER6.

| Rozdział | Blob kandydata | Etykiety | Dowody | Przykłady |
|---|---|---:|---:|---:|
| AP-08 | 72b2782236bc620e48d81953c375d6c77cf135b7 | 18 | 12 | 9 |
| AA-22 | d8a7f137c1bb5738c4cdaa1c076403ddc308b3c1 | 0 | 0 | 0 |
| AA-24 | d9f26b95f60a0a8e125294b6eb556af98bb65d2d | 5 | 3 | 2 |
| ALG-01 | 48cf3c79ee0a4e14485f2e5111716bf18f0210e4 | 15 | 15 | 25 |
| ALG-02 | 0c3e19c313d18681e139453ae84fd0f091865c4b | 12 | 16 | 12 |
| ALG-04 | 2accb34ffbb834f8f90eef03e2d175fbd770ed77 | 89 | 53 | 47 |
| AP-07 | 7d775e4f02c377f8eacc9d767e845fc2f2361307 | 19 | 9 | 7 |

AP-08 identyczny znakowo z odebranym szkicem. AA-22 rozdział nawigacyjny na wzór AA-12, zachowuje identyfikatory AA-23+. Trzy archiwa AA-22/ALG-01/ALG-04 identyczne z pierwotnymi blobami. Przeniesiono dokładnie 9+8+1 etykiet, wszystkie pozostałe zachowane. ALG-01 15/15 pozostałych dowodów i 25/25 przykładów identycznych; zachowano konstrukcję ciała ułamków i wcześniejsze przykłady, wydzielono 8 dowodów i 2 przykłady. ALG-04 53/53 dowodów i 47/47 przykładów identycznych; wydzielono jeden dowód. AA-24 1/3 dowodów i 1/2 przykładów identyczne, w pozostałych wyłącznie kwalifikacja odsyłaczy oraz wskazanie AP-08 zamiast AA-22. ALG-02 14/16 dowodów i 12/12 przykładów identyczne, dwa odsyłacze zmienione. AP-07 9/9 dowodów i 7/7 przykładów identyczne, jeden odsyłacz w tekście. W sześciu zmienionych źródłach brak lokalnego ref do przeniesionych etykiet.

Alias 18 nowych kluczy + przepięcie AA-38 w konfiguracji kandydata, commit 20d8251. Katalog AP 8 rozdziałów, AA 26, ALG I 11; master AP uzupełniony. Manifesty AP, AA, ALG I: 7 zmienionych rekordów SHA256 i rozmiarów; implementację SHA256 sprawdzono na wektorze abc oraz na jednym niezmienionym wpisie każdego manifestu. Kolejność ścieżek zgodna z katalogiem. Kandydat po manifestach 6f8da3ea6e17a1b30ae1e23245ce6f0012809f.

Nie uruchomiono CI ani PDF. Do uzgodnienia: monolit ALG i ewentualne inne wejścia, rejestry i inwentaryzacja, regresja migracyjna, rzeczywiste konteksty przypomnień i odsyłaczy po wyodrębnieniu, globalni importerzy/aliasy przez produkcyjny resolver. Żadnych kolejnych audytów odebranej matematyki. Nie otwierać PR przed spójnością pakietu. Formalne E3/DG-01 pozostają otwarte do aktualnego odbioru technicznego.
