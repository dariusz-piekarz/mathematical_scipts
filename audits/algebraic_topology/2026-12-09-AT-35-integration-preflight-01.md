# AT-35 — preflight integracyjny (01)

Data 09.12.2026. Baza ITER6: e0d95bd9decefe79a0a8b12f60f83dae326e02c1. Gałąź przygotowawcza at-35-integration-staging. Źródło kandydata `sources/pl/algebraic_topology_candidate/35-ekwiwariantna-topologia-algebraiczna.tex`, blob `22a1e4bb8a69f6e11be085de1e03bc4b8a212e8f`. Nie zmieniono TeX, aktywnego katalogu ani ITER6.

## Zgodność dowodów odbioru
Odczytano AGENTS.md, aktualny plan AT, raport odbioru sceptycznego przykładów, przegląd materiałowy i instrukcję żądań CI. Porównano wszystkie 14 ścieżek i blobów zależności z raportu 2026-12-09-AT-35-examples-skeptical-review.md z nieuciętym drzewem Git wskazanej bazy: 14/14 identycznych. Kandydat identyczny z raportem. Zachować udokumentowane 64/64 teorii 2+1, 21/21 dowodów, 7/7 przykładów 1+1 oraz 71/71 R3/S3. Nie powtarzano tych odczytów. Własna kontrola statyczna kandydata: 7 sekcji, 21 środowisk proof, 64/64 etykiet unikalnych, wszystkie bezpośrednie ref/eqref/pageref/autoref wewnętrzne rozwiązywalne. Kwalifikowane odsyłacze: dowód wcześniejszego odbioru (26 celów) na zgodnych zależnościach; wykonawczy resolver otwarty. Brak aktywnego pliku AT-35.

## Skan właścicieli — częściowy
Nieucięte drzewo Git: 7296 wpisów; skan nazw ekwiwariantnych/Bredona/Mackeya/Elmendorfa/Burnside'a nie ujawnił innego rozdziału ekwiwariantnego (topologia Mackeya w AF to inna konstrukcja). Skan tekstowy, niewrażliwy na wielkość liter, nazw ekwiwariantności, Bredon, Mackey, Elmendorf, Burnside, kategorii orbit, konstrukcji Borela i G-CW:
- sources/pl/topologia_algebraiczna(2).tex — 24489 wierszy, 4 trafienia (diagonalne i klasy ekwiwariantne w kontekście operacji; wymaga kontekstowego rozstrzygnięcia).
- sources/pl/teoria_kategorii.tex — 1380 wierszy, 2 trafienia (działania jako funktory, etykieta mat-equivalence).
- archiwalni kandydaci AT-32/33/34 — odpowiednio 1, 1, 5 trafień (etykieta equivalence, zapowiedź ekwiwariantnego rozszerzenia, ekwiwariantność w kohomologii grup).
- sources/pl/differential_geometry_and_topology/05-algebra-abstrakcyjna(2).tex, 06-algebra-homologiczna(1).tex, 07-homotopia-nakrycia-cw(1).tex, 08-homologia(1).tex, 09-wyzsze-grupy-homotopii(1).tex — 5/5 bez trafień.
Skan pełnych tekstów 10 plików; większa partia przekroczyła limit wywołań konektora. To nie jest pełna kontrola globalnej unikalności. Pozostałe źródła aktywne i archiwalne, kontekst trafień oraz globalne kolizje etykiet pozostają do sprawdzenia.

## Plan techniczny
Katalog AT ma 35 pozycji (00–30, 32–34, dodatek 31). Nowy plik docelowy `chapters/pl/algebraic_topology/35-ekwiwariantna-topologia-algebraiczna.tex` i jego input wstawić po AT-34, przed \\appendix i AT-31. Po aktywacji 36 pozycji; zachować numerację i 64 etykiety, jawnie uzgodnić ewentualne techniczne różnice nagłówka. Uzgodnić kolejność wpisów w catalog/books.json, catalog/audit_registry.json, catalog/example_detail_audit.json, catalog/global_detail_audit.json oraz catalog/global_library_inventory.json; przed CI/PDF nie nadawać formalnego E3/DG-01. Nie nadpisywać równoległych wpisów innych skryptów.

Odczytano bieżące workflow preflight, resolver oraz stare staging-check/global-staging: staging-check jest historycznym testem 32 rozdziałów, nie nadaje się bezpośrednio do AT-35. Automatyczne filtry preflight/resolver nie obejmują nowej gałęzi AT-35; wybrać istniejący aktualny globalny workflow i właściwy sposób wyzwolenia po przygotowaniu wejść, nie osłabiać zabezpieczeń. Wykonawczy P2, testy, CI i PDF jeszcze nie wykonane.

Status: przygotowanie integracyjne rozpoczęte, bez aktywacji i formalnych awansów. Następnie domknąć skan właścicieli i kolizji etykiet, uzgodnić rejestry i aktywację na stagingu, wykonać P2 oraz CI/resolver/PDF. ITER6 zmienić wyłącznie po właściwym odbiorze i kontroli aktualnej podstawy.
