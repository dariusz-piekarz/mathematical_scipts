# Niezależny audyt szczegółowości przykładów i kontrprzykładów

Decyzja: 29.11.2026. Aktualizacja 04.12.2026: bezpośredni pełny odbiór E3 przykładów już spełniających standard, bez obowiązkowych audytów stabilizacyjnych. Aktualizacja 07.12.2026: dla nowych i poprawianych przykładów wystarcza jeden czysty audyt oraz jeden odrębny sceptyczny odbiór (1+1). Obowiązuje wszystkie polskojęzyczne skrypty, także wcześniej zatwierdzone i nowe rozdziały. Wzorzec: [DG-01](../../chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex). Rejestr: [example_detail_audit.json](../../catalog/example_detail_audit.json).

## Zakres i kryteria

Kontrola dotyczy tylko przykładów, kontrprzykładów i obliczeń pełniących ich funkcję (również w uwagach, tekście ciągłym, rysunkach i zastosowaniach). Nie zastępuje audytu dowodów, języka, terminologii ani pełnego audytu rozdziału. Wynik ogólnego audytu ani historyczny PASS nie przenosi się automatycznie na status E3.

- Określ obiekt, dane, dziedzinę, cel oraz założenia.
- Sprawdź dobrze określoność, istnienie i jednoznaczność tam, gdzie mają znaczenie, oraz wszystkie nietrywialne warunki stosowanej definicji.
- Rozpisz każdy istotny rachunek, konstrukcję i przejście. Wskaż stosowany wynik i sprawdź jego hipotezy; poprawne, wystarczająco precyzyjne odwołanie zastępuje ponowne dowodzenie.
- W kontrprzykładach wskaż własność zachodzącą i niezachodzącą oraz udowodnij obie, jeśli są istotne.
- Uzasadnij przypadki szczególne, wartości brzegowe i degeneracje, jeżeli wpływają na wniosek.
- Wyjaśnij rezultat; w razie potrzeby zastosuj czytelny rysunek, ale nie wymagaj go mechanicznie.
- Nie rozciągaj prostych przykładów sztucznie: bezpośrednie rachunki i oczywiste zastosowania definicji nie wymagają zbędnego powtarzania. Długość, liczba formuł ani liczba środowisk LaTeX nie rozstrzygają jakości.
- Nie dodawaj nowych przykładów bez zgody użytkownika. Jeżeli przykład jest bezwzględnie potrzebny, zgłoś konkretną lukę, proponowany przykład i uzasadnienie; nie dodawaj go samodzielnie. Konieczne uzupełnienia już istniejącego wywodu traktuj jako poprawki.

### Jednorazowa kontrola rachunków (07.12.2026)

Poprawność rachunkową danego przykładu weryfikuj od podstaw tylko raz i dokumentuj wynik. W następnych odczytach korzystaj z tego dowodu na zgodnych źródłach i zależnościach; nie powtarzaj obliczeń ręcznych ani testów numerycznych lub symbolicznych wyłącznie dlatego, że zmieniła się faza audytu. Ponów tylko rachunki dotknięte zmianą danych, metody lub istotnych zależności albo konkretną, uzasadnioną wątpliwością. Głównym celem dalszych odczytów jest adekwatność rozpisania rozwiązania: trudne i nieoczywiste przejścia, konstrukcje oraz zastosowania twierdzeń uzasadniaj szczegółowo, elementarne rachunki mogą być skrótowe, o ile pozostają czytelne i odtwarzalne. Sceptyczny odbiór sprawdza również hipotezy, logikę, przypadki brzegowe i odsyłacze, ale nie wymaga ponownego przeliczenia już zweryfikowanych rachunków.

## Statusy (wyłącznie przykłady)

| Status | Znaczenie |
|---|---|
| E0 | Brak pełnego odbioru i potwierdzonych usterek; może obejmować przegląd wstępny. |
| E1 | Potwierdzona potrzeba istotnej rozbudowy co najmniej jednego przykładu. |
| E2 | Potwierdzone lokalne uzupełnienia. |
| E3 | Wszystkie przykłady i kontrprzykłady zweryfikowane i niezależnie skontrolowane na aktualnym blobie, po ewentualnych poprawkach; CI i PDF potwierdzone. |

E1 i E2 nie oznaczają przeczytania pozostałych przykładów. E0 nie jest oceną negatywną. Brak środowiska `przyklad` jest jedynie sygnałem do sprawdzenia tekstu ciągłego, a nie automatycznym defektem. Rozdział wprowadzający bez przykładów może otrzymać E3 tylko po jawnym uzasadnieniu adekwatności takiej struktury.

## Procedura

