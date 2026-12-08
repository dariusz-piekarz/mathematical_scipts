# Rozszerzenie AT — zakres zatwierdzony 07.12.2026

Stan bazowy: 32 aktywne rozdziały (AT-00–31); E3 i DG-01 odebrane dla istniejącego zakresu, technika po scaleniu nadal otwarta. Cel: 37 aktywnych rozdziałów. K-teoria poza AT, jako odrębny skrypt.

| Temat | Stan |
|---|---|
| Widma i uogólnione teorie homologii i kohomologii | AT-17 aktywny |
| Wymierna teoria homotopii | Kandydat 32; szkic 7/7, audyt naprawczy 7/7, pierwsza i druga stabilizacja 29/29 jednostek (7/7 sekcji), sceptyczny odbiór 29/29 (7/7 sekcji), teoria 2+1 domknięta, pierwszy odbiór przykładów 7/7, sceptyczny 7/7, odbiór 1+1 domknięty, preflight lokalny 15/15 celów i 8/8 blobów właścicieli, bramki scalone na ITER6, preflight CI 48080344460 PASS, CI po scaleniu oczekuje, formalny odbiór oczekuje na integrację i CI/PDF |
| Zaawansowane ciągi spektralne i stabilne grupy homotopii | Oczekuje |
| Homologia i kohomologia grup | Oczekuje |
| Ekwiwariantna topologia algebraiczna | Oczekuje |
| Kobordyzmy zespolone i formalne prawa grupowe | Oczekuje |

## Przydział aktywny
Bieżąca sesja: wyłącznie `sources/pl/algebraic_topology_candidate/32-wymierna-teoria-homotopii.tex`. Bez ingerencji w 32 odebrane rozdziały, ich etykiety, rejestry ani naprawy istniejących bramek. Numer 32 jest roboczym identyfikatorem kandydata, nie rozstrzyga docelowej kolejności. Integracja po odbiorze merytorycznym, bez zbędnych ponownych migracji.

## Zakres kandydata
1. Lokalizacja wymierna i kryterium Whiteheada–Serre'a.
2. Przemienne algebry różniczkowe z gradacją i wolne algebry.
3. Wielomianowe formy na sympleksach, minimalność modelu.
4. Konstrukcja minimalnego modelu, jednoznaczność i identyfikacja wymiernych grup homotopii.
5. Obliczenia: sfery, zespolone przestrzenie rzutowe, iloczyny przestrzeni; formalność.
6. Modele Quillena, gradacja homologiczna, związek z iloczynem Whiteheada.
7. Względne modele i zastosowania do rozwłóknień; granice stosowalności.

## Pierwsza partia — 08.12.2026
Punkt odniesienia: 48c468dbe0b25bbbb20db83dcef8a80f7787d6ad. Sprawdzono nazwy i etykiety aktywnych AT-06, AT-08, AT-14, AT-17 i AT-30; odsyłacze nowego tekstu do AT-06/14 dotyczą uprzednio wprowadzonych grup homotopii, twierdzenia Whiteheada i wież Postnikowa. Nie wykonano pełnego przeszukania archiwów ani całego KAT/AA: kontrola właścicieli przed rozbudową dalszych sekcji pozostaje otwarta. W pierwszej partii zapisano trzy sekcje, bez przykładów; rachunki będą dodane w przewidzianej partii przykładów. Głębokie twierdzenia oznaczono jako wyniki zewnętrzne, nie jako dowiedzione. Źródło: Félix–Halperin–Thomas, Rational Homotopy Theory, GTM 205, 2001, rozdziały 9–10; dokładne numery twierdzeń do sprawdzenia przed odbiorem. Bez formalnego E3/DG-01, bez CI/PDF i bez zmiany liczby aktywnych rozdziałów. Następnie sekcje 4–5 (zapis poniżej).

