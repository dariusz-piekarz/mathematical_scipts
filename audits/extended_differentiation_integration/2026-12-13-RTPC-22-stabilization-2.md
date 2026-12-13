# RTPC-22 — domknięcie pierwszej i druga stabilizacja teorii (13.12.2026)

Kontynuacja przydziału RTPC-DK01-22-2026-12-13 i raportu 2026-12-13-RTPC-22-stabilization-1.md (blob b9724a9365f6bcfb6e97380873edb6c4d6bb53bc), po a8230182ba4cda50c4715d7cfaa7abf2ec9878dd. AGENTS i standardy odczytane; raport przydziału odzyskany. Źródło abae741bd98819c52b65116c024aacadcc3ec179 zgodne przed zapisem. Sprawdzono rzeczywiste SHA wszystkich 13 zależności z poprzedniego raportu (ME-01,02,04,06,07,08,12,14; FA-06,12,13; RTPC-21,27): 13/13 zgodnych. Nie otwierano matematyki poprzednich rozdziałów ani rachunków przykładów.

## Czysty odczyt czterech jednostek po poprawkach

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| thm:bochner-fubini15b | PASS | PASS | Pierwotny zbiór wyjątkowy oraz różnice zbiorów aproksymujących zawarte w produktowo mierzalnych zbiorach zerowych; przekroje zerowe, zupełność miar czynników; reszta dowodu nie korzysta z nieuzupełnionej mierzalności pierwotnej funkcji. |
| rtpc:def:bochner-arbitrary-measure | PASS | PASS | Mierzalny reprezentant przed zbiorami progowymi, niezależność normy i całki od reprezentanta, brak iloczynu nieskończoności przez zero. |
| rtpc:thm:bochner-arbitrary-measure | PASS | PASS | Reprezentant istnieje bez założenia całkowalności, normy różnic mierzalne z prostych przybliżeń, całkowalność granicy po jej mierzalności, przejście do pełnego ciągu. |
| rtpc:cor:bochner-arbitrary-variation | PASS | PASS | Mierzalny reprezentant wybrany przed zastosowaniem DCT; wariacja niezależna od reprezentanta, przypadek pustego zbioru. |

Pierwsza stabilizacja teorii 21/21, dowody 12/12; zachowany pierwszy czysty odczyt 2/2 przykładów z poprzedniego raportu.

## Druga stabilizacja teorii — odrębny odczyt

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| def:vector-simple15b | PASS | PASS | Komórki rozdrobnienia, puste przecięcia, suma i wartości. |
| def:measurability15b | PASS | PASS | Dowolna miara, jawny mierzalny zbiór wyjątkowy, zbieżność normowa. |
| def:weak-measurable15b | PASS | PASS | Typ funkcjonału, borelowska sigma-algebra ciała. |
| def:essential-separable-range15b | PASS | PASS | Domknięta podprzestrzeń i mierzalny zbiór zerowy. |
| thm:pettis-meas15b | PASS | PASS | Zupełność miary w kierunku silna–słaba, normowanie przez przeliczalną rodzinę, przypadek Y=0, skończoność miary przy obcinaniu ogonów i Borel–Cantelli. |
| rtpc:rem:pettis-arbitrary-measure | PASS | PASS | Skończony wybór pierwszego minimizatora, nierówności ostre i nieostre, punktowa zbieżność bez warunku sigma-skończoności. |
| rtpc:lem:strong-measurable-limit | PASS | PASS | Wspólna domknięta ośrodkowa podprzestrzeń, suma zbiorów wyjątkowych i mierzalność skalaryzacji z zupełności. |
| lem:strong-norm-measurable15b | PASS | PASS | Norma granicy i różnic prostych; użycie zupełności miary. |
| def:bochner-simple-integral15b | PASS | PASS | Skończona miara, dopełnienie podziału, niezależność i liniowość na rozdrobnieniu. |
| def:bochner15b | PASS | PASS | Silna mierzalność i aproksymacja w całce normy; granica w X. |
| def:bochner-l1-space15b | PASS | PASS | Klasy, działania, dodatnia określoność normy, zależność od kryterium w kolejnym twierdzeniu. |
| thm:bochner-criterion15b | PASS | PASS | Niezależne indeksy aproksymacji, zupełność X, odcięcie 2 razy norma f także dla f=0, majoranta 3 razy norma f, operator T o właściwym typie. |
| thm:bochner-dct15b | PASS | PASS | Wspólny zbiór wyjątkowy, silna mierzalność granicy i całkowalna majoranta 2g. |
| def:bochner-lp15b | PASS | PASS | Klasy równoważności, p skończone i nieskończone, kres istotny także przy mierze zerowej. |
| thm:bochner-lp-complete15b | PASS | PASS | Wybór podciągu, sumowalne przyrosty, osobne oszacowanie dla p=∞, mierzalność granicy, powrót do pełnego ciągu. |
| cor:bochner-l1-complete15b | PASS | PASS | Identyfikacja p=1 z kryterium, oszacowanie ogona podciągu. |
| thm:bochner-fubini15b | PASS | PASS | Redukcja do produktu bez uzupełnienia, klasa monotoniczna i gęstość prostokątnych funkcji, sumowalne błędy przekrojów, całki iterowane i symetria argumentu. |
| prop:riemann-bochner15b | PASS | PASS | Jednostajna aproksymacja ciągłej krzywej, punkt końcowy, użycie RTPC-21, zgodność granic; przypadki X=0 i X≠0, zachowano dowód kontrprzykładu bez ponownego rachunku. |
| rtpc:def:bochner-arbitrary-measure | PASS | PASS | Typy argumentów, całka po dowolnym mierzalnym A, niezerowe komórki skończonej miary, dobrze określona norma klas. |
| rtpc:thm:bochner-arbitrary-measure | PASS | PASS | Zbiór Cauchy'ego mierzalny, odległość od domkniętych zbiorów, zbiory progowe i aproksymacja po uzupełnieniu ograniczenia miary, niezależność granic, normy różnic mierzalne z przybliżeń prostych, punktowy wybór minimizatora i zupełność. |
| rtpc:cor:bochner-arbitrary-variation | PASS | PASS | Addytywność skończona i przeliczalna w normie, górne i dolne oszacowanie wariacji z błędem 2 epsilon, przejście do skończonej miary dodatniej. |

Odczytano również tekst ciągły w zakresie teorii i konwencje całek. Nie stwierdzono nowego defektu wymagającego zmiany źródła. Druga stabilizacja 21/21 jednostek teorii, 12/12 dowodów. Przykłady 2/2 na etapie 1/1 z poprzedniego raportu, sceptyczny odbiór przykładów pozostaje otwarty. Kontrola statyczna: 25/25 unikatowych etykiet, poprawny bilans i zagnieżdżenie środowisk, 66 wystąpień odsyłaczy i 39 różnych celów; jedyny zwykły odsyłacz spoza pliku sec:integral-lcs15a obecny na zgodnym blobie RTPC-21. Ważność wcześniejszego sprawdzenia celów kwalifikowanych zachowana na identycznych wejściach. Nie jest to produkcyjny resolver.

Następnie sceptyczny odbiór 21 jednostek teorii i 2 przykładów (bez ponawiania rachunków), następnie przekazanie techniczne, rozliczenie rejestrów i aktualnego CI/PDF. Nie nadano formalnego DG-01 ani E3.
