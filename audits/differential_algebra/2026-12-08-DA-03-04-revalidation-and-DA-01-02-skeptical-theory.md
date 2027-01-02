# DA-03–04 — rewalidacja; DA-01–02 — sceptyczny odbiór teorii

Stan odczytu 2f38d1dbdf259cbbf36188bdeedd6b44a2dc8b3f, gałąź da-r3-s3-01-04-repair-20261208. Bloby: 01: 514cb2133ee72baa5a64d9fa89b1173a8512949a; 02: d6e54d234be6b40d971b64cdc09662ce69fe6ed6; 03: 0c384503e9fa064088a23385c84a22a188a3118b; 04: b9becc9072d02e0b0c46b2510b1955f412fc8df1. Odczytano AGENTS, DK-01, plan i rejestry. Na sprawdzonym ITER6 06bb282be42b7e02d0fc41c0335dcdb3b1f4ab61 wszystkie cztery DA zachowują wyjściowe bloby; pięć rozdziałów zależności AA-09/11/12 i TG-01/04 zachowuje bloby z poprzednich raportów. W tym zapisie bez zmiany TeX.

## DA-03 — rewalidacja drugiej stabilizacji

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| aa:def:liouville-form | PASS lokalny | PASS lokalny | n=0 i związane zmienne, C_K |
| aa:def:liouville-polynomial-part i uzasadnienie | PASS lokalny | PASS lokalny | podprzestrzeń właściwych i zera, stopień wspólnego mianownika, jednoznaczność i liniowość |
| aa:lem:liouville-polynomial-parts | PASS lokalny | PASS lokalny | D zachowuje wielomiany i funkcje właściwe z zerem, unormowanie, przypadek d=0 |
| aa:lem:liouville-log-descent | PASS lokalny | PASS lokalny | P∈F, m=1, m≥2 i sprzeczność z przestępnością przy C_L=C_F |
| aa:tw:liouville-elementary-integration | PASS lokalny | PASS lokalny | oba kierunki, r=0, n=0, trywialny i przestępny krok, zachowanie stałych |

5/5 bez zmian. Cztery jednostki mają drugi czysty odczyt po naprawach. Ostatnia korekta w lemacie o częściach wielomianowych wyłącznie precyzuje, że różnica (Dp)/p-dh może być zerowa; poprzednie oszacowanie stopnia, hipotezy, konkluzja, rachunek i zastosowania pozostają identyczne. Zachowano poprzednie dowody R3 i stabilizacji matematycznej, uzupełniono S3 bez fikcyjnego dodatkowego odczytu. Lokalna druga stabilizacja DA-03: 13/13. Sceptyczny odczyt pozostaje otwarty.

## DA-04 — pierwszy czysty odczyt sześciu jednostek po ostatnich naprawach

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| aa:lem:exp-polynomial-constant-field | PASS lokalny | PASS lokalny | N=0, u niezerowe, norma niezerowa, p niestały |
| aa:tw:hyperexponential-criterion | PASS lokalny | PASS lokalny | N=0, części wielomianowe, współczynnik r także zerowy |
| aa:tw:laurent-hyperexp-criterion | PASS lokalny | PASS lokalny | S puste, s_0, zmiana t na t^-1 zachowuje ciało i stałe |
| aa:lem:elliptic-charts | PASS lokalny | PASS lokalny | lokalny x niestały w trzech przypadkach; niezerowy homomorfizm ciała jest zanurzeniem |
| aa:tw:elliptic-integral-nonelementary | PASS lokalny | PASS lokalny | P,z,g, przypadek pustej sumy, całkowite rzędy, baza nad Q i eliminacja |
| aa:uw:elliptic-residue-warning | PASS lokalny | PASS lokalny | odwołanie do bazy i oznaczeń dowodu |

6/6 bez zmian; 14/20 jednostek DA-04 ma już drugi czysty odczyt, pozostałych sześć ma teraz pierwszy czysty po naprawach. Drugi odczyt tych sześciu otwarty.

## DA-01 — odrębny sceptyczny odczyt teorii

Odczyt całego pliku na blobie 514cb2133ee72baa5a64d9fa89b1173a8512949a. Zewnętrzne cele TG-01 i TG-04 zachowują wcześniej odczytane bloby oraz hipotezy.