## Druga partia — 08.12.2026
Źródło bazowe 81f148c1f175b6015f4dade0d3ae51c639d8faae, blob 12b8999738248299bc1755cee431e331d84e2d79. Dopisano sekcje 4–5: pełny dowód konstrukcji minimalnego modelu stopień po stopniu (uzupełnienie obrazu w H^n, następnie zabicie jądra w H^{n+1}), dowód sztywności quasi-izomorfizmu między minimalnymi algebrami, jawnie wydzielone twierdzenia porównawcze, model potęgowy, przykłady sfer parzystych i nieparzystych, zespolonych przestrzeni rzutowych i iloczynu S²×S², dowód modelu iloczynu i formalności wymienionych przestrzeni. Dla k=0 wyodrębniono punkt. Sprawdzono strukturę środowisk, unikalność etykiet oraz istnienie wszystkich lokalnych i czterech zewnętrznych celów ref na bieżących źródłach AT-06/11/14. Rejestry i aktywny katalog bez zmian. Źródła zewnętrzne FHT 12(c), 13(c) oraz Hatcher 3.2 wskazane; sprawdzono spis treści FHT, pełna weryfikacja numerów twierdzeń i hipotez pozostaje do odbioru. Obliczenia mają status szkicu, nie stanowią jeszcze odrębnego audytu 1+1. Stan kandydata: 5/7 sekcji, 10 dowodów, 4 przykładów, 29 etykiet. Brak CI/PDF. Kolejne sekcje 6–7; potem pełny odbiór według DG-01 i E3.

## Trzecia partia — 08.12.2026
Źródło bazowe 8834ce70215d79e8b3a09867af59305f0afc556a, blob f46c7deed4a37945b8742c00e3a372b16b71e761. Dopisano sekcje 6–7: algebry Liego z dodatnią gradacją homologiczną i różniczką, nawias na homologii, wolne modele minimalne Quillena, pełny dowód struktury wolnej algebry Liego na jednym generatorze, obliczenie modelu sfery i powiązanie z kwadratem Whiteheada, względne modele Sullivana, dowód poprawności ilorazu przez ideał bazy, model rozwłóknienia produktowego i kwaternionowego rozwłóknienia Hopfa (łącznie z lokalną trywializacją i obliczeniem kohomologii modelu). Twierdzenia zewnętrzne FHT: rozdziały 21–24 (stwierdzenie 24.1 i przykład 1 rozdziału 24), twierdzenia 14.12 i 15.3, stwierdzenie 15.5 i wniosek po nim; zweryfikowano zakres na podstawie tekstu rozdziałów 15 i 24 dostępnego w publicznym podglądzie, bez dowodzenia twierdzeń porównawczych. Pełna kontrola źródłowa i konwencji znaków pozostaje do odbioru. Statycznie: 7/7 sekcji, 13 dowodów, 7 przykładów, 5 faktów zewnętrznych, 43 etykiet; wszystkie środowiska domknięte, etykiety unikalne, 7 różnych zewnętrznych celów ref istnieje w bieżących AT-06/07/11/14. Aktywny katalog, 32 rozdziały i ich formalne statusy bez zmian. Brak CI/PDF i brak zaliczonej stabilizacji. Następnie audyt naprawczy, zaczynając od sekcji 1–3, sprawdzenie źródeł i właścicieli, potem sekcje 4–7; formalne E3/DG-01 po wymaganych odczytach i odbiorze technicznym.

## Audyt naprawczy, partia 1 — 08.12.2026
Sekcje 1–3 odczytane i poprawione. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-repair-01.md). Zweryfikowano źródłowo FHT 8.6, 9.6–9.7, 9.8, 10.9–10.10; uzupełniono hipotezy i argumenty dotyczące punktowanych klas homotopii, jednoznacznej podzielności, wolnej algebry z gradacją, derywacji oraz funktora form wielomianowych. Wszystkie 43 etykiety zachowane. Sekcje 4–7 i aktywny katalog bez zmian. Nie jest to czysty odczyt stabilizacyjny. Następnie audyt naprawczy sekcji 4–5.

