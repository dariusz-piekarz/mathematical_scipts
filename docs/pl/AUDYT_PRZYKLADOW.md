# Niezależny audyt szczegółowości przykładów i kontrprzykładów

Decyzja: 29.11.2026. Obowiązuje wszystkie polskojęzyczne skrypty, także wcześniej zatwierdzone i nowe rozdziały. Wzorzec: [DG-01](../../chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex). Rejestr: [example_detail_audit.json](../../catalog/example_detail_audit.json).

## Zakres i kryteria

Kontrola dotyczy tylko przykładów, kontrprzykładów i obliczeń pełniących ich funkcję (również w uwagach, tekście ciągłym, rysunkach i zastosowaniach). Nie zastępuje audytu dowodów, języka, terminologii ani pełnego audytu rozdziału. Wynik ogólnego audytu ani historyczny PASS nie przenosi się automatycznie na status E3.

- Określ obiekt, dane, dziedzinę, cel oraz założenia.
- Sprawdź dobrze określoność, istnienie i jednoznaczność tam, gdzie mają znaczenie, oraz wszystkie nietrywialne warunki stosowanej definicji.
- Rozpisz każdy istotny rachunek, konstrukcję i przejście. Wskaż stosowany wynik i sprawdź jego hipotezy; poprawne, wystarczająco precyzyjne odwołanie zastępuje ponowne dowodzenie.
- W kontrprzykładach wskaż własność zachodzącą i niezachodzącą oraz udowodnij obie, jeśli są istotne.
- Uzasadnij przypadki szczególne, wartości brzegowe i degeneracje, jeżeli wpływają na wniosek.
- Wyjaśnij rezultat; w razie potrzeby zastosuj czytelny rysunek, ale nie wymagaj go mechanicznie.
- Nie rozciągaj prostych przykładów sztucznie: bezpośrednie rachunki i oczywiste zastosowania definicji nie wymagają zbędnego powtarzania. Długość, liczba formuł ani liczba środowisk LaTeX nie rozstrzygają jakości.
- Nie rozszerzaj tematyki bez zgody. Nowe opcjonalne przykłady zgłaszaj jako propozycje, a konieczne uzupełnienia już istniejącego wywodu traktuj jako poprawki.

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
3. Popraw konieczne braki, nie zmieniając zakresu tematycznego ani stabilnych etykiet. Wykonaj niezależną kontrolę wszystkich przykładów po poprawkach; zachowaj ogólną procedurę merytoryczną 2+1. Po stabilizacji uruchom właściwe pełne CI, w razie potrzeby poprawki techniczne i ponowienia do PASS, następnie sprawdź finalny PDF (w tym rysunki). Można wykorzystać wspólny PASS dla niezmienionych wejść; odrębny rejestr E nie wymaga dublowania kompilacji.
4. Ustaw E3 wyłącznie po pełnym odbiorze; wpisz datę, zweryfikowany blob, zakres oraz ścieżkę raportu z dowodami kontroli i CI. Zmiana blobu po odbiorze wymaga ponownego potwierdzenia zmienionego zakresu; dla czysto technicznej poprawki wystarczy udokumentowana kontrola równoważności treści i aktualne dowody techniczne, bez zerowania audytów merytorycznych. Przy zmianie merytorycznej ponów właściwe audyty. Zachowaj historię ustaleń i oba bloby.
5. Statusy E pozostają niezależne od statusów w global_detail_audit.json oraz global_library_inventory.json. Aktualizuj rejestr po każdej partii kontroli, nie dopiero po zakończeniu całej książki.

Migawka początkowa obejmuje 25 skryptów i 669 rozdziałów z katalogu iteracji 6. E0: 659, E1: 2, E2: 8, E3: 0. To stan inicjalizacji rejestru, nie wynik pełnego przeglądu. DG-01 jest wzorcem, ale nie otrzymuje E3 bez odrębnego odbioru. Dodatkowe gałęzie i nowe skrypty należy objąć rejestrem przy ich integracji; nie uznawać nieobecnych w katalogu źródeł za sprawdzone.
