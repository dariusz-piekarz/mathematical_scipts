# RTPC-22 — sceptyczny odbiór i stan techniczny (14.12.2026)

Kontynuacja przydziału RTPC-DK01-22-2026-12-13 po 4dc8a62e2d6acfe402ae0108399f3ea0897d2c32; raport stabilization-2 blob 19bee258bfe3ecbe89c307688d475c0741086b5a. Odczytano AGENTS, standardy DG-01, DK-01, E3, terminologię, plan globalny, inwentaryzację i rejestry M/E. Źródło abae741bd98819c52b65116c024aacadcc3ec179, ostatnia zmiana a8230182ba4cda50c4715d7cfaa7abf2ec9878dd; zgodność 13/13 blobów zależności z raportem stabilization-1 potwierdzona ponownie. Nie ponawiano rachunków przykładów.

| Jednostka | R3 | S3 | Sceptyczna kontrola |
|---|---|---|---|
| def:vector-simple15b | PASS | PASS | Rozdrobnienie działa także dla nakładających się zbiorów i pustych komórek. |
| def:measurability15b | PASS | PASS | Zbiór wyjątkowy jest mierzalny; definicja nie wymusza mierzalności borelowskiej pierwotnego reprezentanta przy niezupełnej mierze. |
| def:weak-measurable15b | PASS | PASS | Wszystkie ciągłe funkcjonały, nie tylko rodzina normująca. |
| def:essential-separable-range15b | PASS | PASS | Domknięta ośrodkowa podprzestrzeń wystarcza dla dowolnego ośrodkowego zbioru wartości poza zbiorem zerowym. |
| thm:pettis-meas15b | PASS | PASS | Zupełność miary w pierwszym kierunku, gęstość sfery, normowanie także nad C, skończona miara przy ogonach i Borel–Cantelli. |
| rtpc:rem:pettis-arbitrary-measure | PASS | PASS | Wybór minimum ze skończonej rodziny nie wymaga kontroli miary ogonów ani sigma-skończoności. |
| rtpc:lem:strong-measurable-limit | PASS | PASS | Wspólny zbiór wyjątkowy, ośrodkowość domkniętej otoczki, mierzalność skalaryzacji z zupełności. |
| lem:strong-norm-measurable15b | PASS | PASS | Różnice aproksymacji i wspólny zbiór zerowy, bez niejawnego założenia mierzalności pierwotnych funkcji. |
| def:bochner-simple-integral15b | PASS | PASS | Dopełnienie podziału, skończona miara zapobiega nieskończonym współczynnikom. |
| def:bochner15b | PASS | PASS | Zbieżność w całce normy, nie sama zbieżność punktowa; istnienie granicy rozliczone w kolejnym dowodzie. |
| def:bochner-l1-space15b | PASS | PASS | Klasy a nie funkcje, dodatnia określoność normy, działania niezależne od reprezentanta. |
| thm:bochner-criterion15b | PASS | PASS | Obie implikacje, przypadek f=0 przy obcinaniu, majoranta 3||f||, operator T ciągły i liniowy; poprawna kolejność dowodów. |
| ex:bochner-continuous-functions15b | PASS | PASS | Dobrze określona krzywa w C([0,1]), aproksymacja także w punkcie 1, ciągłość ewaluacji, hipotezy kryterium i punktowe końce. Zachowany dowód rachunku. |
| thm:bochner-dct15b | PASS | PASS | Wspólny zbiór wyjątkowy, mierzalność granicy, majoranta 2g, dopuszczalność wartości nieskończonej g na zbiorze zerowym. |
| def:bochner-lp15b | PASS | PASS | Przypadek p=∞ i zerowej miary, dobrze określona norma klas. |
| thm:bochner-lp-complete15b | PASS | PASS | Sumowalny wybór podciągu, MCT dla p skończonego, przeliczalna suma zbiorów zerowych dla p=∞, kontrola ogonów i zbieżność pełnego ciągu. |
| cor:bochner-l1-complete15b | PASS | PASS | Identyfikacja z p=1, oszacowanie ogona dla wybranego podciągu. |
| thm:bochner-fubini15b | PASS | PASS | Mierzalny zerowy nadzbiór w nieuzupełnionym produkcie, zupełne miary czynników, gęstość prostokątnych funkcji, sumowalne błędy przekrojów i obie iteracje. Nie przenosimy wniosku na niezupełne czynniki bez zmiany reprezentanta. |
| prop:riemann-bochner15b | PASS | PASS | Jednostajna aproksymacja i zgodność sum, różnica między funkcją a klasą; kontrprzykład wymaga X≠0. |
| rtpc:ex:riemann-not-bochner-nonseparable | PASS | PASS | Hilbert nad R z nieprzeliczalnym zbiorem indeksów; znaczniki powtarzają się najwyżej dwukrotnie, ośrodkowe podprzestrzenie mają wspólny przeliczalny nośnik, słaba mierzalność nie daje silnej. Zachowany dowód rachunku sum. |
| rtpc:def:bochner-arbitrary-measure | PASS | PASS | Mierzalni reprezentanci i zbiory progowe, brak iloczynu nieskończonej miary przez zero. |
| rtpc:thm:bochner-arbitrary-measure | PASS | PASS | Zbiór zbieżności mierzalny, borelowski reprezentant, obcięcia na zbiorach skończonej miary, aproksymacja z uzupełnienia, niezależność granic, mierzalność przed całkowalnością normy granicy; nie zakłada sigma-skończoności. |
| rtpc:cor:bochner-arbitrary-variation | PASS | PASS | Wybór reprezentanta przed DCT, przeliczalna addytywność w normie, obie nierówności wariacji, zbiór pusty, skończoność miary wariacji. |