## Audyt naprawczy, partia 2 — 08.12.2026
Sekcje 4–5 odczytane i poprawione. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-repair-02.md). Weryfikacja FHT 14.12, 15.11, 17.10, 17.12, 17.15 oraz Hatcher 3.15 i 3.19. Uzupełniono indukcję konstrukcji modelu, odwrotność w dowodzie sztywności, naturalność, przejście współczynników i argumentację Künnetha. Cztery przykłady sprawdzone rachunkowo na etapie naprawczym, niezaliczone w ścieżce 1+1. Wszystkie 43 etykiety zachowane. Sekcje 1–3 i 6–7 bez zmian. Następnie audyt naprawczy sekcji 6–7.

Sekcje 6–7 odczytane i poprawione. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-repair-03.md). Audyt naprawczy 7/7, siedem przykładów sprawdzonych rachunkowo w odczycie naprawczym. Stabilizacje 2+1 i odbiór przykładów 1+1 pozostają otwarte. Bez CI/PDF i integracji. Następnie pierwsza stabilizacja teorii.

## Pierwsza stabilizacja, partia 1 — 08.12.2026
Sekcje 1–3: czysty odczyt, 4/4 dowodów, 12 jednostek bez zmian TeX. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-stabilization-01-sections-01-03.md). Pierwsza stabilizacja 3/7, druga i sceptyczny odbiór 0/7. Ponownie potwierdzono FHT 9.7 oraz 10.9–10.10. Następnie pierwsza stabilizacja sekcji 4–5. Bez CI, PDF i integracji.

## Pierwsza stabilizacja, partia 2 — 08.12.2026
Sekcje 4–5: 8/8 jednostek teorii i 6/6 dowodów PASS, bez zmian matematycznych. Uzupełniono cytowanie FHT 12.9–12.10, ponownie sprawdzono 14.12 i 15.11. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-stabilization-01-sections-04-05.md). Pierwsza stabilizacja 5/7. Odbiór przykładów 1+1 osobno. Następnie sekcje 6–7. Bez CI/PDF i integracji.

## Pierwsza stabilizacja, partia 3 — 08.12.2026
Sekcje 6–7: 9/9 jednostek teorii i 3/3 dowodów PASS, TeX niezmieniony. Ponownie potwierdzono FHT 24.1, §24(b), 15.5 i wniosek, 13.16. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-stabilization-01-sections-06-07.md). Pierwsza stabilizacja całego rozdziału 7/7, 13/13 dowodów. Następnie druga stabilizacja sekcji 1–3. Bez CI/PDF i integracji.

## Druga stabilizacja, partia 1 — 08.12.2026
Sekcje 1–3: 12/12 jednostek, 4/4 dowodów PASS, TeX niezmieniony. Kontrola 28 równości znakowych modulo 2 bez błędów. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-stabilization-02-sections-01-03.md). Druga stabilizacja 3/7. Następnie sekcje 4–5. Bez CI/PDF i integracji.

## Druga stabilizacja, partia 2 — 08.12.2026
Sekcje 4–5: 8/8 jednostek teorii, 6/6 dowodów PASS. TeX niezmieniony. 76 porównań znakowych modulo 2 bez rozbieżności. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-stabilization-02-sections-04-05.md). Druga stabilizacja 5/7. Następnie sekcje 6–7. Bez CI/PDF i integracji.

## Druga stabilizacja, partia 3 — 08.12.2026
Sekcje 6–7: 9/9 jednostek teorii i 3/3 dowodów PASS. TeX niezmieniony. Test komutatora z gradacją: 732 przypadki, zero rozbieżności. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-stabilization-02-sections-06-07.md). Druga stabilizacja całego rozdziału 7/7, 29/29 jednostek, 13/13 dowodów. Następnie sceptyczny odbiór teorii sekcji 1–3. Bez CI/PDF i integracji.

