# LIE-24 — pełny audyt naprawczy teorii i R3/S3 (09.12.2026)

Właściciel: LIE-owner. Odczytano całość 1721 wierszy źródła `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex` na blobie 4b9600011a8eb479d7a04669dbaafe6dcb11d373. Odczyt obejmuje 5/5 grup, 27/27 jednostek formalnych (w tym 19/19 dowodów) i tekst ciągły. Naprawy zapisano w commicie 8dcfed796aed67129901ebfe644142ec93f7ff1d, aktualny blob 3734c30e487ae00a694d1b50faf1248debc34ab4. 34 celowane zastąpienia fragmentów; liczba zastąpień nie jest liczbą niezależnych defektów. Nie zmieniono tez twierdzeń ani 34 etykiet. To audyt naprawczy, nie czysta stabilizacja. Wyniki w tabeli dotyczą odczytu wejściowego; „defekt→naprawa” oznacza zapis korekty, nie formalny PASS nowego bloba bez odrębnego odczytu.

## Jednostki formalne

| Jednostka (prefiks lie:) | R3 | S3 | Kontrola / naprawa |
|---|---|---|---|
| def:graded-lie | PASS | PASS | monoid z zerem, skończony nośnik, alternowanie, zero każdego stopnia |
| def:graded-lie-map | PASS | PASS | wspólne K i M, zachowanie nawiasu i stopni |
| def:graded-lie-ideal | PASS | PASS | warunek na nawias i suma prosta przecięć |
| lem:graded-ideal-components | PASS | defekt→naprawa | jawna skończona rodzina z_m i warunek sumy zerowej; terminologia |
| thm:graded-lie-quotient | PASS | PASS | rozpinanie przez surjekcję, niezależność przez jednorodność ideału, jedyność gradacji, izomorfizm składowych |
| thm:graded-ideal-generated | PASS | defekt→naprawa | niejawna notacja [a,W] zastąpiona kwantyfikowanym warunkiem dla w; minimalność, indukcja, przypadek pusty poprawne |
| def:free-lie | PASS | PASS | para i kwantyfikacja wszystkich algebr i odwzorowań |
| lem:free-lie-uniqueness | PASS | PASS | złożenia i jednoznaczność z uniwersalności |
| thm:free-lie-tensor | PASS | PASS | przeciwobraz podalgebry, PBW nad dowolnym K, odwrotność na obrazie, równouprawnienie realizacji |
| def:free-lie-set | PASS | defekt→naprawa | jawny zbiór nośnika funkcji |
| cor:free-lie-set-universal | PASS | PASS | rozwinięcia skończone, jedyność na bazie, pusty X |
| thm:free-lie-enveloping | PASS | PASS | dwa homomorfizmy, identyczności przez obie własności uniwersalne |
| thm:free-lie-length | defekt→naprawa | PASS | wprost uzasadniono rozpinanie każdej składowej nawiasami danej długości i przypadek n=0, potrzebne w dalszych zastosowaniach; gradacja i teza poprawne |
| thm:free-lie-multigrading | defekt→naprawa | defekt→naprawa | jawny nośnik, rozpinanie każdej składowej nawiasami o danym wielostopniu przez porównanie składowych, stopień zerowy; baza tensorowa bez cyklu PBW |
| def:word-lex-order | PASS | defekt→naprawa | określono porządki odwrotne > i >=; prefiks, sufiks, konkatenacja poprawne |
| def:lyndon-word | PASS | PASS | właściwy niepusty sufiks; jednowyrazowość i pusty alfabet |
| lem:lyndon-concatenation | PASS | PASS | osobno właściwy prefiks i sufiksy zaczynające się w u oraz v |
| thm:lyndon-factorization | PASS | PASS | indukcja i najmniejszy niepusty sufiks jako ostatni czynnik; pusta lista |
| thm:lyndon-standard-factorization | PASS | PASS | najmniejszy właściwy sufiks, sprzeczność z jedynością i minimalnością, krótsze czynniki |
| def:lyndon-bracketing | PASS | defekt→naprawa | jawnie w należy do zbioru słów Lyndona w regule rekurencyjnej |
| lem:lyndon-triangular | PASS | PASS | oba iloczyny, długości, multistopnie, uv<vu i brak kasowania 1 także w char 2 |
| cor:lyndon-independent | PASS | PASS | skończony nośnik i najmniejsze słowo, również rodzina pusta |
| thm:lyndon-tensor-products | PASS | defekt→naprawa | jawny zakres k i l_i oraz współczynniki lambda_i; poprawna indukcja zstępująca, pierwsza różna pozycja |
| thm:lyndon-basis | PASS | defekt→naprawa | typ B jako zbioru, definicja porządku nieścisłego przed użyciem, zakres m,k i indeksów; PBW wymaga tylko porządku liniowego, nie dobrego; brak dodatkowych wektorów |
| thm:witt-product | PASS | PASS | liczba słów, jednoznaczność wykładników, skończony wkład, d=0 i pusty iloczyn |
| thm:witt-dimension | PASS | defekt→naprawa | jawne członkostwo F,G,H w Q[[t]], zakres N; rachunek pochodnej logarytmicznej, odwracanie Möbiusa i dzielenie w Q poprawne |
| thm:homogeneous-lie-presentation | PASS | defekt→naprawa | jawny typ odwzorowania na ilorazie i zakres a,b; zastosowanie jawnego przeindeksowania bazy i uzupełnionego rozpinania składowych; minimalność ideału i warunek uniwersalny poprawne |

