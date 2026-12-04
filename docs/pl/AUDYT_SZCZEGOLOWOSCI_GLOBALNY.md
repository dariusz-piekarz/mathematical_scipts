# Ponowna kontrola szczegółowości całej Biblioteki Matematycznej

**Decyzja użytkownika: 29.11.2026.** Zakres globalny, bez wyjątków tematycznych.
Wzorzec: DG-01 (`chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex`).
Rejestr: [global_detail_audit.json](../../catalog/global_detail_audit.json).

Migawka `c193f0abc4295a591301b59bfeffb8713652d949`: 25 skryptów katalogowych, 658 unikatowych aktywnych rozdziałów, 4 źródeł roboczych TeX pod drafts/pl. Nowe rozdziały dopisywać do zakresu; każda zmiana źródła wymaga kontroli zmienionego zakresu, przed przywróceniem statusu pełnego audytu.

## Kryterium odbioru (nie nowa norma; egzekwowanie AGENTS.md)

- Czytać każdy dowód, obliczenie, przykład, kontrprzykład i uzasadnienie w uwadze; nie tylko bloki proof.
- Dla każdej jednostki: wskazać założenia, cel, konstrukcję, dobrze określoność, przejścia rachunkowe, przypadki, hipotezy cytowanych twierdzeń, wniosek. Sprawdzać konkretną treść; długość, liczba wzorów i automatyczne testy nie rozstrzygają kompletności.
- Dopuszczalne odwołanie do wcześniej udowodnionego twierdzenia zamiast powtarzania dowodu; wymagane wskazanie wyniku i sprawdzenie hipotez. Wynik zewnętrzny oznaczyć jawnie, z dokładnym źródłem.
- Raportować zakres rzeczywiście przeczytany (etykiety lub numery sekcji, także nieoznaczone przykłady), wykryte luki, poprawki, aktualny blob i zakres jeszcze nieprzejrzany.
- Odbiór dopiero po pełnym audycie wszystkich jednostek i stabilizacji merytorycznej 2+1 zgodnie z AGENTS.md. Pełne CI zasadniczo po stabilizacji; poprawki techniczne i ponowienia do PASS, następnie kontrola finalnego PDF. Podczas audytów lekkie kontrole statyczne; wcześniejszy build tylko gdy uzasadniony. Czysto techniczna poprawka nie zeruje audytów jedynie po udokumentowanej kontroli niezmienności znaczenia i celu odsyłaczy między blobami; zmiana merytoryczna zeruje licznik dotkniętego zakresu. Status CI PASS nie jest statusem audytu merytorycznego.
- Priorytet: wykryte luki w bieżących rozdziałach, następnie pozostałe rozdziały wszystkich skryptów; zachować istniejące identyfikatory i kanonicznych właścicieli. Nie rozszerzać tematyki w trakcie tej kontroli bez zgody.

## Aktualny stan

ALG-12 otwarty ponownie z powodu nadmiernie skrótowych przykładów; pierwsza poprawka objęła osiem przykładów. ALG-11 i ALG-13 wymagają ponownego pełnego audytu standardu. W GA nie przechodzić do ALG-14 przed zamknięciem otwartych kontroli. Pozostałe skrypty są objęte rejestrem, ale nie zostały na nowo przeczytane. Historyczne raporty pozostają świadectwem ówczesnego zakresu, nie nowej weryfikacji.

Nie deklarować wykonanej pracy w tle ani automatycznego wykonania pełnego przeglądu.

## Kolejność rozbudowy (04.12.2026)

Dla nowego materiału obowiązuje [globalna procedura w AGENTS.md](../../AGENTS.md): pisanie zgodne z E3/DG-01 → audyty naprawcze → stabilizacja (+2) → merytoryczny odbiór E3/DG-01 → integracja i wymagany odbiór techniczny oraz formalne statusy rozdziału → kolejny rozdział. Dopiero po ukończeniu wszystkich rozdziałów z uzgodnionego planu rozbudowy i uzyskaniu przez wszystkie rozdziały skryptu statusów E3 oraz DG-01 wykonujemy globalny audyt spójności, odsyłaczy i acykliczności logicznej całego skryptu oraz jego istotnych zależności między skryptami. Nie powtarzamy go po każdym rozdziale. Po poprawkach końcowych ponawiamy wyłącznie dotknięte kontrole i odbiór techniczny zmienionych wejść. Bieżące lokalne kontrole odsyłaczy pozostają obowiązkowe. Odbiór E3/DG-01 wykorzystuje udokumentowane wcześniejsze kontrole i nie wymaga ich mechanicznego powtarzania. Istotna poprawka cofa tylko dotknięty zakres; nie zmienia się kryteriów jakości ani formalnych bramek. W przypadku istniejącego materiału nieposzerzanego zachowujemy dotychczasowe zasady bezpośredniego odbioru.