## Sceptyczny odbiór, partia 1 — 08.12.2026
Sekcje 1–3: 11/12 jednostek przyjętych, korekta sformułowania lem:at-rat-coho-product (H* zamiast H^n jako algebra; jawny stopień mnożenia). Dowód zachowany. Reset 2+1 wyłącznie tego lematu, obie stabilizacje aktualnie 28/29 jednostek. Sceptyczny odbiór 11/29, pełne sekcje 1 i 3. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-skeptical-01-sections-01-03.md). Następnie lokalna pierwsza stabilizacja lematu, druga i sceptyczny odbiór; potem sekcje 4–5. Bez CI/PDF i integracji.

## Lokalna rewalidacja lematu o kohomologii — 08.12.2026
Stabilizacja 2+1 skorygowanego lem:at-rat-coho-product: 3/3 PASS, bez zmian TeX. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-cohomology-local-revalidation.md). Pierwsza i druga stabilizacja ponownie aktualne 29/29; sceptyczny odbiór 12/29 (3/7 sekcji). Następnie sceptyczny odbiór sekcji 4–5. Bez CI/PDF i integracji.

## Sceptyczny odbiór, partia 2 — 08.12.2026
Sekcje 4–5: 8/8 jednostek teorii i 6/6 dowodów PASS, TeX niezmieniony. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-skeptical-02-sections-04-05.md). Obie stabilizacje aktualne 29/29; sceptyczny odbiór 20/29 jednostek, 10/13 dowodów, 5/7 sekcji. Następnie sceptyczny odbiór sekcji 6–7. Bez CI/PDF i integracji.

## Sceptyczny odbiór, partia 3 — 08.12.2026
Sekcje 6–7: 9/9 jednostek teorii i 3/3 dowodów PASS, TeX niezmieniony. Ponownie zweryfikowano FHT 24.1–24.2 i 15.5 z wnioskiem. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-skeptical-03-sections-06-07.md). Teoria 2+1 domknięta: 29/29 jednostek, 13/13 dowodów i 7/7 sekcji w każdym odczycie. Następnie pierwszy niezależny odbiór rachunkowy przykładów sekcji 5 (4), potem sekcji 6–7 (3). Bez CI/PDF i integracji.

## Pierwszy niezależny odbiór przykładów, partia 1 — 08.12.2026
Sekcja 5: 4/4 przykładów PASS, TeX niezmieniony. Kontrola macierzowa 15 modeli: 375 wymiarów kohomologii i 4434 współczynniki d² bez błędów. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-examples-01-section-05.md). Pierwszy odbiór przykładów 4/7, sceptyczny 0/7. Teoria 2+1 aktualna. Następnie trzy przykłady sekcji 6–7. Bez CI/PDF i integracji.

## Pierwszy niezależny odbiór przykładów, partia 2 — 08.12.2026
Sekcje 6–7: 3/3 przykładów PASS, TeX niezmieniony. Kontrola 9 modeli, 297 wymiarów kohomologii, 200 współczynników D² oraz 11 przypadków stopni modelu Liego bez rozbieżności. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-examples-01-sections-06-07.md). Pierwszy odbiór 7/7, sceptyczny 0/7. Teoria 2+1 aktualna. Następnie sceptyczny odbiór przykładów sekcji 5. Bez CI/PDF i integracji.

## Sceptyczny odbiór przykładów, partia 1 — 08.12.2026
Sekcja 5: 4/4 przykładów PASS, TeX niezmieniony. Kontrola niezależna przez modele Liego sfer, długi ciąg homotopii rozwłóknienia nad CP^k oraz bezpośredni rachunek cykli i brzegów modelu produktu. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-examples-skeptical-01-section-05.md). Pierwszy odbiór 7/7, sceptyczny 4/7. Teoria 2+1 aktualna. Następnie trzy przykłady sekcji 6–7. Bez CI/PDF i integracji.

## Sceptyczny odbiór przykładów, partia 2 — 08.12.2026
Sekcje 6–7: 3/3 przykładów PASS, TeX niezmieniony. Kontrola CE, bezpośredni rachunek kohomologii obu rozwłóknień i wymierny długi ciąg homotopii. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-examples-skeptical-02-sections-06-07.md). Przykłady 1+1: 7/7 w obu odczytach; teoria 2+1 aktualna. Następnie uzgodnienie E3/DG-01 z rejestrami i przygotowanie integracji kandydata. Bez CI/PDF i integracji.

