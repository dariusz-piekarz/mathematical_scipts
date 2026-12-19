# AP-07 — pokrycie historyczne i lokalne naprawy, partia 03

Zakres: nieaktywny szkic AP-07, wejście adeef151af9d2e28504ff6c4284dda7093ba17f9. AGENTS i plan AP sprawdzone. Nie otwierano odebranych AP-01–06.

## Historia i pokrycie

Raport AA-24 2026-12-05-AA-24-restabilization-skeptical.md (6511a943a985e270c1681afc652518c633ff2b48): 11 dowodów, 9 przykładów, 2+1 na 5966b50b98f2de8ae8c857f15af6707a38968f8a. Raport 2026-12-09-AA-21-24-R3-S3-local-revalidation.md (d9d5117e3a7a7bfe91234c11e8f4bd1e86195c8e): 6/6 zgłoszeń AA-24 na dbdd0982e9f48fe6bb11ab5f34a2d2bb7baf9320; bieżący AA-24 49e3e0dcebe71906fce364886758af8818248e56 różni się od tego bloba wyłącznie odsyłaczem do AP-02, jak wykazano w partii 01.

Porównanie bloków proof przed naprawą: 6/9 znakowo identycznych z aktualnym AA-24 (przechodniość, skończona algebra, lying-over, going-up, nieporównywalność, włókna). Po naprawie pięć identycznych (AA-24 proof 2,3,5,6,7), jeden zmieniony wyłącznie przez jawny odsyłacz do tensora (proof 8). Pozostałe trzy to adaptacja kryterium wyznacznikowego, wydzielony lemat ALG-01, adaptacja maksymalności. Wszystkie 7/7 bloków przykładów są znakowo identyczne z AA-24 (1,2,3,4,5,6,9). Nie przeliczano ich ponownie.

AA-18 aktualny blob 5bf65800d31da64c174159418d994a9b58e75e5d vs historyczny f2c0ed703de75c1b74d52eeeffc8bbd5dd3af16f: pełne twierdzenie aa:tw:tensor-commutative-module wraz z dowodem znakowo identyczne. AP-02 blob 8e3db6109456cea2e30f50360be24672cff09d8e zawiera cel aa:tw:prime-local-correspondence. Pozostałe istotne zależności historyczne, w tym łańcuch odbioru ALG-01, do rozliczenia przed formalnym odbiorem.

## Lokalny odczyt naprawczy

| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| aa:lem:integrality-determinant — nowy fragment | bez nowej usterki | bez nowej usterki | adj(D)D: rozwinięcie względem kolumny, poza przekątną powtórzona kolumna; r=1 pusty minor, r=0 wyłączony wcześniej |
| lem:field-integral | bez nowej usterki | naprawa | jawna suma dla m>=1, rachunek w L, wykładniki nieujemne |
| aa:lem:integral-maximal | bez nowej usterki | naprawa | pierwszość kontrakcji, jawny wzór na homomorfizm ilorazów, dobre określenie i zastosowanie wydzielonego lematu |
| aa:tw:integral-finite-fibers | zachowana treść | naprawa odsyłacza | jawna kwalifikowana własność uniwersalna AA-18; identyczny cel, nie powtarzano dowodu |
| domknięcie całkowite | naprawa uzasadnienia | bez nowej usterki | jawnie A i jedynka należą do zbioru; równanie T-a i domknięcie na działania |

Commit 317435384b6e3d6c3bc6a45093b0a22295968f53, blob 5ed6cdc472840e5124bddac06fb811ecab17217b: 649 wierszy, 19 etykiet, 9 dowodów, 7 przykładów, 13/13 lokalnych ref i 2 kwalifikowane odsyłacze (cele potwierdzone), zbilansowane środowiska; odczyt po zapisie identyczny. Jest to odczyt naprawczy, nie czysty odczyt stabilizacyjny po ostatniej zmianie. Nie nadawano E3/DG-01 ani pełnego DK-01.

## Going-down — propozycja, nie rozszerzenie wykonane

Cztery zapytania wyszukiwarki kodu GitHub (going-down, going down, schodzenie łańcuchów, schodzenia ideałów) bez trafień; wyszukiwarka obejmuje domyślną gałąź, a niekoniecznie ITER6. Uzupełniająco bezpośrednio sprawdzono 13 źródeł ITER6: DA-01/05/09/16/17, TG-01/02/03/07/12/14, MOD-20/25, bez trafień dla wariantów going-down, schodzenia i opuszczania ideałów. Wcześniejsza inwentaryzacja AA/ALG i archiwów nie potwierdziła pełnego dowodu. To nie jest dowód braku w całym Atlasie.

Proponowany wynik: dla rozszerzenia całkowitego dziedzin A⊆B, przy A całkowicie domkniętej w Frac(A), dla pierwszych p⊆p' w A i pierwszego q' w B nad p' istnieje pierwszy q⊆q' nad p. Normalność podstawy jest istotnym standardowym założeniem; nie przenosić automatycznie hipotez going-up. Dodać po zdefiniowaniu normalności, jeśli użytkownik zatwierdzi uzupełnienie. Nie dodano twierdzenia ani przykładów w tej partii.

Następnie: pojedynczy lokalny odczyt naprawionych zakresów zgodnie z zachowanymi odbiorami oraz rozliczenie brakujących dowodów stabilizacji adaptowanego materiału, porównanie historycznych zależności, mapa odsyłaczy i importerów AA/ALG przed migracją. Nie powtarzać niezmienionych dowodów; brak zmian aktywnych źródeł i rejestrów.
