# DA-05–08 — odczyt trzeciej partii i inwentaryzacja DK-01

Data 2026-12-09; baza 5bd95024c932ccf7e10eaf1be900614330bd7436. Odczyt 33 zamian trzeciej partii; lokalna poprawność sprawdzona, dalsze doprecyzowania oznaczono jako otwarte na nowych blobach. Historyczne E3 i DG-01 bez zmian. Dowody historyczne: osobne raporty 2026-12-07-DA-05/06/07-technical-acceptance.md, 2026-12-08-DA-08-technical-acceptance.md; bloby odpowiednio 2260abeb4b78e216e70a178743204965bd02cc3a, dc0bf0a7709c8dd3ef5ade9c6ebe4a743f9e3e0a, 6f566dc4cdb5943e4199c7575a29ed6a5ef679ed, 177f830939264ee79f6dbcace3767b20d3b170c9. Poprzednie trzy raporty napraw dokumentują pierwsze 72 zamiany.

## Wynik odczytu trzeciej partii

- DA-05: po doprecyzowaniu K,L,n,A,U tożsamość Jacobi-Abela działa nad L; układ towarzyszący wynika z kolejnych pochodnych (doprecyzowano opis zer); algebra zmiennych formalnych i odwracalność wyznacznika są określone; Dt=0 daje nową stałą; topologia grupy i ciało E^H zgodne z odpowiedniością. Zarodki w 0 i 1 zapewniają istnienie wskazanych funkcji, różniczkowanie i naturalne zanurzenie K; t przestępny pozwala na minimalność liczby wyrazów lub stopnia, t algebraiczny jest pierwiastkiem T^m-x, F'=e^{-x²} na odcinku lub lokalnie, brak nowych stałych z ciała zarodków. Wprowadzono dalsze doprecyzowanie m i zakresu istnienia PV oraz ilorazu grupy.
- DA-06: A=0 daje zerowe residua, T jest stałą dla B=1; dla B niestałego iloczyn czynników w z jest poprawny także przy A=0. Efektywność wymaga reprezentacji, nie dowolnych nazw stałych. Różniczka w przykładzie całki względem x i dowolna stała C poprawne na spójnym U. Iloraz z'/z w ciele zarodków jest określony dla niezerowego zarodka także przy zerze wartości z. Doprecyzowano definicję efektywności, notację współczynników, zakres klasyfikacji i zestawienia.
- DA-07: wyraz wiodący kwadratu przy rzędzie m>=2 nie kasuje się, dla nieparzystego k>=3 lista pusta na mocy poprzedniego lematu; z=x-a wiąże potęgi lokalne. Część wielomianowa q, nie R, ma stopień 2. D(t)=1/(2t) dla t²=x i rachunek Riccatiego jest zgodny z DA-06. W połączeniu PV w_i'=-rw_i, iloraz stały daje niezerowe z i niezmienniczą prostą. Doprecyzowano rho, typ P, u w przykładzie, parametryzację i warunek efektywności.
- DA-08: lista E_infty jest skończonym podzbiorem Z, obydwa znaki są niezależne od wyboru pierwiastka. Na jednospójnym U bez 0 logarytm istnieje; potęgi z jednej gałęzi zachowują reguły różniczkowania i obliczone r±. W ustalonym domknięciu E oba sprzężone pierwiastki istnieją, argument z w_i i stałymi zachowuje poprawność. Doprecyzowano dobrze określony rząd, współczynniki lokalne, parametry przestrzeni V i indeksy w zastosowaniu Galois.

## Inwentarz jednostek formalnych

Nie jest to automatyczny PASS: dla jednostek niezmienionych w ostatniej partii uzgodnić pokrycie z wcześniejszymi odczytami, nie powtarzać odebranych dowodów. Dla jednostek oznaczonych jako otwarte wykonać jeden lokalny odczyt.

### DA-05 (0ef9cc1170e2b18b4582edd1788fda6fb99cc9d1)