## Uzgodnienie odbiorów i preflight integracji 01 — 08.12.2026
Kandydat blob d3af05b8e25ae7e2b247713717daf9050738f673. Na migawce a9d3c3ddef7a9334629124d2e1cbfc328862f8da odczytano 32/32 aktywne źródła, 15/15 celów zewnętrznych jednoznacznych, 8/8 blobów właścicieli zgodnych z E/M i inwentaryzacją; 0 kolizji etykiet. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-integration-preflight-01.md). Teoria 2+1 i przykłady 1+1 zachowane. Rejestry aktywnego AT niezmienione; formalne statusy kandydata dopiero po integracji i CI/PDF. Stwierdzono twarde ograniczenia 32 rozdziałów w skanerze, preflight i resolverze. Propozycja: append AT-32 bez renumeracji dotychczasowego zakresu; ewentualny ruch dodatku geometrycznego tylko raz na końcu całej rozbudowy. Następnie przygotować adaptację bramek z zachowaniem warunków historycznej migracji AT-17 i skoordynować z konsolidacją. Pełny skan archiwów, integracja i technika otwarte.

## Adaptacja bramek zakresowych — 08.12.2026
Gałąź przygotowawcza at-rational-homotopy-integration-staging, commit b08082caefa692fc3209bf376b335c65527e6037, baza e73839dbaecf3ff1a38b59617d1135e6d00eda79. Trzy narzędzia zakresowe dostosowane do rozszerzanego katalogu z zachowaniem ścisłej numeracji, kompletności plików i historycznych warunków migracji AT-17 (201 etykiet, 402 aliasy). Dodano pięć testów i preflight CI 48080344460. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-integration-preflight-02.md). Bez scalenia, zmian TeX, aktywnego katalogu i rejestrów. Następnie odbiór CI, uzgodnienie z aktualnym ITER6 oraz kontrola pozostałych blokad integracji.

## Scalenie bramek — 08.12.2026
Commit edeafd3bc56c5e211bb9f34be52d23a439f61305, preflight 48080344460 PASS na gałęzi przygotowawczej, cztery równoległe commity zachowane; różnica względem wcześniejszego headu ITER6 wyłącznie pięć plików bramek. [Raport](../../audits/algebraic_topology/2026-12-08-AT-rational-homotopy-integration-preflight-03.md). CI po scaleniu 48081266735 i 48081267044 oczekują. Kandydat bez zmian, 32 aktywne rozdziały i ich rejestry nietknięte. Następnie kontrola pozostałych ograniczeń i właścicieli materiału oraz odbiór CI przed aktywacją AT-32.


## AT-33 — inwentaryzacja i przydział przygotowawczy (08.12.2026)

Użytkownik zaakceptował rozpoczęcie następnego rozdziału niezależnie od trwającego odbioru technicznego AT-32. Osobny zakres przygotowawczy: `sources/pl/algebraic_topology_candidate/33-zaawansowane-ciagi-spektralne-i-stabilne-grupy-homotopii.tex`; bez ingerencji w źródło AT-32, aktywny katalog, istniejące rozdziały i ich rejestry. Przydział AT-32 pozostaje otwarty w zakresie techniki i integracji.

Odczyt aktualnych źródeł: AT-12 (blob de5f8ed4ad6ecc3835f94fc97daeb4fb86141844: filtracje, różniczki, dokładna para, zbieżność, Serre), AT-14 (4095949e6a1b0ca77f378a35f3cf016c302a13d6: kwadraty Steenroda, Cartan, Adem), AT-16 (d49c5eaebe647487cccafeac2e1d8c40863e930e: stabilne grupy sfer i element Hopfa), AT-17 (d473cdd6899b867b9b1708bb5544e8769bea19e6: widma, Atiyah–Hirzebruch), AT-30 (87a149cdf47a1419372371f3a40776e5b8670c42: granice odwrotne, Milnor), KAT-24 (9cde627131db132316eaf3b358343638bbdfbed8: Ext, Tor, iloczyn Yonedy), KAT-25 (b6833370d6c9516933fcb97d2fc9dd79b0f3cfd8: kategorie pochodne). Nie powielać tych konstrukcji. AT-16 wprost zapowiada ciąg Adamsa. Wyszukiwanie czterech fraz w indeksie GitHub nie zwróciło trafień; indeks obejmuje tylko gałąź domyślną, więc pełna kontrola archiwów i właścicieli pozostaje otwarta.