1. Uzgodnij rejestr z aktualnym katalogiem książek; nowe rozdziały wpisuj jako E0. Identyfikuj je ścieżką kanoniczną, nie numerem PDF. Przy scalaniu gałęzi zachowuj potwierdzone ustalenia, ale sprawdzaj zgodność blobów.
2. Przeczytaj wszystkie jednostki przykładowe, także nieoznaczone; odnotuj identyfikatory/sekcje i zakres nieprzejrzany. Zapisz konkretną lukę, jej uzasadnienie i aktualny blob.
3. Dla istniejącego materiału bez rozbudowy, jeżeli pełny krytyczny audyt wszystkich przykładów wykaże, że już spełniają standard E3, bez koniecznych poprawek, zalicz bezpośredni odbiór merytoryczny (`direct_e3_review`). Nie wymagaj audytów stabilizacyjnych ani osobnego powtórzenia tej samej oceny. Jeżeli konieczne są poprawki, wykonaj je, nie zmieniając zakresu ani stabilnych etykiet, i zastosuj procedurę 1+1 po ostatniej istotnej poprawce. Nowe przykłady również odbieraj ścieżką 1+1. Po bezpośrednim odbiorze lub stabilizacji uruchom właściwe pełne CI, w razie potrzeby poprawki techniczne i ponowienia do PASS, następnie sprawdź finalny PDF (w tym rysunki). Reguła 2+1 dla dowodów i innych jednostek teoretycznych nie zmienia się; nie powtarzaj drugiej stabilizacji przykładów w ramach DG-01. Można wykorzystać wspólny PASS dla niezmienionych wejść; odrębny rejestr E nie wymaga dublowania kompilacji.
4. Ustaw E3 wyłącznie po pełnym odbiorze; wpisz datę, zweryfikowany blob, zakres oraz ścieżkę raportu z dowodami kontroli i CI. Zmiana blobu po odbiorze wymaga ponownego potwierdzenia zmienionego zakresu; dla czysto technicznej poprawki wystarczy udokumentowana kontrola równoważności treści i aktualne dowody techniczne, bez zerowania audytów merytorycznych. Przy zmianie merytorycznej ponów właściwe audyty. Zachowaj historię ustaleń i oba bloby.
5. Statusy E pozostają niezależne od statusów w global_detail_audit.json oraz global_library_inventory.json. Aktualizuj rejestr po każdej partii kontroli, nie dopiero po zakończeniu całej książki.


## Deterministyczna kolejka i wskaźnik postępu

W ramach domyślnej kampanii samodzielnych audytów przykładów nie wybieramy kolejnego rozdziału doraźnie. Odrębne dyspozycje użytkownika i odbiory nowego materiału nie podlegają ograniczeniom tej kampanii. Źródłem kolejności jest [example_detail_queue.json](../../catalog/example_detail_queue.json), a jedynym źródłem statusu poszczególnych rozdziałów pozostaje rejestr E. Selektor [scripts/example_audit_queue.mjs](../../scripts/example_audit_queue.mjs) wyznacza kolejkę w sposób tylko do odczytu. Uruchomienie z katalogu repozytorium: `node scripts/example_audit_queue.mjs` (opcjonalny argument: katalog repozytorium). Wynik JSON zawiera osobne kolejki merytoryczną i techniczną, jawne blokery, pierwsze zadanie i liczby rozdziałów; selektor nie zmienia statusów ani nie uruchamia CI.

Na polecenie użytkownika każda iteracja merytoryczna obejmuje zwykle 2–3 różne rozdziały tego samego aktywnego skryptu (pole `next_material_batch`, maksymalnie trzy). Dla każdego zapisujemy wynik, blob i bezpośredni odbiór E3 albo licznik 1+1; poprawka jednego rozdziału nie zeruje liczników innych, chyba że zmienia ich istotną zależność. Nie zaliczamy wielokrotnie tego samego odczytu. Jeżeli pozostał jeden rozdział lub jego rozmiar wymaga osobnego przebiegu, dopuszczamy mniejszą partię. Kolejka techniczna pozostaje odrębna.