## Tekst ciągły i konstrukcje poza środowiskami (zakres wejściowy)

| Wiersze / obszar | R3 | S3 | Uwagi |
|---|---|---|---|
| 1–25, wstęp i zakres K | PASS | defekt→naprawa | rozwinięcie skrótu PBW i odsyłacz; przestrzeń wektorowa jako nośnik algebry Liego |
| 51–60, ustalenie kontekstu M | PASS | PASS | dowolny monoid, brak założenia skracania |
| 230–251, filtracje | PASS | defekt→naprawa | jawny rozkład a i zakres n przed konstrukcją filtracji |
| 252–261, motywacja V | PASS | PASS | V przestrzeń nad K |
| 301–324, T(V), A^-, U(h) | PASS | PASS | typy i odsyłacze, injektywność iota |
| 438–452, porównanie z Serre'em | PASS | defekt→naprawa | zakres a w komutatorze; nie przeniesiono antysymetrii do char 2 |
| 627–638, gradacja a filtracja PBW | PASS | defekt→naprawa | jawna Phi i składowe przeniesionej gradacji na U(L(V)) |
| 639–650, skończony alfabet | PASS | PASS | zakres obu sekcji i pusty alfabet |
| 691–749, porządek i multistopień | PASS | defekt→naprawa | typ symbolu dopełniającego, jawny w i n, odsyłacz do monoidu; porządek liniowy i zachowanie przy konkatenacji poprawne |
| 919–927, przejście do rekurencji | PASS | PASS | krótsze czynniki, pusty alfabet |
| 928–940, kontekst bazy | PASS | PASS | słowa jako wektory bazowe i komutator |
| 954–964, dobre określenie b | PASS | PASS | rekurencja i pusta dziedzina |
| 1068–1072 i 1281–1291, pomosty | PASS | PASS | rozpinanie bez wzoru Witta |
| 1292–1329, szeregi formalne | PASS | PASS | działania współczynnikowe, typ R, szereg wymiarów |
| 1546–1561, przypadki d=0,1 | PASS | PASS | zgodność z realizacją i alternowaniem |
| 1562–1610, stopnie generatorów | PASS | defekt→naprawa | istotne S3: X jest zbiorem formalnych generatorów, E zbiorem wektorów bazy; jawna bijekcja X→E, izomorfizm monoidów, składowa L_alpha, D z dziedziną i przeciwdziedziną |
| 1708–1721, zakończenie | PASS | PASS | puste zbiory i most do LIE-25, nie dowodzono przyszłego materiału |

## Zależności i kontrola statyczna

Odczytano wszystkie 9 bezpośrednich zależności na zgodnych blobach: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd, LIE-18 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a, AL-01 c23cdc57f12d5737669fab1ef4cbd558e4bd9424, AL-10 4914539f93225e5a5af56eb6e6d122787408a420, AL-11 569958d13750da3a2c9b71d2fb2a898e44127988, AA-15 19bf1b22781d3e440d7963e5824959e8530512a3, TG-10 462033d9e6ffebe738c4367e6ad4f1e801824e26, TR-03 e5b1265c3025b297b1531df5a8dcdbb91837c40e. 34 różne cele ref (18 lokalnych, 16 zewnętrznych), 3 cele kwalifikowane atlasref potwierdzone w źródłach. 62 wystąpienia ref, 34 zachowane etykiety, 19 proof, zrównoważony stos środowisk. Zaktualizowany standard terminologiczny (blob 4a03c6c7db8f207aebe266e76f1f2d302bec9669) uwzględniono w odczycie.

Brak formalnego DK-01, DG-01, E3, CI/PDF/P2, pełnego resolvera i pełnego skanu archiwów. Nie uruchomiono walidatorów lokalnych, nie zmieniono manifestów ani rejestrów produkcyjnych. Nowy blob wymaga czystych odczytów. Pokrycie napisanego materiału 24/27, odebranego 23/27. Następnie pierwsza czysta stabilizacja wszystkich pięciu grup LIE-24; druga i sceptyczny odbiór odrębnie.
