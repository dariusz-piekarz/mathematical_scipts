# RTPC-21 — pierwszy odczyt stabilizacyjny i czysty odbiór przykładów (13.12.2026)

Kontynuacja przydziału po 4ed0ae640e1f4d9d0bd4235d355ec27fe6cc4961. AGENTS i standardy odczytane. Aktualny blob db2855d8c06767f5417d700ec8db04f9208d5af4 zgodny z raportem sekcji 4. Wykorzystano cztery raporty naprawcze i udokumentowane wcześniejsze odbiory AF-15A (blob 79f8ffe796145ff69103479a4153c906cbbb0fb7). Nie powtórzono zgodnych rachunków przykładów ani matematyki RTPC-20. Odczyt aktualnego rozdziału obejmuje 19 jednostek teorii, 16 dowodów, 4 przykłady oraz tekst ciągły. Wyniki R3/S3 poniżej.

| Jednostka | R3 | S3 | Kontrola w bieżącym odczycie |
|---|---|---|---|
| def:riemann-lcs15a | PASS | PASS | Wszystkie podziały, kwantyfikatory, baza seminorm, jednoznaczność w Hausdorffa i orientacja. |
| Uwaga: znaczenie topologii | PASS | PASS | Oddzielono zbieżność w E i całkowalność skalarną; prawidłowy kontrprzykład w c00. |
| rtpc:lem:lcs-riemann-cauchy | PASS | PASS | Jeden ciąg dyadyczny Cauchy'ego względem całej rodziny seminorm; granica daje warunek dla dowolnych podziałów, bez metryzowalności. |
| rtpc:cor:lcs-riemann-local | PASS | PASS | Te same dopełnienia dwóch podziałów, kasowanie zewnętrznych sum; końce i odcinek jednopunktowy. |
| thm:riemann-existence15a | PASS | PASS | Moduł ciągłości na zwartym kwadracie, wspólne rozdrobnienie, oba oszacowania i warunek Cauchy'ego; rozdzielanie punktów. |
| prop:riemann-seminorm15a | PASS | PASS | Ciągłe całkowalne f,g; addytywność warunkowa bez zupełności; orientacja przez H(v)-H(u); oszacowanie przez skalarną całkę ciągłej seminormy. |
| thm:riemann-functorial15a | PASS | PASS | Ciągłość T, zbieżność w F bez wymagania jego zupełności; rozdzielanie punktów przez E'. |
| cor:barycenter15a | PASS | PASS | Normalizacja przez b-a>0, współczynniki wypukłe i domknięcie. |
| rtpc:thm:lcs-riemann-uniform | PASS | PASS | Trzy składniki błędu w kryterium Cauchy'ego, brak założenia ciągłości f_n, granica oszacowania i przypadek nieskończonego supremum. |
| prop:completion-integral15a | PASS | PASS | Ciągłe liniowe zanurzenie topologiczne i zgodność sum; oba kierunki, bez założenia domkniętości j(E). |
| rtpc:prop:lcs-weak-riemann-representation | PASS | PASS | Istnienie całki w uzupełnieniu; ograniczenia jego funkcjonałów, separacja, j(v) i jednoznaczność. |
| thm:improper-lcs15a | PASS | PASS | Nieujemne całki seminorm, ogon, zupełność ciągowa i przejście do dowolnej rzeczywistej granicy. |
| thm:ftc-lcs15a | PASS | PASS | Pochodna względem rzeczywistego parametru, jednostronne końce, obie orientacje h, ciągłość F i F', skalarny Newton–Leibniz dla obu części zespolonych. |
| thm:parametric-integral15a | PASS | PASS | Ciągłość przekrojów, kompaktowy prostokąt, FTC, jednostajny błąd seminormowy oraz ciągłość F'. |
| thm:leibniz-moving15a | PASS | PASS | Rozkład na trzy całki z orientacją, dolny składnik z minusem, zbieżność obu ilorazów granic i ciągłość wszystkich składników. |
| thm:higher-parametric15a | PASS | PASS | Indukcja dla całkowitych j, ciągła pochodna częściowa kolejnego rzędu. |
| thm:fubini-continuous15a | PASS | PASS | Istnienie A,B, ciągłość przez dwa moduły, wspólna suma D(P,Q), oba oszacowania, separacja. |
| thm:strong-operator-integral15a | PASS | PASS | Typ L(X,Y), punktowa ograniczoność i Banach–Steinhaus, całka w Y, liniowość i oszacowanie normy A. |
| Uwaga: granice zakresu | PASS | PASS | Ograniczony zakres twierdzeń o istnieniu; odróżnienie całek funkcji mierzalnych w RTPC-22. |