| Etykieta | Rodzaj | R3 | S3 |
|---|---|---|---|
| aa:def:pv-fundamental | definicja | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:pv-solutions-constants | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:st:pv-abel-determinant | stwierdzenie | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:pv-companion | przyklad | otwarte po naprawie | otwarte po naprawie |
| aa:def:pv-differential-ideal | definicja | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:def:pv-extension | definicja | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:pv-existence-uniqueness | twierdzenie | otwarte po naprawie | otwarte po naprawie |
| aa:uw:pv-existence-cited | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:uw:pv-new-constants | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:def:pv-group | definicja | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:pv-automorphism-matrices | twierdzenie | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:pv-algebraic-group | twierdzenie | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:uw:pv-algebraicity-cited | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:pv-correspondence | twierdzenie | otwarte po naprawie | otwarte po naprawie |
| aa:uw:pv-correspondence-cited | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:pv-multiplicative | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:pv-additive | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:pv-cyclic | przyklad | otwarte po naprawie | otwarte po naprawie |
| aa:prz:pv-harmonic | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:def:pv-liouvillian | definicja | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:pv-liouvillian-criterion | twierdzenie | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:uw:pv-lie-kolchin | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:pv-erf-liouvillian | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:pv-airy-riccati | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:pv-airy-group | twierdzenie | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:uw:pv-airy-deep-inputs | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |

Zmiany ostatniej partii: aa:prz:pv-companion; aa:tw:pv-existence-uniqueness; aa:prz:pv-cyclic; aa:tw:pv-correspondence.

### DA-06 (598ef24584ddc13b2ef994f2c8528fddfe468abe)

| Etykieta | Rodzaj | R3 | S3 |
|---|---|---|---|
| aa:def:effective-constants | definicja | otwarte po naprawie | otwarte po naprawie |
| aa:tw:rational-integration-algorithm | twierdzenie | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:def:hermite-rational | definicja | otwarte po naprawie | otwarte po naprawie |
| aa:prz:hermite-example | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:rothstein-trager | twierdzenie | otwarte po naprawie | otwarte po naprawie |
| aa:prz:rt-example | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:risch-poles | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:risch-polynomial-h-algorithm | twierdzenie | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:risch-e-success | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:risch-gauss-decision | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:uw:full-risch-scope | uwaga | otwarte po naprawie | otwarte po naprawie |
| aa:lem:kovacic-normal-form | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kovacic-riccati | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:kovacic-classification | twierdzenie | otwarte po naprawie | otwarte po naprawie |
| aa:uw:kovacic-citation | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kovacic-rational-poles | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:kovacic-polynomial-rational-decision | twierdzenie | otwarte po naprawie | otwarte po naprawie |
| aa:prz:kovacic-polynomial-success | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kovacic-quadratic-example | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kovacic-airy | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |

Zmiany ostatniej partii: aa:def:effective-constants; aa:def:hermite-rational; aa:tw:rothstein-trager; aa:uw:full-risch-scope; aa:tw:kovacic-classification; aa:tw:kovacic-polynomial-rational-decision; tekst:Zestawienie.

### DA-07 (fe72acde3379541b5b5b4e0b632f837cfd11c1cc)

| Etykieta | Rodzaj | R3 | S3 |
|---|---|---|---|
| aa:def:kov-rational-laurent | definicja | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:uw:kov-rational-effective | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kov-rational-local-orders | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kov-rational-local-candidates | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov-rational-high-pole | przyklad | otwarte po naprawie | otwarte po naprawie |
| aa:lem:kov-rational-normal-form | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:st:kov-rational-P-equation | stwierdzenie | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kov-rational-infinity | lemat | otwarte po naprawie | otwarte po naprawie |
| aa:tw:kov-rational-complete-algorithm | twierdzenie | otwarte po naprawie | otwarte po naprawie |
| aa:uw:kov-rational-not-all | uwaga | otwarte po naprawie | otwarte po naprawie |
| aa:prz:kov-rational-simple | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov-rational-double | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov-rational-movable | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov-rational-negative | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov-rational-fourth | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |

