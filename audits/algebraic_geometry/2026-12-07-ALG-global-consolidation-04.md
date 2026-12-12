# ALG — globalny graf i historyczne migawki (07.12.2026)

Migawka źródeł: 61e1d0be269f26c2350fd572b0f7c38da86168c5. Bez zmian TeX i rejestrów E3/DG-01.

## Graf

Zebrano pełne aktywne źródła 25 rozdziałów i trzy wspólne pliki z shared/pl (rozdmuchanie_punktu_normalna.tex, rozdmuchanie_punktu_kohomologia.tex, slabe_twierdzenie_lefschetza.tex). Wspólne pliki mają warunkowe zabezpieczenia przed podwójnym składem i po dwie etykiety historyczne na jeden wynik. Ujęto obie gałęzie warunkowe w skanie leksykalnym. Zapis danych: [graf](2026-12-07-ALG-global-reference-graph.json).

- 28 źródeł, 1517 etykiet, 1771 wystąpień odsyłaczy, 809 bloków proof; brak duplikatów etykiet.
- 1637 wystąpień odsyłaczy wewnętrznych z rozpoznanym celem; 134 wystąpienia zewnętrzne, 87 różnych kwalifikowanych celów. Zewnętrzne odsyłacze oczekują uzgodnienia z aktualnymi właścicielami i aliasami.
- Skan początkowy: 665 wierzchołków, 1010 różnych krawędzi pomiędzy odrębnymi jednostkami, brak nietrywialnych silnie spójnych składowych. Trzy pozorne samoodwołania sprawdzono na źródłach: ALG-01, linie 1173 i 1269, są odpowiednio odsyłaczami słabego twierdzenia Hilberta o zerach do lematu o trywialnym rozszerzeniu i silnego twierdzenia do lematu Rabinowitscha; odroczone dowody nie należą do poprzedniego lematu. ALG-06, linia 813, identyfikuje dowodzone twierdzenie o 27 prostych w nagłówku proof. Skorygowano przypisania i wyłączono odsyłacze identyfikujące dowód z przesłanek.
- Po uzgodnieniu i dołączeniu 30 wybranych krawędzi z wcześniejszych celowanych kontroli (część z nich stała się jawna po poprawkach): 667 wierzchołków, 1016 różnych krawędzi, brak samopętli i nietrywialnych silnie spójnych składowych. Wszystkie 30 par celów istnieje.
- Jest to graf leksykalnych odsyłaczy z proof oraz wybranych potwierdzonych zależności niejawnych, nie kompletny graf semantyczny wszystkich przesłanek. Skan przypisuje proof do poprzedniej rozpoznanej jednostki; odroczone dowody wymagają ręcznego przypisania. Nie jest to dowód globalnej acykliczności między wszystkimi skryptami. Cykl odsyłaczy między rozdziałami ALG-04/14 istnieje, lecz rozliczona ścieżka dowodowa używa różnych twierdzeń i nie tworzy cyklu.

## Historyczne migawki zależności

Zapis szczegółowy: [porównania](2026-12-07-ALG-dependency-snapshot-reconciliation.json). Odczytano aktualne wpisy obu rejestrów i wszystkie 29 ścieżek występujących w mapach zależności E3. DG-01 w odczytanym polu clean_audit_evidence nie zawiera map dependency_blobs (brak danych nie jest PASS). E3: 144 wystąpienia mapowań, 58 różnych trójek odbiorca–ścieżka–blob. Po poprawkach A+B+C 80 wystąpień jest niezgodnych z bieżącym blobem, 32 różne pary odbiorca–migawka zależności, dotyczące 9 odbiorców (ALG-13,14,15,18,20,21,22,23,24). 19 różnych par stary–aktualny blob źródła porównano sekcjami, z pominięciem komentarzy i różnic białych znaków. Nie stwierdzono żadnego usunięcia ani dodania etykiety lub nagłówka sekcji w tych porównaniach. Zapisano listy zmienionych sekcji oraz jawnych celów dla każdej pary. Nie utożsamiamy zachowania etykiet z niezmiennością dowodu.

Historyczne zmiany ALG-04, AA-13, AA-18 i TOP-23 są obszerniejsze; wymagają celowanego odczytu istotnych dowodów i ustalenia wpływu na odbiorców. Zmiany po konsolidacji w ALG-01,05,06,12,16,17,19,20,22,23 mają udokumentowany zakres w raportach A–C; porównać zmienione jednostki z zastosowaniami w odbiorcach. AA-17: zmieniona sekcja dalszego związku z algebrą liniową; LIE-02: zmiany w sekcjach nawiasu Liego i twierdzeń Engela oraz Liego. Wcześniejsze porównanie 31 deklaracji w implicit-dependencies-01 zachować, nie powtarzać go mechanicznie.

Własne bloby 8/25 rozdziałów zgodne z dawnym odbiorem E3; pozostałe 17 zmieniono w A+B+C. Historyczne zaliczenia zachowano, nie przyznano odbioru na nowych blobach. Nadal otwarte są: pełna rewalidacja istotnych zmian dowodów i zależności, uzgodnienie 87 zewnętrznych kwalifikowanych celów (w tym KAT/CAT i migracja TG), synchronizacja monolitów/fixture/manifestów, wykonanie resolvera, CI i wizualny odbiór trzech tomów.

Następnie: uzgodnić zewnętrzne odsyłacze i aliasy, rozliczyć konkretne zmienione dowody w historycznych migawkach, rewalidować wyłącznie dotknięte jednostki i zależności, następnie odbiór techniczny. Nie powtarzać zaliczonych audytów niezmienionego materiału.