## Odbiór przykładów 1/1 (czysty; sceptyczny pozostaje)

| Jednostka | R3 | S3 | Adekwatność rachunku i uzasadnień |
|---|---|---|---|
| ex:noncomplete-integral15a | PASS | PASS | Zgodny historyczny rachunek współrzędnych, rozłączne nośniki, ciągłość w zerze, niezerowe współrzędne całki i sprzeczność z c00. Odbicie g ma zgodne wartości na sklejeniu, sumy zbiegają w normie podprzestrzeni, żaden z dwóch pododcinków nie ma całki w c00. |
| ex:c-infty-integral15a | PASS | PASS | Zupełność z DT-01 dla standardowej topologii; ciągłość różniczkowania i wartościowania, dwa zastosowania przemienności. |
| ex:schwartz-integral15a | PASS | PASS | Równoważność seminorm i zupełność z DT-01, oszacowanie seminormowe oraz pochodna należy do tej samej przestrzeni. |
| ex:strong-not-norm-cont15a | PASS | PASS | Historyczne obliczenie normy różnicy zachowane; klasy równoważności, wspólna majoranta i świadek normy. W nowszej części obliczenie mnożnika i granica w L2 zgodne z raportem sekcji 4. Bez ponawiania obliczeń. |

## Dowody zgodności

Źródło db2855d8c06767f5417d700ec8db04f9208d5af4 bez zmiany. Wszystkie 45 wystąpień odsyłaczy rozliczone w źródłach (22 etykiety lokalne oraz cele zewnętrzne); nie jest to produkcyjny resolver. Dziewięć bezpośrednio odczytanych źródeł zależności zgodnych z poprzednimi raportami:
- AF-03: 0e579febde01c95ee8d0c2779d3d6bfb6498c414
- AF-05: f2036e58a51c604c23a2a0d144770ba030181445
- AF-06: 4979dd42f42c84bc97491a79baff40933fc080a5
- AF-10: b274553bd95a29c9ef8ee594b1460a25a1951c81
- AM1-30: 18657333469cfc952e6b459c653db0bad836dc40
- DT-01: 4ffef9134b31be75daf4d26c07d4baf70ab90448
- ME-08: f3b6b0a687891c507585dabd9738ef8acad83c7b
- RTPC-17: 72208e8feab3dc4efc91b63307376c4ea37b93b6
- RTPC-22: 94417400b0fcad227a04be0c1ed4be4e743748a7
Ponadto zgodność drzewa dla kontekstu AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, AM2-32 c0920251dda43c7e5eab1a01a9dbfe200ed2c1b7 i RTPC-20 a714c6d9618d9ee7cbe2677e0b4502c53abd27f0. Bez ponownego audytu ich matematyki.

Pierwsza stabilizacja teorii 19/19, 16/16 dowodów, czysty odbiór przykładów 4/4. R3/S3 rozliczone dla wszystkich 23 jednostek i wprowadzenia w ramach odczytu. Nie stwierdzono koniecznej zmiany źródła. Nie przyznano formalnego E3/DG-01; rejestry wspólne, CI/PDF i odbiór sceptyczny pozostają otwarte. Następnie drugi odrębny czysty odczyt teorii 19 jednostek; nie powtarzać pierwszego odbioru przykładów ani rachunków, a po nim przeprowadzić sceptyczny odbiór całego rozdziału (teoria i przykłady).
