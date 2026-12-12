# AT — wymierna teoria homotopii: uzgodnienie odbiorów i preflight integracji 01

08.12.2026. Migawka aktywnego AT: a9d3c3ddef7a9334629124d2e1cbfc328862f8da. Kandydat: sources/pl/algebraic_topology_candidate/32-wymierna-teoria-homotopii.tex, blob d3af05b8e25ae7e2b247713717daf9050738f673, po lokalnej rewalidacji lematu o algebrze kohomologii. Zakres: wyłącznie przygotowanie integracji kandydata; nie modyfikuje się aktywnych rozdziałów, rejestrów aktywnego zakresu ani bramek innych sesji.

## Uzgodnienie dowodów odbioru z rejestrami

AGENTS.md §5.2, §5.4, §6, §10 oraz aktualne standardy audytów wymagają oddzielnych dowodów merytorycznych i technicznych. Nie nadano E3 ani DG-01/verified przed CI i odbiorem PDF na końcowych źródłach.

- Teoria: 29/29 jednostek, 13/13 dowodów, 7/7 sekcji w każdym odczycie 2+1. Raport końcowy: 2026-12-08-AT-rational-homotopy-skeptical-03-sections-06-07.md; lokalna rewalidacja: 2026-12-08-AT-rational-homotopy-cohomology-local-revalidation.md. Dowody pokrycia poszczególnych jednostek w raportach stabilizacji i sceptycznych odczytów, nie tylko liczniki.
- Przykłady: wszystkie siedem, 1+1. Raporty 2026-12-08-AT-rational-homotopy-examples-01-section-05.md, ...-examples-01-sections-06-07.md, ...-examples-skeptical-01-section-05.md i ...-examples-skeptical-02-sections-06-07.md. Ostatni odbiór na bieżącym blobie.
- Kandydat nie jest jeszcze pozycją aktywnego katalogu: catalog/books.json, catalog/example_detail_audit.json, catalog/global_detail_audit.json, catalog/audit_registry.json i catalog/global_library_inventory.json mają po 32 rozdziały AT, a rejestry E/M wykazują 32 E3 i 32 verified dla dotychczasowego zakresu. Nie przypisuje się tych statusów kandydatowi ani nie interpretuje ich jako bieżącego globalnego CI.
- Przy aktywacji utworzyć jeden wpis E0 (z dowodami ukończonego 1+1 i oczekującym odbiorem technicznym), jeden DG-01 in_progress (z udokumentowanym 2+1 oraz 1+1), wpis M/E linked w rejestrze centralnym z CI/PDF unknown, wpis inwentaryzacji z aktualnym blobem i właściwą pozycją. Po technicznym PASS i odbiorze wizualnym awansować E3/verified na rzeczywistym aktywnym blobie. Nie tworzyć konkurencyjnego rejestru statusów i nie przepisywać 32 historycznych wpisów. Przeniesienie dowodów matematycznych wyłącznie przy niezmienionym tekście i istotnych zależnościach.

## Kontrola lokalna odsyłaczy

Na wskazanej migawce odczytano wszystkie 32 aktywne źródła AT. Zestaw wejść książki jest identyczny z kolejnością katalogową. Kandydat ma 43 unikalne etykiety, 50 wystąpień ref, 17 różnych celów wewnętrznych i 15 różnych celów spoza kandydata. Każdy z 15 celów występuje dokładnie raz w aktywnym AT, w ośmiu wcześniejszych rozdziałach. Nie znaleziono kolizji etykiet kandydata z aktywnym AT ani istniejących jawnych odsyłaczy z 32 aktywnych plików do jego etykiet. Kandydat nie zawiera kwalifikowanych odsyłaczy atlasref. To kontrola lokalna, nie pełny dowód acykliczności Biblioteki.

| AT | Blob właściciela | Cele |
|---|---|---|
| 02 | 8dc1e70c99d47b034fc27f3aadfafbc31463f3d1 | thm:tensor-uni-v5 |
| 03 | 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1 | def:kohomologia-algebraiczna; sec:wspolczynniki-euler |
| 04 | c121a2d27a0a95276f4cfdc0dbe512fd38261c2f | def:sympleks-standardowy |
| 06 | e4e8fee73a5edffeaa50fbe308e8e6fb59e60416 | ch:wyzsza-homotopia; thm:pi-n-abelowe; thm:hurewicz-h1; thm:whitehead |
| 07 | a186c4026ff3b0f15a9a78bd763bab9709914a7c | lem:fib-wiazka-serre-v4; thm:fib-les-v4 |
| 08 | a0b3aa521a2b6eba7f6ddd57062f4decd47dc606 | ch:kohomologia-singularna; sec:at-wspolczynniki-uniwersalne |
| 11 | 7edb84c3eded92d6379c1df7cf9e4f0b681b1b3d | prz:formy-przeciecia-cp2-s2 |
| 14 | 4095949e6a1b0ca77f378a35f3cf016c302a13d6 | ch:postnikow-v7; thm:whitehead-square-v7 |