| Jednostka | R3 | S3 | Próba sceptyczna |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | D, f, F w odpowiednim rozszerzeniu |
| aa:def:differential-field | PASS lokalny | PASS lokalny | char 0, D:K→K, stałe |
| aa:st:differential-field-rules | PASS lokalny | PASS lokalny | a≠0 przy odwrotności, n≤0, Q w ciele stałych |
| aa:def:differential-extension | PASS lokalny | PASS lokalny | zgodność ograniczeń, homomorfizm nad K i D |
| tekst o funkcjach pierwotnych | PASS lokalny | PASS lokalny | różnica w C_L, nie automatycznie w C_K |
| aa:tw:algebraic-derivation-extension | PASS lokalny | PASS lokalny | rozdzielczość, niezależność reprezentacji, kompozyt dowolnych skończonych podrozszerzeń |
| da:st:algebraic-extension-constants | PASS lokalny | PASS lokalny | m_u unormowany, stopień m_u^D mniejszy, odwrotna inkluzja przez rozdzielczość |
| aa:cor:algebraic-constants | PASS lokalny | PASS lokalny | C algebraicznie domknięte |
| tekst o bazie transcendencji | PASS lokalny | PASS lokalny | swoboda wyboru a_b |
| da:tw:transcendence-basis-derivation | PASS lokalny | PASS lokalny | B puste, nieskończone B, wartości w L a nie koniecznie w F, skończone rozdzielcze podrozszerzenia |
| aa:tw:differential-trace-norm | PASS lokalny | PASS lokalny | nie wymaga normalności, wszystkie zanurzenia K, niezerowa norma |
| konstrukcja K[t] i K(t) | PASS lokalny | PASS lokalny | j=0, iloczyny krzyżowe, niezerowe mianowniki |
| aa:lem:primitive-extension-constants | PASS lokalny | PASS lokalny | m=0 po odjęciu stałej, m<0, współczynnik r_{m-1}, char 0 |
| aa:lem:exponential-extension-constants | PASS lokalny | PASS lokalny | m ujemne, h=0, u≠0, obie implikacje |
| aa:def:elementary-differential-extension | PASS lokalny | PASS lokalny | r=0, kroki mogą się pokrywać, C_E=C_K |
| aa:uw:elementary-versus-liouvillian | PASS lokalny | PASS lokalny | nie myli dowolnych pierwotnych z logarytmicznymi |
| podsumowanie | PASS lokalny | PASS lokalny | zgodność z DA-03 |

17/17 teorii, bez zmian. Przykłady przejrzano kontekstowo; osobny odbiór 1+1 niezaliczony. W kolejce przykładów zweryfikować sformułowanie o właściwej funkcji wymiernej w aa:prz:exponential-extension dla zerowej pochodnej logarytmicznej (argument o niemożliwości niezerowej stałej pozostaje prawidłowy).

## DA-02 — odrębny sceptyczny odczyt teorii

Odczyt całego pliku na blobie d6e54d234be6b40d971b64cdc09662ce69fe6ed6. Zależności AA-09, AA-11, AA-12 zgodne z poprzednimi dowodami 11 celów; definicja DA-01 zgodna.

| Jednostka | R3 | S3 | Próba sceptyczna |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | import AA i motywacja |
| da:def:differential-ring i tekst o stałych | PASS lokalny | PASS lokalny | pierścień zerowy, D1=0, C_R podpierścień |
| da:def:differential-ideal | PASS lokalny | PASS lokalny | rodzina zawiera R, A puste |
| da:thm:differential-ideal-quotient | PASS lokalny | PASS lokalny | I=R, niezależność od reprezentanta, rzutowanie różniczkowe, jądro |
| da:thm:differential-radical | PASS lokalny | PASS lokalny | n=1, Q-algebra i odwracalność n!, brak założenia dziedziny |
| da:st:differential-localization | PASS lokalny | PASS lokalny | S bez zera, dziedzina, niezależność ułamka, jedyność |
| da:def:differential-polynomial | PASS lokalny | PASS lokalny | m≥1, kanoniczne zanurzenia, skończony nośnik |
| da:thm:differential-polynomial-universal | PASS lokalny | PASS lokalny | A zerowy dopuszczony, iota unitalna, zgodność phi_N i D_A |
| tekst o podstawianiu | PASS lokalny | PASS lokalny | L=K, punkt a, D_L |
| rząd, stopień i separant | PASS lokalny | PASS lokalny | P niestały, r=0, stałe i zero rozróżnione |
| da:thm:separant-highest-derivative | PASS lokalny | PASS lokalny | k=1, r=0, S_P≠0 dzięki char 0, brak wyrazu najwyższej pochodnej w Q_k |
| tekst o rozwiązaniach | PASS lokalny | PASS lokalny | A puste, L^m |
| da:st:differential-evaluation-kernel | PASS lokalny | PASS lokalny | I_a właściwy i pierwszy, radykalizacja bez zmiany zbioru rozwiązań |

13/13 teorii bez zmian. Przykłady odczytano kontekstowo bez odrębnego awansu 1+1. Nie powtarzano historycznych rachunków. Lokalny sceptyczny odbiór teorii DA-01–02 zakończony. Nie oznacza formalnego odbioru rozdziałów: pozostają przykłady, pełne pokrycie DK-01, rewalidacja dalszych zależności, manifest, CI/PDF i rejestry. Bez scalenia z ITER6. DA-13 pozostaje odroczony.