Zmiany ostatniej partii: tekst:Nieskończoność; aa:lem:kov-rational-infinity; aa:prz:kov-rational-high-pole; aa:tw:kov-rational-complete-algorithm; aa:uw:kov-rational-not-all.

### DA-08 (d2e1eceadeed9992b19aa781904562a02bf4188e)

| Etykieta | Rodzaj | R3 | S3 |
|---|---|---|---|
| aa:def:kov2-quadratic | definicja | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kov2-trace-discriminant | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kov2-trace-equation | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:uw:kov2-quadratic-versus-rational | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kov2-symmetric-square | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:lem:kov2-polynomial-equation | lemat | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:def:kov2-infinity-order | definicja | otwarte po naprawie | otwarte po naprawie |
| aa:tw:kov2-classical-candidates | twierdzenie | otwarte po naprawie | otwarte po naprawie |
| aa:uw:kov2-local-cited | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:tw:kov2-algorithm | twierdzenie | otwarte po naprawie | otwarte po naprawie |
| aa:uw:kov2-computation | uwaga | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov2-zero-degree | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov2-positive-degree | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov2-infinity-one | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov2-square-discriminant | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |
| aa:prz:kov2-airy | przyklad | do uzgodnienia z odczytami | do uzgodnienia z odczytami |

Zmiany ostatniej partii: aa:def:kov2-infinity-order; aa:tw:kov2-classical-candidates; aa:tw:kov2-algorithm; tekst:Galois.

## Tekst ciągły

- DA-05: wstęp (zakres PV w charakterystyce 0 i algebraicznie domknięte stałe), tekst po definicji PV, końcowe rozgraniczenie algorytmów — odczyt R3/S3 PASS.
- DA-06: wstęp i konwencja prim, tekst o reprezentacji stałych, krok wykładniczy — odczyt R3/S3 PASS; zestawienie końcowe: otwarte po dopisaniu warunków efektywności.
- DA-07: wstęp i związek z Galois — odczyt R3/S3 PASS; tekst przed lematem o nieskończoności otwarty po określeniu R,P.
- DA-08: wstęp i konwencja K,D — odczyt R3/S3 PASS; końcowy związek z Galois otwarty po uściśleniu domknięcia i indeksów.

Bloby czwartej partii:
- chapters/pl/differential_algebra/05-rozszerzenia-picarda-vessiota-i-rozniczkowa-teoria-galois.tex: 175cd76258abd1dbd1c59c174232dd238bad99f5 → 0ef9cc1170e2b18b4582edd1788fda6fb99cc9d1 (4 zamian)
- chapters/pl/differential_algebra/06-algorytmy-rischa-i-kovacica.tex: ca59ca8fd795b5b176ece75e7c99af802d6146cb → 598ef24584ddc13b2ef994f2c8528fddfe468abe (7 zamian)
- chapters/pl/differential_algebra/07-wymierna-galaz-kovacica-dla-potencjalow-wymiernych.tex: b62743d35c7ccefbfd8c0049a8331e1a26edfcc8 → fe72acde3379541b5b5b4e0b632f837cfd11c1cc (6 zamian)
- chapters/pl/differential_algebra/08-kwadratowy-przypadek-algorytmu-kovacica.tex: 60234fa70268688cac225cf1e4ace5b7eafa3990 → d2e1eceadeed9992b19aa781904562a02bf4188e (6 zamian)

Kontrola kolejności etykiet oraz środowisk LaTeX: PASS we wszystkich czterech źródłach. Odbiór ostatniej partii i uzgodnienie dowodów pokrycia pozostają otwarte; nie deklaruje się DK-01 PASS. W następnej operacji odczytać wyłącznie wymienione zmienione jednostki, następnie uzgodnić manifest, rejestry i integrację. Dedykowane CI DA-01–04/13 wcześniej PASS, bez przypisywania tego wyniku DA-05–08.