Merytorycznie 21/21 teorii 2+1, 12/12 dowodów, 2/2 przykładów 1+1, DK-01 23/23, bez nowych defektów. Źródło bez zmian. Nie oznaczono formalnego E3/DG-01.

## Odbiór techniczny

Rzeczywiste przebiegi push dla a8230182ba4cda50c4715d7cfaa7abf2ec9878dd:
- 49170112841 Migrated integration theory regressions PASS.
- 49170112783 Canonical content index and reference checks PASS.
- 49170112764 AF-15B FAIL, job 151258696399: trzy przestarzałe asercje tekstowe w tools/tests/test_functional_analysis_ch15b.py (aktualny blob 59ff0b8a780471caaf4586d0b9f24b292ce2c82e): test_diagonal_error_budget oczekuje "Z lematu Borela--Cantellego", źródło ma "Z pierwszego lematu Borela--Cantellego"; test_latex_relations oczekuje u_n\to f, źródło precyzuje zbieżność z argumentami punktowymi lub normą; test_variation_lemma_and_fubini_cross_sections_present oczekuje dawnego sformułowania przekrojów N, obecne podaje oba przekroje N_s i N^t z odpowiednimi kwantyfikatorami. Nie zmieniano testów ani nie pomijano bramki. Dostosować kontrakty do rzeczywistych, mocniejszych sformułowań, nie usuwać sprawdzanych własności.
- 49170112769 standards FAIL, job 151258696293: istniejący REVIEW RTPC-20:146 integral-domain 8e6c26c300f13d90ecf7289759b1f3a9745b39cf3b5db729c0725fad257eab0f. Nie otwierano matematyki RTPC-20.
- 49170112779 router FAIL, job 151258696888: Unregistered CI book routing: ['complex_analysis_i'], zakres infrastruktury centralnej. Nie zmieniano routera.
- Właściwy aktualny pełny RTPC/FSG CI/PDF niepotwierdzony; zapytanie o kolekcję workflow runs niedostępne przez konektor. Nie nadawano PASS na podstawie regresji.

Rejestry wspólne nadal mają RTPC-22 in_progress (DG), E0 i historyczne bloby. Nie awansowano statusów bez dowodu technicznego.

Następnie techniczne dostosowanie trzech kontraktów regresyjnych AF-15B, rozliczenie istniejącego REVIEW RTPC-20 bez ponawiania matematyki oraz przekazanie do centralnego odbioru zakresowego CI/PDF. Nie otwierać ponownie matematyki RTPC-22. Po przekazaniu następny uzgodniony rozdział RTPC-23 (Birkhoff).