1. Przed każdym wyborem odśwież katalog, rejestr, konfigurację kolejki i aktualne bloby źródeł. Brakujący aktywny rozdział traktuj jako E0; zarejestruj go bez nadpisywania równoległych zmian. Ścieżki wycofane raportuj oddzielnie, nie uznawaj za ukończone. Zmienione źródło lub istotna zależność wymaga kontroli dotkniętego zakresu.
2. Bieżące polecenie użytkownika ma pierwszeństwo przed kolejką domyślną. Od 29.11.2026 aktywna jest wyłącznie kampania: LST (Logika i teoria mnogości) → MMT (Metamatematyka) → NSL (Logika nieklasyczna), z kolejnością rozdziałów według aktualnego katalogu. Zapisano ją jako `active_books` w konfiguracji; `bootstrap_enabled: false` wstrzymuje poprzednią kolejkę startową bez usuwania jej pozycji. Pozostałe skrypty są odroczone, nie zaliczone. Po zakończeniu tych trzech skryptów nie przechodź automatycznie do innych; czekaj na nową dyspozycję. W kampanii nieograniczonej obowiązuje kolejność `book_order`, ewentualnie włączona kolejka startowa; nowe skrypty dopisuj na końcu w kolejności katalogowej. Nowe rozdziały aktywnego skryptu trafiają do jego kolejki w miejscu katalogowym. Nie otwieraj E3 bez zmiany źródła/zależności lub udokumentowanego powodu.
3. Wybierz ścieżkę bezpośrednią lub stabilizacyjną zgodnie z punktem 3 sekcji „Procedura” oraz AGENTS.md §5. E0–E3 oznaczają stan/luki, nie liczbę odczytów.
4. Dla nowych zaliczeń zapisz w rekordzie rozdziału tablicę `clean_audit_evidence`: na ścieżce bezpośredniej dokładnie jeden wpis o fazie `direct_e3_review` po pełnym odczycie obejmującym przypadki brzegowe i próbę podważenia wyników (nie przegląd częściowy); na ścieżce 1+1 jeden wpis o fazie `stabilization`, drugi `skeptical_confirmation`, w kolejności wykonania. Dotychczasowe poprawne sekwencje 2+1 pozostają ważne; jeśli dwa odczyty stabilizacyjne już zapisano, kolejny jest sceptyczny, bez usuwania historii. Zachowuj poprzednie dowody jako historię, nie fabrykuj zaliczeń. Każdy ma `clean: true`, `blob` (aktualny reviewed_blob), `dependency_blobs` (mapa istotnych ścieżek do blobów), różny `review_id` oraz różną ścieżkę `report`. Ustal zakres zależności w raporcie; selektor sprawdza ich zgodność, a nie samodzielnie odkrywa wszystkie zależności ani niezależność recenzenta. Rozbieżność dowodów wymaga ponownej kontroli. Historyczne E3 zachowuj na zgodnym źródle, sprawdzając również istniejące dowody zależności i odbioru; nie nadawaj nowego E3 na podstawie samego selektora.
5. Kolejka techniczna obejmuje zakresy po udokumentowanym pełnym bezpośrednim odbiorze E3 albo po 1+1 (lub wcześniej udokumentowanym 2+1). Grupuj do pięciu rozdziałów jednego skryptu lub mniej na końcu jego kolejki merytorycznej; przy zgodnych wejściach jeden właściwy pełny CI i jeden finalny PDF mogą obsłużyć całą partię. W razie technicznych usterek stosuj obowiązującą procedurę poprawek i ponowień. Zmiana merytoryczna cofa zakres do kolejki merytorycznej. Blokada CI/PDF nie może powodować oznaczenia E3 ani wstrzymywać audytu pozostałych rozdziałów; zapisz ją w rejestrze. Wcześniejsze celowane CI nadal dopuszczalne zgodnie z AGENTS.md.
6. Jeśli kontynuacja danego zakresu rzeczywiście jest niemożliwa (np. brak niezależnego odbioru), zapisz `queue_blocker: {"blob": "...", "reason": "..."}` z konkretną przyczyną. Selektor pokazuje zablokowany zakres osobno i wybiera następny niezablokowany. Po ustąpieniu przeszkody usuń wpis; nie wykorzystuj go do dowolnego omijania rozdziałów. Wskaźnikiem postępu jest pierwsza niezakończona jednostka obliczona z rejestru, nie ręczny licznik rozdziałów ani osobna kopia statusu.

Migawka początkowa obejmuje 25 skryptów i 669 rozdziałów z katalogu iteracji 6. E0: 659, E1: 2, E2: 8, E3: 0. To stan inicjalizacji rejestru, nie wynik pełnego przeglądu. DG-01 jest wzorcem, ale nie otrzymuje E3 bez odrębnego odbioru. Dodatkowe gałęzie i nowe skrypty należy objąć rejestrem przy ich integracji; nie uznawać nieobecnych w katalogu źródeł za sprawdzone.

## Procedura nadrzędna

Kolejność rozbudowy, stabilizację, odbiór techniczny i globalny audyt spójności określa [AGENTS.md](../../AGENTS.md), §5–7. Niniejszy dokument określa szczegółowe kryteria i dowody, nie odrębną kolejność pracy.