Roboczy podział zatwierdzonego tematu (do doprecyzowania po kontroli właścicieli):
1. Uzgodnienie indeksowania kohomologicznego i stabilnego, filtracji Adamsa, problemu zbieżności i rozszerzeń.
2. Algebra Steenroda modulo 2 jako algebra z gradacją i jej algebra sprzężona w sensie stopniowanym; baza dopuszczalna, koprodukt, moduły i komoduły. Nie powtarzać dowodów relacji Adema.
3. Kompleks cobar i dwugradowane Ext; dowód różniczki i obliczenia niskich dwustopni.
4. Wieża Adamsa dla widm, dokładna para, identyfikacja strony E2 oraz zbieżność przy jawnych hipotezach; odróżnienie grup 2-uzupełnionych od lokalizacji.
5. Niskie stabilne grupy homotopii sfer, klasy h0, h1, h2, różniczki i ukryte rozszerzenia; odróżnienie od samej tablicy E2.
6. Ciąg Eilenberga–Moore’a i zastosowania do przestrzeni pętli; hipotezy zbieżności i rozróżnienie algebraicznego Tor od wyniku topologicznego.
7. Granice zakresu: ciąg Maya i Adamsa–Novikova jako orientacja; pełne kobordyzmy zespolone i formalne prawa grupowe pozostają w planowanym osobnym rozdziale. Homologia grup pozostaje w następnym rozdziale.

Literatura do właściwej weryfikacji przed redakcją: J. F. Adams, Stable Homotopy and Generalised Homology (1974); R. M. Switzer, Algebraic Topology—Homotopy and Homology (1975); A. Beaudry i J. A. Campbell, A guide for computing stable homotopy groups (zwłaszcza §4.7); Encyclopedia of Mathematics, Spectral sequence. Wstępnie potwierdzono zasadę strony Ext i uzupełnienia w źródłach przeglądowych; dokładne hipotezy i lokalizatory do sprawdzenia.

Stan: inwentaryzacja celowana, nie pełny skan archiwów. Brak nowego TeX, brak E3/DG-01 i CI/PDF dla AT-33, bez zmiany liczby aktywnych rozdziałów. Następnie kontrola archiwalnych źródeł, dokładnych etykiet i zależności oraz pierwsza partia kandydata.

## AT-33 — pierwsza partia kandydata (08.12.2026)
Commit d01e554c20769c66411e7894b58913e42f0e7238, blob 3481045083a5b901de65f59dbbfac0dd7f243908. Sekcje 1–2: wieża i filtracja Adamsa, indeksowanie, rozdzielalność i zupełność, rozszerzenia, algebra stabilnych operacji, baza dopuszczalna, koprodukt i kojednostka, algebra sprzężona w sensie stopniowanym, twierdzenie Milnora, komoduły. Wybrano lewy komoduł sprzężony z lewym modułem przy podanym porządku czynników koproduktu; konwencja obowiązuje w dalszych sekcjach. Pięć bloków dowodów, 16 unikalnych etykiet, środowiska zbilansowane. Odsyłacze do AT-12/14/16/17 i wewnętrzne sprawdzone przez porównanie nazw etykiet; AT-15 również odczytano (blob 24f4f8f7c24ed930d74c0fdc6377b124163ca09c), nie zawiera konstrukcji algebry Hopfa Steenroda. Zweryfikowano bibliografię i podstawowe stwierdzenia w Beaudry–Campbell, sekcja 3, Milnor 1958 i Wang–Xu, EMS Magazine, sekcja 5; dokładne lokalizatory oraz pełna weryfikacja hipotez pozostają do odbioru. Brak kompletnego przeszukania archiwów (indeks wyszukiwania ograniczony do gałęzi domyślnej). Przykłady i obliczenia zbiorczo w kolejnych sekcjach. Szkic 2/7, bez zaliczonej stabilizacji, E3/DG-01 i CI/PDF. Katalog aktywny i rejestry niezmienione. Następnie sekcja 3: kompleks cobar, identyfikacja Ext i rachunki niskich dwustopni; zachować konwencję lewego komodułu.

