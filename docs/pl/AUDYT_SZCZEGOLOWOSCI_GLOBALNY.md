# Ponowna kontrola szczegółowości całej Biblioteki Matematycznej

**Decyzja użytkownika: 29.11.2026.** Zakres globalny, bez wyjątków tematycznych.
Wzorzec: DG-01 (`chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex`).
Rejestr: [global_detail_audit.json](../../catalog/global_detail_audit.json).

Migawka `c193f0abc4295a591301b59bfeffb8713652d949`: 25 skryptów katalogowych, 658 unikatowych aktywnych rozdziałów, 4 źródeł roboczych TeX pod drafts/pl. Nowe rozdziały dopisywać do zakresu; każda zmiana źródła wymaga kontroli zmienionego zakresu, przed przywróceniem statusu pełnego audytu.

## Kryterium odbioru (nie nowa norma; egzekwowanie AGENTS.md)

- Czytać każdy dowód, obliczenie, przykład, kontrprzykład i uzasadnienie w uwadze; nie tylko bloki proof.
- Dla każdej jednostki: wskazać założenia, cel, konstrukcję, dobrze określoność, przejścia rachunkowe, przypadki, hipotezy cytowanych twierdzeń, wniosek. Sprawdzać konkretną treść; długość, liczba wzorów i automatyczne testy nie rozstrzygają kompletności.
- Dopuszczalne odwołanie do wcześniej udowodnionego twierdzenia zamiast powtarzania dowodu; wymagane wskazanie wyniku i sprawdzenie hipotez. Wynik zewnętrzny oznaczyć jawnie, z dokładnym źródłem.
- Dla przykładów stosować jednorazową weryfikację rachunkową zgodnie z [audytem przykładów](AUDYT_PRZYKLADOW.md); dalsze odczyty koncentrują się na adekwatności uzasadnień i nie powielają sprawdzonych rachunków bez konkretnej przyczyny. Od 16.12.2026 jeden audyt naprawczy, jeden wspólny E3/DG-01 i jeden wspólny S3/R3 zastępują 2+1 i 1+1 we wszystkich skryptach; naprawy R3/S3 wcześniej odebranych jednostek wymagają tylko jednego lokalnego odczytu zgodnie z AGENTS.md §5.1 (decyzja 09.12.2026).
- Raportować zakres rzeczywiście przeczytany (etykiety lub numery sekcji, także nieoznaczone przykłady), wykryte luki, poprawki, aktualny blob i zakres jeszcze nieprzejrzany.
- Odbiór wymaga pełnego udokumentowanego pokrycia wszystkich jednostek i spełnienia AGENTS.md §5–6. Wykorzystuj istniejące dowody audytowe zgodne ze źródłem i zależnościami; uzupełniaj wyłącznie brakujące kontrole. Bezpośredni odbiór E3 przykładów nie zastępuje pełnego odbioru DG-01. CI PASS nie jest statusem audytu merytorycznego.
- Priorytet: wykryte luki w bieżących rozdziałach, następnie pozostałe rozdziały wszystkich skryptów; zachować istniejące identyfikatory i kanonicznych właścicieli. Nie rozszerzać tematyki w trakcie tej kontroli bez zgody.

## Bramka DK-01 (od 08.12.2026)

Obowiązkowo osobno dokumentować pokrycie kompletności wszystkich definicji, sformułowań i nieformalnych wprowadzeń oznaczeń, łącznie z typami obiektów i ich strukturą macierzystą. Nowy DG-01 pozostaje zablokowany bez udokumentowanej DK-01. Wszystkie historycznie odebrane rozdziały podlegają celowanej kampanii [DK-01](AUDYT_KOMPLETNOSCI_DEFINICJI.md); zachować uzyskane odbiory E3/DG-01. Po naprawie R3/S3 wykonać jeden lokalny odczyt zmienionego sformułowania i dowodu; uznać wcześniejszy czysty odczyt po ostatniej poprawce, nie ponawiać 2+1 ani niezmienionych jednostek.

## Historyczna migawka stanu (29.11.2026)

ALG-12 otwarty ponownie z powodu nadmiernie skrótowych przykładów; pierwsza poprawka objęła osiem przykładów. ALG-11 i ALG-13 wymagają ponownego pełnego audytu standardu. W GA nie przechodzić do ALG-14 przed zamknięciem otwartych kontroli. Pozostałe skrypty są objęte rejestrem, ale nie zostały na nowo przeczytane. Historyczne raporty pozostają świadectwem ówczesnego zakresu, nie nowej weryfikacji.

Aktualny stan wynika z rejestru global_detail_audit.json i zgodności blobów, nie z powyższej migawki. Nie deklarować wykonanej pracy w tle ani automatycznego wykonania pełnego przeglądu.

## Procedura nadrzędna

Kolejność rozbudowy, stabilizację, odbiór techniczny i globalny audyt spójności określa [AGENTS.md](../../AGENTS.md), §5–7. Niniejszy dokument określa szczegółowe kryteria i dowody, nie odrębną kolejność pracy.