Wszystkie 8 blobów właścicieli są zgodne z reviewed_blob w obu rejestrach i source_blob/blob w inwentaryzacji; 8/8 w każdym porównaniu. Nie zmieniano właścicieli.

## Ujawnione blokady i plan integracji

Raport konsolidacji 25 potwierdza wcześniejsze scalenie 23f5b86025e3c095d1db3b4ada886f9028125d59, ale odnotowuje otwarte odbiory naprawianych bramek i metrykę pokrycia 0,248 wobec 0,4 oraz usterki ALG. Nie ingerujemy w ich naprawę.

Przed aktywacją:
1. Uzgodnić kolejność docelową. Proponowany technicznie najbezpieczniejszy wariant: dołączyć jako AT-32/TOP-32 na końcu obecnego katalogu, bez przesuwania 32 aktywnych rozdziałów i 402 historycznych aliasów. Jeżeli dodatek geometryczny AT-31 ma być ostatni w tomie, odłożyć jego przesunięcie do jednego etapu końcowego wszystkich pięciu rozszerzeń. Numer roboczy nie jest jeszcze decyzją o kolejności.
2. Dostosować sprawdzone twarde ograniczenia zakresu: tools/audit_algebraic_topology_global.py:62–63 (dokładnie 32), tools/audit_algebraic_topology_renumbering.py:33–34,97–101 (post-cutover dokładnie 32), application/scripts/audit_topology_resolver.py:24 (range(32)); historyczny workflow .github/workflows/algebraic-topology-staging-check.yml także utrwala 32. Zachować ścisłe testy kolejności, tożsamości 201 zachowanych etykiet i 402 aliasów z migracji AT-17 oraz walidację kompletności rejestrów; nie osłabiać zabezpieczeń. Rozdzielić warunki historycznej migracji od aktualnego katalogu. Zmiany wspólnych bramek skoordynować z bieżącą konsolidacją.
3. Na świeżej migawce sprawdzić właścicieli tematów w aktywnych i archiwalnych źródłach (pełny skan pozostaje otwarty), makra, numerację, ewentualne inne twarde oczekiwania testów. Włączając kandydata, zachować wszystkie etykiety i wystąpienia odsyłaczy; zaktualizować wejście książki, katalog, wprowadzenie (w uzgodnionym zakresie), rejestry, inwentaryzację, konfigurację i testy aplikacji w rzeczywiście dotkniętych miejscach. Nie usuwać jedynej kopii kandydata przed weryfikacją. W topic_registry.json, new_chapters.json, iteration_6_chapter_renames.json, ALIASY_PO_SCALENIACH.json i AUDYT_ROZDZIALOW.csv nie odnaleziono wpisów dotyczących wymiernej teorii homotopii/AT-32 w sprawdzonych miejscach; nie wnioskuje się z tego o całym repozytorium.
4. Najmniejszy istniejący zakres CI obejmujący nowy rozdział: algebraic-topology-global-audit.yml (aktualny pełny tom, potrójna kompilacja) i algebraic-topology-resolver.yml. Brak dedykowanego workflow AT-32 w sprawdzonej liście. Użyć właściwej bramki migracyjnej po jej dostosowaniu, zachować regresję i sprawdzić wszystkie strony nowego rozdziału PDF. Nie uruchamiać teraz CI na nieaktywnym kandydacie.
5. Formalne E3/DG-01 po technicznym odbiorze. Globalny audyt zależności po zakończeniu uzgodnionych rozszerzeń, bez automatycznego powtarzania odebranych audytów.

## Stan

Merytoryka: 2+1 teorii i 1+1 przykładów domknięte. Lokalne cele odsyłaczy: 15/15, zgodność blobów właścicieli 8/8 w obu rejestrach, kolizje 0. Uzgodnienie wymagań wpisów E/M wykonane, formalne wpisy jeszcze niewprowadzane. Kandydat i dotychczasowy aktywny katalog bez zmian. Nie wykonano migracji, globalnej kontroli archiwów, CI ani odbioru PDF. Następnie przygotowanie bezpiecznej adaptacji bramek zakresowych do 33 rozdziałów, z zachowaniem historycznych warunków migracji AT-17 i bez ingerencji w równoległą pracę.