## AT-33 — druga partia kandydata (08.12.2026)
Commit a0362e1ed77e2fe47424b20defd0cebf1f7eb16b, blob dfaaa6e3fe328d59f512c2c6e89212eb226e4e4e. Dopisano sekcję 3: dwugradowane Ext, znormalizowana wolna rezolucja bar z dowodem kwadratu różniczki i homotopią kontraktującą, kompleks cobar lewego komodułu, identyfikacja z Hom rezolucji bar i Ext, rachunek wszystkich dwustopni o 0<=t<=4 dla widma sfery. Podano bazy, obrazy, rzędy, jądra, klasy h0,h1,h2 i ich niskie iloczyny; identyfikacja mnożenia z iloczynem Yonedy pozostaje otwarta. Jawnie zaznaczono, że zakres t<=4 nie wystarcza do ustalenia wszystkich różniczek w odpowiadających stopniach stabilnych. Odsyłacze KAT-24 do definicji Ext i niezależności funktorów pochodnych sprawdzono w źródle o blobie 9cde627131db132316eaf3b358343638bbdfbed8. Zgodność podstawowej konstrukcji cobar i Ext porównano z nLab, Introduction to the Adams Spectral Sequence (sekcja o kompleksie cobar). Kontrola składniowa: 22 unikalne etykiety, zagnieżdżenie środowisk bez rozbieżności, 7 dowodów i 1 przykład, 3/7 sekcji. Rachunki rozpisano w szkicu, nie zaliczono niezależnego audytu przykładu. Bez CI/PDF, integracji i zmian formalnych rejestrów. Następnie sekcja 4: dokładna para wieży Adamsa, identyfikacja E2 i twierdzenie o zbieżności z dokładnymi hipotezami; kontrola archiwów nadal niepełna.

## AT-33 — trzecia partia kandydata (08.12.2026)
Commit a53d7b4a76c1112b0ceb09793908350370a93f19, blob 2c7c46a1636d4ae8f985a2cf0d8f5c3160924893. Dodano sekcję 4: krótkie ciągi dokładne kohomologii wieży, wolność modułów kohomologii sum klinowych przesunięć H, rezolucję rzutową H^*(X;k), dokładną parę z przedłużeniem dla s<0, indeksy pochodnych par i identyfikację E2 z dwugradowanym Ext. Rozróżniono lokalizację i uzupełnienie 2-adyczne grup skończenie generowanych, filtrację pierwotnej grupy od filtracji grupy docelowej. Twierdzenie o zbieżności oznaczono jako wynik zewnętrzny, ograniczony do widm zawieszeniowych punktowanych kompleksów CW o skończenie wielu komórkach w każdym wymiarze. Sprawdzono Beaudry–Campbell, Contemporary Mathematics 718 (2018), s. 122–127, założenie 4.7.1, stwierdzenie 4.7.11, twierdzenie 4.7.15, uwaga 4.7.16 i §4.8 (w tym obrazy stron). Kontrola składniowa: 31 unikalnych etykiet, środowiska poprawnie zagnieżdżone, 11 bloków dowodów, 1 przykład, 4/7 sekcji. Bez niezależnego audytu, CI/PDF i integracji. Następnie sekcja 5: multiplikatywność, zgodność z iloczynem Yonedy, klasy h0,h1,h2, obliczenie niskich stabilnych grup z uzasadnieniem różniczek i rozszerzeń. Kontrola archiwów pozostaje niepełna.

## AT-33 — czwarta partia kandydata (08.12.2026)
Commit 4246b96dd3677a5ffc337073db8d9a923e3a100c, blob 2462e819b87d39d564fcf9a89d84914768d7fc14. Dodano sekcję 5: dowód zgodności konkatenacji cobar z iloczynem Yonedy przez jawne podniesienia cocykli na rezolucji bar, zewnętrzne twierdzenie o multiplikatywności, wykrywanie klas, pełne kolumny Ext dla 0<=t-s<=4 (wynik zewnętrzny), dowód indukcyjny braku różniczek w kolumnach 0–3, odtworzenie uzupełnionych grup Z_2, Z/2, Z/2, Z/8, 0 oraz relacja eta^3=4nu po uzupełnieniu. Nu wybrano jako element wykrywany przez h2, bez dodatkowego dowodu identyfikacji konkretnego odwzorowania Hopfa. Model ukrytego rozszerzenia porównuje Z/4 i (Z/2)^2 przy filtracji z luką. Źródła: Mosher–Tangora, rozdział 18, tw. 2 pkt 6–9, tw. 3, rys. 1, s. 202–205; Beaudry–Campbell §4.8 s. 127–128; Isaksen–Wang–Xu, Classical and C-motivic Adams Charts, §1. Sprawdzono tekst źródeł i obrazy tablic/stron. Nie wyprowadzano pełnych kolumn Ext z ograniczonego rachunku t<=4. Statycznie 39 unikalnych etykiet, brak błędów zagnieżdżenia, 13 bloków proof, 3 przykłady, 5/7 sekcji. Bez niezależnej stabilizacji, E3/DG-01, CI/PDF i integracji. Następnie sekcja 6: ciąg Eilenberga–Moore’a, warunki zbieżności, przykłady przestrzeni pętli i problem rozszerzeń. Kontrola archiwów nadal niepełna.

## AT-33 — piąta partia kandydata (08.12.2026)
Commit f1ac90b97b3e454c8cde9bb8225c982a9bb95f46, blob 03c8182008ac1ebb62ae9a35b8ac7d84bafad483. Dodano sekcję 6: kohomologiczny ciąg Eilenberga–Moore'a dla produktu włóknistego nad jednospójną bazą, dwugradowane Tor, ograniczenie t>=2s z rezolucji bar i wniosek dla przestrzeni pętli. Dla sfer S^n, n>=2, nad F_2 wyprowadzono E2=E∞, kohomologię z iloczynem potęg dzielonych oraz homologię z iloczynem Pontriagina F_2[b], |b|=n-1, z analizą rozszerzeń i koproduktu. Przykład S^1 pokazuje niemożność bezwarunkowego przeniesienia twierdzenia o zbieżności: nieprzeliczalne H^0 przestrzeni pętli a przeliczalna suma skończonych poziomów hipotetycznej filtracji. Źródła zewnętrzne sprawdzone w tekście i na obrazach stron: Hatcher, Spectral Sequences in Algebraic Topology, rozdz. 3, tw. 3.2, s. 8–12; Baker, New York J. Math. 18 (2012), tw. 2.1, 2.4, uw. 2.5, s. 64–65 (dla trywialnej wiązki nad punktem). Nie dowodzono topologicznego twierdzenia porównawczego. Właściciele zależności: AT-12 (blob de5f8ed4ad6ecc3835f94fc97daeb4fb86141844) i KAT-24 (9cde627131db132316eaf3b358343638bbdfbed8). Statycznie: 47 unikalnych etykiet, brak błędów zagnieżdżenia środowisk, 15 dowodów, 5 przykładów, 6/7 sekcji. Bez niezależnej stabilizacji, E3/DG-01, CI/PDF i integracji. Następnie sekcja 7: orientacja w ciągach Maya i Adamsa–Novikova z rozgraniczeniem zakresu przyszłych rozdziałów. Kontrola archiwów nadal niepełna.
